"""子代理的 python 工具：在只含题图 A.png、B.png、C.png（附加轮另有 原图_A/B/C.png）的临时目录里运行一段 Python。

代码以潘的用户权限运行，所以另加一层拦截（Python 审计钩子，PEP 578），在执行子代理代码之前装上，装上后不能卸下：
  - 读文件：只许读工作目录和 Python 自身（标准库、numpy、PIL、scipy 等库）；
  - 写文件、建删目录：只许在工作目录里；
  - 联网、启动其他程序、写注册表、cffi：一律拒绝；ctypes 只许 Python 库自己调用（pandas、sklearn 导入时要用），子代理代码直接用就拒绝；
    注册表只许读（pandas、matplotlib 导入时查时区）。
违反的代码会直接报错，错误信息以“[拦截]”开头。另外：隔离模式（-I）、去掉环境变量里的各种 key、限时、截断输出。
所有代码与输出都记入日志并公开在消息板上。
这不是操作系统级的沙箱：正常写法的越界都会被拦下，但有意构造的绕过（例如用某个库模块的 __dict__ 和文件名去 exec 代码，
冒充库调用 ctypes）理论上仍可能成功；这种代码很显眼，而且会被记录。它足以让“规则 2”从口头约定变成硬限制。
"""
import os, sys, shutil, subprocess, tempfile, time

TIMEOUT = 120
CAP = 12000
SECRET_ENV = ('DEEPSEEK_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY')

# 在子进程里先执行的引导代码：预热、装钩子，再执行子代理的 agent_code.py
BOOT = r'''
import sys, os
for _s in (sys.stdout, sys.stderr):    # -I 会忽略 PYTHONIOENCODING，这里直接把输出改成 UTF-8，中文才不会乱码
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
sys.dont_write_bytecode = True
sys.argv = ['agent_code.py']
import platform; platform.uname()      # 预热缓存：这一步会调用 cmd /c ver 和注册表，装钩子之后就不再需要
import numpy                            # numpy 导入时用 ctypes 加载 kernel32，放在装钩子之前

def _install():
    nc = lambda p: os.path.normcase(os.path.realpath(p))
    WORK = nc(os.getcwd())
    FONTS = os.path.join(os.environ.get('WINDIR', r'C:\Windows'), 'Fonts')   # 系统字体（matplotlib 画图要读）
    READ = [WORK] + sorted({nc(p) for p in [sys.prefix, sys.base_prefix, sys.exec_prefix, FONTS] + [p for p in sys.path if p]})
    def inside(p, root):
        return p == root or p.startswith(root.rstrip(os.sep) + os.sep)
    DENY = ('subprocess.', 'os.system', 'os.exec', 'os.spawn', 'os.posix_spawn', 'os.startfile', 'os.kill', 'os.fork',
            '_winapi.', 'msvcrt.', 'socket.', 'webbrowser.', 'urllib.', 'http.', 'ftplib.',
            'smtplib.', 'imaplib.', 'poplib.', 'nntplib.', 'telnetlib.', 'shutil.make_archive', 'shutil.unpack_archive')
    # 注册表只许读本机（pandas、matplotlib 导入时要查时区）；写注册表、连远程注册表都拒绝
    REG_READ = {'winreg.ConnectRegistry', 'winreg.OpenKey', 'winreg.OpenKey/result', 'winreg.QueryValue', 'winreg.EnumKey',
                'winreg.EnumValue', 'winreg.QueryInfoKey', 'winreg.PyHKEY.Detach', 'winreg.ExpandEnvironmentStrings',
                'winreg.QueryReflectionKey'}
    NO_IMPORT = ('cffi', '_cffi_backend', 'win32', 'pywintypes', 'pythoncom', 'comtypes')   # 能绕过审计直接调本机接口的模块
    WRITE = {'os.remove', 'os.rename', 'os.rmdir', 'os.mkdir', 'os.chmod', 'os.chown', 'os.link', 'os.symlink',
             'os.truncate', 'os.utime', 'os.chflags', 'os.lchflags', 'os.lchmod', 'os.setxattr', 'os.removexattr',
             'shutil.copyfile', 'shutil.copymode', 'shutil.copystat', 'shutil.copytree', 'shutil.move', 'shutil.rmtree',
             'shutil.chown', 'tempfile.mkstemp', 'tempfile.mkdtemp', 'os.chdir'}
    LIST = {'os.listdir', 'os.scandir', 'glob.glob', 'glob.glob/2', 'os.add_dll_directory'}
    LIB = [r for r in READ if r != WORK]
    CT = nc(os.path.dirname(sys.modules['ctypes'].__file__)) if 'ctypes' in sys.modules else None

    def lib_caller():
        # ctypes 只许库自己用（pandas 查时区名、sklearn 查 BLAS 线程数）：找到调用 ctypes 的那一层，
        # 它必须是一个真实已加载、文件在 Python 库目录里的模块；子代理自己的代码一律不许直接用 ctypes
        f = sys._getframe(2)
        while f is not None:
            fn = f.f_code.co_filename
            if fn.startswith('<') or (CT and inside(nc(fn), CT)):
                f = f.f_back
                continue
            p = nc(fn)
            g = f.f_globals
            mod = sys.modules.get(g.get('__name__'))
            mf = getattr(mod, '__file__', None)
            return bool(mod is not None and mod.__dict__ is g and mf and nc(mf) == p and any(inside(p, r) for r in LIB))
        return False

    WFLAGS = os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_TRUNC
    busy = [False]

    def deny(what):
        raise PermissionError('[拦截] 规则：python 工具只能读写工作目录里的图和自己的文件，'
                              '不能读别处的文件、联网或启动其他程序（' + what + '）')

    def norm(p):
        if isinstance(p, int) or p is None:
            return None
        try:
            p = os.fsdecode(os.fspath(p))
        except TypeError:
            return None
        return nc(os.path.abspath(p))

    def need(p, roots, what):
        q = norm(p)
        if q is not None and not any(inside(q, r) for r in roots):
            deny(what + ' ' + str(p))

    def hook(ev, args):
        if busy[0]:
            return
        busy[0] = True
        try:
            if ev.startswith(DENY):
                deny(ev)
            elif ev.startswith('ctypes.'):
                if not lib_caller():
                    deny(ev)
            elif ev.startswith('winreg.'):
                if (ev not in REG_READ or (ev == 'winreg.ConnectRegistry' and args and args[0] is not None)
                        or (ev == 'winreg.OpenKey' and len(args) > 2 and isinstance(args[2], int) and args[2] & 0x0006)):
                    deny(ev)
            elif ev == 'import':
                if args and isinstance(args[0], str) and args[0].split('.')[0].startswith(NO_IMPORT):
                    # 报成“没有这个模块”，库里 try: import … except ImportError 的可选导入照常工作
                    raise ModuleNotFoundError('[拦截] 规则：python 工具不提供 ' + args[0], name=args[0])
            elif ev == 'open':
                path = args[0] if args else None
                mode = args[1] if len(args) > 1 else None
                flags = args[2] if len(args) > 2 else 0
                w = (isinstance(mode, str) and any(c in mode for c in 'wax+')) or (isinstance(flags, int) and flags & WFLAGS)
                need(path, [WORK] if w else READ, ('写 ' if w else '读 '))
            elif ev in LIST:
                need(args[0] if args else '.', READ, '列目录')
            elif ev in WRITE:
                for a in args[:2]:
                    if isinstance(a, (str, bytes, os.PathLike)):
                        need(a, [WORK], ev)
        finally:
            busy[0] = False

    sys.addaudithook(hook)

_install()
del _install
_f = os.path.abspath('agent_code.py')
with open(_f, encoding='utf-8') as _fh:
    _src = _fh.read()
_g = {'__name__': '__main__', '__file__': _f, '__builtins__': __builtins__}
del _f, _fh
exec(compile(_src, 'agent_code.py', 'exec'), _g)
'''


