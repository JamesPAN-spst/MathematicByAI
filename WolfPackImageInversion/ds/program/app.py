"""单模型狼群实验 · 本地控制台。

  python -I app.py            启动，浏览器打开 http://127.0.0.1:8765
  python -I app.py --mock     模拟模式：不调用 API、不花钱，用来熟悉流程

API key 的来源，按顺序：环境变量 DEEPSEEK_API_KEY；本文件夹里的 key.txt（第一行）；网页上填的（只在内存里）。
程序自己从不把 key 写进文件。服务只监听本机 127.0.0.1。
"""
import os, sys, json, socket, threading, traceback, webbrowser
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

MOCK = '--mock' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
if MOCK and not os.environ.get('WOLFDS_DATA'):
    os.environ['WOLFDS_DATA'] = os.path.join(HERE, 'data_mock')   # 模拟数据和正式数据分开放
sys.path.insert(0, HERE)
import engine  # noqa: E402

PORT = 8765
for a in sys.argv[1:]:
    if a.startswith('--port='):
        PORT = int(a.split('=', 1)[1])
def _file_key():
    p = os.path.join(HERE, 'key.txt')
    try:
        with open(p, encoding='utf-8-sig') as fh:
            return (fh.readline() or '').strip()
    except OSError:
        return ''


KEY = {'v': os.environ.get('DEEPSEEK_API_KEY', '').strip() or ('' if MOCK else _file_key())}
ERR = {}   # name -> 后台运行的错误信息
GROUP = {}  # group.py（实验组）在同一个进程里跑实验组时，把进度写在这里，网页顶上显示
UI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ui.html')


def bg(name, fn, *a):
    def run():
        ERR.pop(name, None)
        try:
            fn(*a)
        except Exception as ex:
            ERR[name] = f'{type(ex).__name__}: {ex}'
            traceback.print_exc()
    threading.Thread(target=run, daemon=True).start()


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype='application/json; charset=utf-8'):
        b = body if isinstance(body, bytes) else (json.dumps(body, ensure_ascii=False) if not isinstance(body, str) else body).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(b)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            if u.path == '/':
                with open(UI, 'rb') as f:
                    return self._send(200, f.read(), 'text/html; charset=utf-8')
            if u.path == '/api/state':
                name = q.get('name')
                exps = engine.list_exps()
                view = engine.state_view(name) if name in exps else None
                return self._send(200, {'mock': MOCK, 'key_set': bool(KEY['v']), 'exps': exps, 'view': view, 'error': ERR.get(name),
                                        'defaults': engine.DEFAULT_CFG, 'peak': engine.deepseek.is_peak(), 'group': GROUP or None})
            if u.path == '/api/text':
                return self._send(200, {'text': engine.collect_text(q['name'], q['which'], q.get('r'))})
            return self._send(404, {'error': 'not found'})
        except Exception as ex:
            traceback.print_exc()
            return self._send(500, {'error': f'{type(ex).__name__}: {ex}'})

    def do_POST(self):
        u = urlparse(self.path)
        n = int(self.headers.get('Content-Length') or 0)
        try:
            d = json.loads(self.rfile.read(n) or b'{}')
        except Exception:
            d = {}
        try:
            if self.headers.get('Origin') not in (None, f'http://127.0.0.1:{PORT}', f'http://localhost:{PORT}'):
                return self._send(403, {'error': 'origin'})
            if u.path == '/api/key':
                KEY['v'] = (d.get('key') or '').strip()
                return self._send(200, {'ok': True, 'key_set': bool(KEY['v'])})
            if GROUP.get('active') and u.path in ('/api/new', '/api/run', '/api/auto', '/api/close'):
                return self._send(400, {'error': '实验组正在跑：这个窗口只用来看进度。要动手操作，先等实验组跑完，或关掉窗口'})
            if u.path == '/api/new':
                return self._send(200, {'name': engine.new_exp(d['group'], d.get('cfg'), d.get('mode') or 'main', d.get('cont', True) is not False)})
            if u.path in ('/api/run', '/api/auto'):
                name = d['name']
                if not KEY['v'] and not MOCK:
                    return self._send(400, {'error': '先填 API key'})
                if engine.RUNNING.get(name) or engine.AUTO.get(name):
                    return self._send(400, {'error': '正在运行'})
                if u.path == '/api/auto':
                    bg(name, engine.auto_run, name, KEY['v'], MOCK)
                else:
                    bg(name, engine.run_phase, name, KEY['v'], d.get('only'), MOCK)
                return self._send(200, {'ok': True})
            if u.path == '/api/stop':
                engine.stop(d['name'])
                return self._send(200, {'ok': True})
            if u.path == '/api/close':
                if engine.AUTO.get(d['name']):
                    return self._send(400, {'error': '一键跑完正在进行，先停止'})
                return self._send(200, {'text': engine.close_phase(d['name'], bool(d.get('force')))})
            if u.path == '/api/truth':
                return self._send(200, {'text': engine.truth(d['name'])})
            return self._send(404, {'error': 'not found'})
        except Exception as ex:
            traceback.print_exc()
            return self._send(400, {'error': f'{type(ex).__name__}: {ex}'})


class Server(ThreadingHTTPServer):
    # 同一个端口只许一个控制台：Windows 上 SO_REUSEADDR 会让两个进程同时监听同一端口，
    # 请求随机落到其中一个，两边还可能同时写 state.json。这里改成独占端口。
    allow_reuse_address = False

    def server_bind(self):
        if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def main(on_ready=None):
    """on_ready：端口占到以后、开始服务以前调用（group.py 用它在同一个进程里起实验组线程）。"""
    url = f'http://127.0.0.1:{PORT}/'
    try:
        srv = Server(('127.0.0.1', PORT), H)
    except OSError:
        print(f'端口 {PORT} 已经被占用：多半是已经开着一个控制台窗口或实验组窗口。')
        print('要重启，请先关掉所有旧的黑色窗口，再双击启动.bat 或 实验组.bat。这个窗口不会启动新的。')
        return False
    print(f"单模型狼群实验控制台{'（模拟模式，不调用 API）' if MOCK else ''}：{url}")
    print('关掉这个窗口就会停止。')
    if not MOCK:
        print('API key：' + ('已读到' if KEY['v'] else '没有读到，请在网页上填'))
    if on_ready:
        on_ready()
    if '--no-browser' not in sys.argv:
        webbrowser.open(url)
    srv.serve_forever()


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