def run_python(code, img_dir, extra=None):
    """extra：{工作目录里的文件名: 源路径}，附加轮用来放三张原图。"""
    tmp = tempfile.mkdtemp(prefix='wolfds_')
    t0 = time.time()
    try:
        for n in 'ABC':
            shutil.copyfile(os.path.join(img_dir, n + '.png'), os.path.join(tmp, n + '.png'))
        for dst, src in (extra or {}).items():
            shutil.copyfile(src, os.path.join(tmp, os.path.basename(dst)))
        f = os.path.join(tmp, 'agent_code.py')
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(code)
        env = {k: v for k, v in os.environ.items() if k.upper() not in SECRET_ENV and 'KEY' not in k.upper() and 'TOKEN' not in k.upper()}
        env['PYTHONIOENCODING'] = 'utf-8'
        for k in ('TMP', 'TEMP', 'TMPDIR', 'MPLCONFIGDIR'):   # 临时文件和 matplotlib 缓存都放在工作目录里
            env[k] = tmp
        try:
            r = subprocess.run([sys.executable, '-I', '-B', '-c', BOOT], cwd=tmp, capture_output=True, text=True,
                               encoding='utf-8', errors='replace', timeout=TIMEOUT, env=env)
            out, err, rc = r.stdout, r.stderr, r.returncode
        except subprocess.TimeoutExpired as e:
            out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
            err, rc = f'超时：超过 {TIMEOUT} 秒被终止', 'timeout'
        text = ''
        if out:
            text += out
        if err:
            text += ('\n' if text else '') + '[stderr]\n' + err
        if not text.strip():
            text = '（无输出。用 print 输出结果。）'
        if len(text) > CAP:
            text = text[:CAP] + f'\n……（输出过长，已截断到 {CAP} 字符）'
        return {'output': text, 'returncode': rc, 'seconds': round(time.time() - t0, 2), 'blocked': '[拦截]' in (err or '')}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
