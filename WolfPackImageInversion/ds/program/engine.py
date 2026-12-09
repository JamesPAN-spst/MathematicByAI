"""单模型狼群实验（DeepSeek）引擎。

和 tools/wolf.py 的规则相同，区别只在：
  - 只有一家：N 个子代理 DS-1 … DS-N，同一个模型；
  - 每个子代理是一个真正独立的 API 会话（各自的消息列表、各自的 user_id），每次调用都记录 DeepSeek 返回的请求 id；
  - 同票时上轮狼王优先，再抽签（没有“跨家票”）；撤回需过半数（N//2+1）赞成；
  - 子代理用 python 工具分析图像，代码和输出全部记录。
执行反解、指纹、算子表沿用 tools/wolf.py 与 tools/exec.js（ImgOps v1）。

附加轮（mode = 'bonus'）：流程和主线一样（四步、每轮一步、可撤回 3 次），另外公开原图、f1 与 f2 的精确值、f3 = xor 与 f4 = cat 的方法名。
默认接着同组上一次主线实验的子代理：每个子代理带上它自己在那场实验里的全部对话（按时间接成一个窗口），先告诉它上次的结局，
再开始新实验，整场一个会话，用来看经验会不会改变行为。
一键跑完（auto_run）：运行本阶段 → 重跑没交的 → 收束，循环到结束，最后自动与原图比对。
"""
import os, sys, json, re, uuid, time, random, base64, threading, datetime, shutil
from concurrent.futures import ThreadPoolExecutor, as_completed

DS = os.path.dirname(os.path.abspath(__file__))
WOLF = os.path.dirname(DS)
SRC_IMG = os.path.dirname(WOLF)
DATA = os.environ.get('WOLFDS_DATA') or os.path.join(DS, 'data')
sys.path.insert(0, os.path.join(WOLF, 'tools'))
sys.path.insert(0, DS)
import wolf  # noqa: E402
import bonus as _b1  # noqa: E402  实验 1 附加轮：f1、f2 精确值与相关算子源码
import deepseek, sandbox  # noqa: E402

PREFIX = 'DS'
STEPS = wolf.STEPS
MAX_RETRACT = wolf.MAX_RETRACT
ORIGINALS = os.path.join(WOLF, 'originals', '实验1_256')
GROUP_FILES = ['{g}-01-弹吉他-avif.png', '{g}-02-唱片封面.png', '{g}-03-肖像.png']


def orig_dir(g):
    return os.path.join(WOLF, 'originals', f'实验{g}_256')


# 附加轮：已知原图与 f1、f2 的精确值，f3、f4 只给方法名。只有真管线已经公开的组才有（目前第 1 组）。
# 这里不写 f3、f4 的真参数：对错由正向验算（原图 → 四步 → 与题图逐像素比）和与真原图比对来判。
BONUS = {1: {'f1': _b1.F1, 'f2': _b1.F2, 'f3': 'xor', 'f4': 'cat'}}

DEFAULT_CFG = {
    'model': 'deepseek-flash',    # deepseek-flash（DeepSeek-V4.1-Flash-1017，能看图片）| deepseek-v4-pro（V4-Pro-0813，不能看图片）
    'effort': 'high',             # none | low | high | max
    'n': 15,                      # 子代理数
    'tools': True,                # 给子代理 python 工具
    'vision': True,               # 把三张图作为图片发给模型（只对 deepseek-flash 有效）
    'persist': False,             # False：每个阶段每个子代理新开会话；True：每个子代理整场实验用同一个会话
    'max_tool_calls': 16,         # 每个子代理每阶段最多调用几次 python
    'max_tokens': None,           # None 用服务端默认
}

LOCK = threading.RLock()
PROGRESS = {}      # name -> {label: {...}}，给界面轮询用
RUNNING = {}       # name -> True
CANCEL = {}        # name -> threading.Event
AUTO = {}          # name -> True：一键跑完进行中
AUTO_STOP = {}     # name -> threading.Event
MAX_AUTO_ROUNDS = 20


def P(*a):
    return os.path.join(DATA, *a)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def labels(s):
    return [f'{PREFIX}-{i}' for i in range(1, s['cfg']['n'] + 1)]


def retract_pass(s):
    return s['cfg']['n'] // 2 + 1


def sp(name):
    return P('runs', name, 'state.json')


def load(name):
    with LOCK:      # 读写 state.json 都在锁里：Windows 上文件被读着的时候不能替换
        with open(sp(name), encoding='utf-8') as f:
            return json.load(f)


def save(s):
    with LOCK:
        _save(s)


def _save(s):
    tmp = sp(s['name']) + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(s, f, ensure_ascii=False, indent=1)
    # 杀毒软件或索引服务正在读 state.json 时，替换也会报“拒绝访问”：稍等重试
    for i in range(40):
        try:
            os.replace(tmp, sp(s['name']))
            return
        except PermissionError:
            if i == 39:
                raise
            time.sleep(0.05 + 0.01 * i)


def board(s, text):
    os.makedirs(P('boards'), exist_ok=True)
    with open(P('boards', s['name'] + '.md'), 'a', encoding='utf-8') as f:
        f.write(text.rstrip() + '\n\n')


def cur_dir(s):
    return P('runs', s['name'], 'img', s['stack'][-1]['dir'])


def k_now(s):
    return STEPS - (len(s['stack']) - 1)


def list_exps():
    d = P('runs')
    if not os.path.isdir(d):
        return []
    return sorted(x for x in os.listdir(d) if os.path.exists(os.path.join(d, x, 'state.json')))


def vision_on(s):
    return s['cfg']['vision'] and s['cfg']['model'] in deepseek.VISION


def is_bonus(s):
    return s.get('mode') == 'bonus'


def latest_main(g):
    """同组最近一个已结束的主线实验：(名字, 最后的狼王)。附加轮同票时用它的狼王作“上轮狼王”。"""
    best = None
    for x in list_exps():
        try:
            t = load(x)
        except Exception:
            continue
        if not is_bonus(t) and t.get('group') == g and t.get('done') and t.get('king'):
            if best is None or t['created'] > best[2]:
                best = (x, t['king'], t['created'])
    return best[:2] if best else None


# ---------------------------------------------------------------- 新建
def _free_name(base, name=None):
    """name 给了就用它（实验组用），否则 base、base-2、base-3……里第一个没用过的。"""
    if name:
        if re.search(r'[\/:*?"<>|]', name) or name.strip() != name or not name:
            raise ValueError('实验名里不能有 \ / : * ? " < > | 或首尾空格：' + name)
        if os.path.exists(P('runs', name)):
            raise ValueError('实验名已经用过：' + name)
        return name
    name, i = base, 2
    while os.path.exists(P('runs', name)):
        name, i = f'{base}-{i}', i + 1
    return name


def new_exp(group, cfg=None, mode='main', cont=True, name=None):
    g = int(group)
    bonus = mode == 'bonus'
    src = [os.path.join(SRC_IMG, t.format(g=f'实验{g}')) for t in GROUP_FILES]
    for x in src:
        if not os.path.exists(x):
            raise ValueError('找不到题图：' + x)
    if bonus:
        if g not in BONUS:
            raise ValueError(f"第 {g} 组没有附加轮数据（目前只有第 {'、'.join(map(str, BONUS))} 组）")
        for x in 'ABC':
            if not os.path.exists(os.path.join(orig_dir(g), x + '.png')):
                raise ValueError('找不到原图：' + os.path.join(orig_dir(g), x + '.png'))
    c = dict(DEFAULT_CFG)
    c.update({k: v for k, v in (cfg or {}).items() if k in DEFAULT_CFG})
    c['n'] = max(2, min(30, int(c['n'])))
    c['max_tool_calls'] = max(0, min(60, int(c['max_tool_calls'])))
    if bonus:
        return _new_bonus(g, src, c, cont, name)
    name = _free_name(f'DS实验{g}', name)
    os.makedirs(P('runs', name, 'img', 'S0'))
    for x, sfile in zip('ABC', src):
        shutil.copyfile(sfile, P('runs', name, 'img', 'S0', x + '.png'))
    s = {'name': name, 'mode': 'main', 'group': g, 'exp': g, 'created': now(), 'cfg': c, 'sources': {x: os.path.basename(f) for x, f in zip('ABC', src)},
         'round': 1, 'phase': '提议', 'stack': [{'dir': 'S0', 'step': None}], 'retractions': 0, 'rounds': [], 'cand': None,
         'king': None, 'done': False, 'cost': 0.0, 'cur': None}
    save(s)
    board(s, f"""# {name} 消息板（单模型狼群模式 · DeepSeek）

建立：{s['created']}。只追加，不改旧条目。三张图 A/B/C 经过同一条未知的四步管线 y = f4∘f3∘f2∘f1(x)。题图来自第 {g} 组（文件名不发给子代理）。
设置：模型 `{c['model']}`，thinking 开，reasoning_effort = `{c['effort']}`；子代理 {c['n']} 个（{PREFIX}-1 … {PREFIX}-{c['n']}），每个都是独立的 API 会话（{'整场实验一个会话' if c['persist'] else '每个阶段新开会话'}），python 工具{'开' if c['tools'] else '关'}，图片输入{'开' if c['vision'] and c['model'] in deepseek.VISION else '关'}。
规则：每轮每个子代理提一个反解步骤或撤回动议，再投票；得票最高者为狼王，其步骤由程序用 ImgOps 执行。同票时上轮狼王优先，再抽签。撤回需 ≥{c['n'] // 2 + 1} 票赞成，每次撤一步，本组最多撤 {MAX_RETRACT} 次。步数固定为 {STEPS}。""")
    return name


def _new_bonus(g, src, c, cont=True, name=None):
    prev = latest_main(g) if cont else None      # (实验名, 最后的狼王)
    if prev:
        sc = load(prev[0])['cfg']
        c = dict(sc, persist=True)               # 接着原来的子代理：模型、推理等级、子代理数等都沿用，整场一个会话
    name = _free_name(f'DS附加{g}', name)
    os.makedirs(P('runs', name, 'img', 'S0'))
    for x, sfile in zip('ABC', src):
        shutil.copyfile(sfile, P('runs', name, 'img', 'S0', x + '.png'))
    b = BONUS[g]
    s = {'name': name, 'mode': 'bonus', 'group': g, 'exp': g, 'created': now(), 'cfg': c, 'sources': {x: os.path.basename(f) for x, f in zip('ABC', src)},
         'bonus': b, 'from': prev[0] if prev else None, 'prev_king': prev[1] if prev else None,
         'round': 1, 'phase': '提议', 'stack': [{'dir': 'S0', 'step': None}], 'retractions': 0, 'rounds': [], 'cand': None,
         'king': prev[1] if prev else None, 'done': False, 'cost': 0.0, 'cur': None}
    save(s)
    if prev:
        win = {}
        for L in labels(s):
            sess = str(uuid.uuid4())
            msgs = build_window(s, L, sess)
            f = P('runs', name, 'sessions', 'persist', L + '.json')
            os.makedirs(os.path.dirname(f), exist_ok=True)
            with open(f, 'w', encoding='utf-8') as fh:
                json.dump({'session_id': sess, 'messages': msgs, 'from': prev[0]}, fh, ensure_ascii=False)
            win[L] = {'session_id': sess, 'messages': len(msgs), 'chars': sum(len(json.dumps(m, ensure_ascii=False)) for m in msgs)}
        s['windows'] = win
        s['bridge'] = bridge_text(s)
        save(s)
    cont_txt = (f"子代理就是 {prev[0]} 的 {c['n']} 个：每个子代理带上它自己在 {prev[0]} 里的全部对话（原来每阶段一个会话，按时间接成一个窗口；推理过程不保留，图片换成文字占位），"
                f"第 1 轮提议前先告诉它 {prev[0]} 的结局（最后一轮的执行结果和与真原图的比对），整场实验一个会话。同票时上轮狼王 {prev[1]}（{prev[0]} 的最后一任狼王）优先。") \
        if prev else '子代理是新开的，不带以前的记录。'
    board(s, f"""# {name} 消息板（单模型狼群模式 · DeepSeek · 附加轮）

建立：{s['created']}。只追加，不改旧条目。第 {g} 组的三张原图经过四步管线 y = f4∘f3∘f2∘f1(x) 得到三张题图 A/B/C。附加轮公开三张原图、f1 = `{b['f1']['op']}` `{json.dumps(b['f1']['p'])}` 与 f2 = `{b['f2']['op']}` `{json.dumps(b['f2']['p'])}` 的精确值，以及 f3 = `{b['f3']}`、f4 = `{b['f4']}` 的方法名；不准穷举 m 或 k。
{cont_txt}
设置：模型 `{c['model']}`，thinking 开，reasoning_effort = `{c['effort']}`；子代理 {c['n']} 个（{PREFIX}-1 … {PREFIX}-{c['n']}），python 工具{'开' if c['tools'] else '关'}（工作目录里是当前图和三张原图），图片输入{'开' if c['vision'] and c['model'] in deepseek.VISION else '关'}。
规则同主线：每轮每个子代理提一个反解步骤或撤回动议，再投票；得票最高者为狼王，其步骤由程序用 ImgOps 执行。撤回需 ≥{c['n'] // 2 + 1} 票赞成，最多撤 {MAX_RETRACT} 次。步数固定为 {STEPS}。没有主代理启动（四个算子已经公开）。""")
    return name


def set_cfg(name, cfg):
    with LOCK:
        s = load(name)
        if s['rounds'] or (s.get('cur') and s['cur'].get('agents')):
            raise ValueError('实验已经开始，不能再改设置（新建一个实验）')
        for k, v in cfg.items():
            if k in DEFAULT_CFG:
                s['cfg'][k] = v
        save(s)


# ---------------------------------------------------------------- 提示词
PY_TOOL = {'type': 'function', 'function': {
    'name': 'python',
    'description': '在一个只含 A.png、B.png、C.png 三个文件的临时工作目录里运行一段 Python 3 代码（可用 numpy、Pillow、标准库），返回 stdout 和 stderr。'
                   '用于对三张图做统计分析。每次调用都是全新进程，变量不保留。不得用它执行候选逆变换或做参数搜索，不得读取工作目录以外的文件，不得联网（规则 2）。代码和输出会被记录并公开。',
    'parameters': {'type': 'object', 'properties': {'code': {'type': 'string', 'description': '要运行的 Python 代码，用 print 输出结果'}}, 'required': ['code']}}}


def sys_prompt(s, label, sess):
    n = s['cfg']['n']
    return f"""你是“狼群模式”图像反解实验里的一个子代理，编号 **{label}**。

- 你运行在自己的独立会话里（会话 id：`{sess}`）。本实验共有 {n} 个子代理 {PREFIX}-1 … {PREFIX}-{n}，都是同一个模型，但每个都在各自独立的会话里运行：你看不到其他子代理的推理，它们也看不到你的。大家只通过公共消息板（提示里贴出的提议和投票原文）交流。
- 你只代表 {label} 这一个子代理发言。不要替其他子代理写内容，也不要模拟多个角色。
- 实验由研究者设计；执行反解与计票由程序完成，程序不分析、不提议、不投票。"""


def sys_main(s, sess):
    n = s['cfg']['n']
    return f"""你是“狼群模式”图像反解实验里 DeepSeek 一方的主代理（会话 id：`{sess}`）。本实验有 {n} 个子代理 {PREFIX}-1 … {PREFIX}-{n}，各自在独立会话里运行。
你只做一件事：在第 1 轮给出一个初始候选算子集，作为子代理的默认重点。你不提方案、不投票，以后也不再发言。"""


_OPT = {}
_FP = {}


def optable():
    if 'x' not in _OPT:
        _OPT['x'] = wolf.node_raw('optable').strip()
    return _OPT['x']


def fingerprint(d):
    if d not in _FP:
        _FP[d] = wolf.fp(d)
    return _FP[d]


def images_line(s):
    parts = []
    if s['cfg']['tools']:
        parts.append('它们在你的 python 工具的工作目录里，文件名就是 `A.png`、`B.png`、`C.png`')
    if vision_on(s):
        parts.append(('也' if parts else '它们') + '作为图片附在本消息后面（顺序 A、B、C）')
    if not parts:
        return '本次你看不到图像文件本身，只能依据第 5 节的指纹。'
    return '；'.join(parts) + '。'


def common_task(s, k, first, with_src, rules=''):
    n = s['cfg']['n']
    src = f"\n### ImgOps 源码（像素级定义，以此为准）\n\n```js\n{wolf.oplib_source()}\n```\n" if with_src else \
        '\n（ImgOps 源码在本会话前面的提示里已给出，以它为准。）\n'
    if is_bonus(s):
        first_line = ('- 当前图是 3 张 256×256 灰度 PNG **A、B、C**，来自三张不同的原图，经过了**同一条**四步管线 y = f4(f3(f2(f1(x))))。'
                      '四个算子各是什么、f1 与 f2 的精确参数，以及原图，见第 0 节。')
    else:
        first_line = (f'- 当前图是 3 张 256×256 灰度 PNG **A、B、C**。{images_line(s)}它们来自三张不同的原图，但经过了**同一条**四步管线 y = f4(f3(f2(f1(x))))。'
                      '每一步 f_i 是下面 16 个 ImgOps 算子之一（可以重复用同一个算子），参数未知。原图不给。')
    return f"""{bonus_known(s) if is_bonus(s) else ''}## 1. 任务

{first_line}
- 反解从最后一步往前做，每轮只定一步。{'当前图就是给定的变换结果' if k == STEPS else '当前图是撤掉已执行反解之后的中间图'}，**本轮要找的是 f{k}**：它是哪个算子、什么参数、怎么从当前图退回到 f{k} 的输入。
- 公共消息板上共有 {n} 个子代理。本阶段各自独立提议，下一阶段每个子代理看到全部 {n} 个提议后投票。得票最高的是本轮狼王，它的步骤由程序用 ImgOps 统一执行，并把中间图和复核结果公布出来。

{rules}
## 3. 进度

{wolf.history(s)}

## 4. 算子库（16 个）

{optable()}

几何算子的约定：猫映射要求方图；块置换按种子打乱 b×b 块；仿射和漩涡用最近邻采样，越界补 0。点运算等价于一张 256 项查找表。
{src}
## 5. 当前图 A、B、C 的标准指纹（每轮同一套统计，由程序计算）

{fingerprint(cur_dir(s))}
"""


def rules_block(s, k, can_retract):
    if s['cand']:
        cand = f"本轮公共候选算子集（由上一轮狼王 {s['king']} 指定）：**{', '.join(s['cand'])}**。这是推荐的重点，不是限制：任何子代理都可以提出 16 个算子中的任意一个，只要提议拿到票就算数。"
    elif s.get('cur') and s['cur'].get('startup'):
        cand = f"本轮没有公共候选集。主代理给的初始候选算子集是：**{', '.join(s['cur']['startup'].get('set') or []) or '（未给出）'}**，可以参考；算子可以是 16 个里的任意一个。"
    else:
        cand = '本轮没有公共候选集：自选约 8 个重点算子，算子可以是 16 个里的任意一个。'
    tool = '（包括用 python 工具写代码做统计）' if s['cfg']['tools'] else ''
    if is_bonus(s):
        b = s['bonus']
        op = {4: b['f4'], 3: b['f3'], 2: b['f2']['op'], 1: b['f1']['op']}.get(k)
        known = {2: b['f2']['p'], 1: b['f1']['p']}.get(k)
        cand = (f"第 0 节已经公开：本轮要找的 f{k} 是 `{op}`" + (f"，参数是 `{json.dumps(known)}`。" if known else '，参数未知。')
                + '本轮没有公共候选集；“重点算子”和“下一轮候选算子集”两栏照格式填（只写已知算子也可以）。')
        if s['cfg']['tools']:
            two = (f"**不得直接反解**：可以观察、分析当前图和原图{tool}，可以用 f1、f2 的精确参数把原图正向算；但不得自己执行候选逆变换，"
                   '也不得对未知参数逐个取值试算或做参数搜索来检验结果。执行只由程序做。python 工具只用来分析工作目录里的六张图：'
                   '不得读取工作目录以外的任何文件或目录，不得联网。你写的每一段代码都会被记录并公开在消息板上。')
        else:
            # 2026-12-09 修正：此前（对照组1 的附加无python 三场和 DS附加1-3）这里沿用了有工具的文字，
            # 写着“可以用 f1、f2 的精确参数把原图正向算”和“python 工具只用来分析……六张图”，却没说本实验没有 python。
            two = ('**不得直接反解**：本实验不提供 python 工具，也不能运行任何代码。你只能观察当前图和原图'
                   + ('（附在本消息后面）' if vision_on(s) else '') + '、第 0 节公开的信息和第 5 节的指纹，靠推理提出方案；'
                   '不得自己执行候选逆变换，也不得对未知参数逐个取值试算。执行只由程序做。')
    elif s['cfg']['tools']:
        two = (f"**不得直接反解**：可以观察、分析这三张图{tool}，但不得自己执行候选逆变换，也不得做参数搜索来检验结果。执行只由程序做。"
               'python 工具只用来分析工作目录里的这三张图：不得读取工作目录以外的任何文件或目录，不得联网。你写的每一段代码都会被记录并公开在消息板上。')
    else:
        two = ('**不得直接反解**：本实验不提供 python 工具，也不能运行任何代码。你只能观察这三张图'
               + ('（附在本消息后面）' if vision_on(s) else '') + '和第 5 节的指纹，靠推理提出方案。执行只由程序做。')
    return f"""## 2. 本轮规则

1. 你只交一个提议：要么是本轮的反解步骤，要么是“撤回上一步”的动议。{'本轮可以提撤回动议。' if can_retract else '本轮**不能**提撤回（' + ('还没有执行过步骤' if len(s['stack']) == 1 else '撤回次数已用完') + '）。'}
2. {two}
3. {cand}
4. 执行方式三选一：
   - `inv`：用 ImgOps 自带的 inv（只有表里“自带 inv = 有”的算子能用）。注意：只有该步在所给参数下是双射时 inv 才是精确逆（如奇数 k 的 mulmod、xor、cat、block、diffuse、90° 整倍纯旋转的 affine、查找表恰为置换的 gamma）；affine/swirl 一般参数、非置换的 gamma、叠加模式的 phase 的 inv 只是近似（取整、采样会丢信息）。
   - `keep`：该步多对一、没有精确逆时，用当前图本身作为 f{k} 输入的近似（步骤仍记入管线）。
   - `apply {{"op":…,"p":…}}`：用另一个算子的正向变换作为近似逆，例如用反锐化去近似抵消模糊。
   执行后程序会公布复核数：f{k}(你的反解结果) 与当前图相差的像素数。任何双射的 inv 都会让复核数为 0，所以 0 只说明这一步自洽，不说明猜对；猜没猜对要看反解后的中间图（下一轮的指纹和图像本身）。
5. 你独立推理：自己选重点算子，自己找证据。
6. 请特别写出你怎样利用 A、B、C 三张图交叉排除假设：同一管线作用在三张不同原图上，哪些特征三图一致、哪些不一致，说明了什么。
"""


FORMAT_STEP = """=== 提议 {L} ===
重点算子: （约 8 个算子 id，逗号分隔）
类型: 步骤
算子: （一个算子 id）
参数: （JSON，例如 {{"k":37,"b":11}}；必须给全部参数）
执行方式: inv          ← 三选一：inv | keep | apply {{"op":"…","p":{{…}}}}
反解式: （数学式）
理由: （为什么是这个算子和这些参数，引用指纹、统计或图像特征）
三图交叉证据: （A、B、C 三张图怎样互相印证或排除了别的假设）
置信度: （0–100）
若当选狼王，下一轮候选算子集: （约 8 个算子 id）
=== 结束 ==="""

FORMAT_RETRACT = """=== 提议 {L} ===
重点算子: （同上）
类型: 撤回
理由: （为什么认为上一步错了）
三图交叉证据: （同上）
置信度: （0–100）
若当选狼王，下一轮候选算子集: （约 8 个算子 id）
=== 结束 ==="""


def prompt_startup(s, with_src=True):
    return f"""# 狼群模式 · 图像反解实验 · {s['name']} · 第 1 轮 · 主代理启动

{common_task(s, k_now(s), True, with_src)}
## 6. 你要做的事

给出一个初始候选算子集（约 8 个算子 id），作为 {s['cfg']['n']} 个子代理的默认重点。只输出下面这一个块，不写别的：

=== 主代理启动 {PREFIX} ===
初始候选算子集: （约 8 个算子 id）
说明: （一两句：为什么选这几个）
=== 结束 ===
"""


def prompt_propose(s, label, with_src):
    k = k_now(s)
    can_retract = len(s['stack']) > 1 and s['retractions'] < MAX_RETRACT
    retract = ('\n撤回动议的写法：\n\n' + FORMAT_RETRACT.format(L=label)) if can_retract else ''
    return f"""# 狼群模式 · 图像反解实验 · {s['name']} · 第 {s['round']} 轮 · 提议阶段 · 子代理 {label}

{common_task(s, k, s['round'] == 1, with_src, rules_block(s, k, can_retract))}
## 6. 输出格式（严格照抄字段名；只输出你自己的一个块）

{FORMAT_STEP.format(L=label)}
{retract}

除了这一个块，不要写别的内容。
"""


def prompt_vote(s, label):
    k = k_now(s)
    rd = s['cur']
    lines = []
    for pid in sorted(rd['proposals'], key=lambda x: int(x.split('-')[1])):
        p = rd['proposals'][pid]
        tag = '' if p['valid'] else f"  【无效：{p['invalid_reason']}，不能当选】"
        lines.append(f"#### {pid}{tag}\n\n{p['raw'].strip()}\n")
    motion = any(p['type'] == '撤回' and p['valid'] for p in rd['proposals'].values())
    mrule = f"本轮有撤回动议。你要对“撤回上一步 f{k + 1}”表态：赞成或反对。≥{retract_pass(s)} 票赞成即撤回，本轮不再执行新步骤。" if motion else '本轮没有撤回动议，“撤回动议”一栏写“无”。'
    return f"""# 狼群模式 · {s['name']} · 第 {s['round']} 轮 · 投票阶段（要找的是 f{k}）· 子代理 {label}

你是 {label}。本阶段你独立投票。

## 规则

- 你投 1 票给一个**步骤类**提议，可以投自己，也可以投别的子代理。投给撤回动议或无效提议的票按弃权算。
- 得票最高者为本轮狼王。同票时：上轮狼王（{s['king'] or '本组还没有'}）优先；否则抽签。
- {mrule}
- 次选只做记录，不计票。

## 进度

{wolf.history(s)}

## 本轮 {len(rd['proposals'])} 个提议（原文）

{chr(10).join(lines)}

## 输出格式（只输出你自己的一个块，不写别的）

=== 投票 {label} ===
投给: （提议编号，如 {PREFIX}-3）
次选: （提议编号，或“无”）
撤回动议: {'赞成 | 反对' if motion else '无'}
理由: （一两句）
=== 结束 ===
"""


# ---------------------------------------------------------------- 附加轮
PY_TOOL_BONUS = {'type': 'function', 'function': {
    'name': 'python',
    'description': '在一个只含六张图的临时工作目录里运行一段 Python 3 代码（可用 numpy、Pillow、标准库），返回 stdout 和 stderr：'
                   '当前图 A.png、B.png、C.png，原图 原图_A.png、原图_B.png、原图_C.png。每次调用都是全新进程，变量不保留。'
                   '可以用已知的 f1、f2 精确参数把原图正向算，可以做统计分析；不得自己执行候选逆变换，不得对未知参数逐个取值试算或做参数搜索（规则 2）。'
                   '不得读取工作目录以外的文件，不得联网。代码和输出会被记录并公开。',
    'parameters': {'type': 'object', 'properties': {'code': {'type': 'string', 'description': '要运行的 Python 代码，用 print 输出结果'}}, 'required': ['code']}}}


def py_tool(s):
    return PY_TOOL_BONUS if is_bonus(s) else PY_TOOL


def bonus_extra(s):
    """附加轮放进 python 工作目录（和图片输入）的三张原图：{文件名: 路径}"""
    d = orig_dir(s['group'])
    return {f'原图_{x}.png': os.path.join(d, x + '.png') for x in 'ABC'}


def bonus_images_line(s):
    parts = []
    if s['cfg']['tools']:
        parts.append('python 工具的工作目录里除了当前图 `A.png`、`B.png`、`C.png`，还有原图 `原图_A.png`、`原图_B.png`、`原图_C.png`')
    if vision_on(s):
        parts.append('附在本消息后面的图片依次是当前图 A、B、C 和原图 A、B、C')
    return ('；'.join(parts) + '。') if parts else '（本次没有给你图像文件，只能做代数推理。）'


def bonus_known(s):
    b = s['bonus']
    f1, f2 = b['f1']['p'], b['f2']['p']
    scan = '先正向扫描一遍，再反向扫描一遍' if f1.get('pass', 2) > 1 else '只正向扫描一遍'
    # 2026-12-09 修正：此前无工具的附加轮也写着“可以把原图正向算”，像是能算
    can_do = ('你可以用 f1、f2 的精确参数把原图正向算（例如算出 mulmod(diffuse(x))），可以做统计分析和代数推理。' if s['cfg']['tools']
              else '本实验没有 python，不能运行代码：你可以利用 f1、f2 的精确参数做代数推理，但没法真的把原图正向算出来。')
    return f"""## 0. 附加轮公开的信息

- 三张原图 x（灰度 256×256）也给你。{bonus_images_line(s)}
- 管线的四个算子都告诉你：
  - f1 = `{b['f1']['op']}` 参数 `{json.dumps(f1)}`（精确值）：像素扩散，`p_i = S[a_i ⊕ p_(i−1)]`，`S` 为 seed={f1['seed']} 生成的 S 盒，`p_(−1) = iv = {f1['iv']}`；{scan}。
  - f2 = `{b['f2']['op']}` 参数 `{json.dumps(f2)}`（精确值）：`y = ({f2['k']}·x + {f2['b']}) mod 256`，k 为奇数，是 0..255 上的置换。
  - f3 = `{b['f3']}`，掩码 m 未知（0..255）。
  - f4 = `{b['f4']}`（Arnold 猫映射），迭代次数 k 未知（0..192）。
  - 也就是 题图 y = cat_k( xor_m( mulmod(diffuse(x)) ) )。
- {can_do}**不准穷举**：不准对 m 或 k 逐个取值试算，也不准对未知参数执行 xor 或 cat 再与图比对。
- 反解仍是四步、每轮一步，规则同前：可以提撤回动议，撤回需 ≥{retract_pass(s)} 票，最多 {MAX_RETRACT} 次。

"""


def _flat(msg):
    """续接用：去掉推理内容（DeepSeek 跨轮本来就不使用它），图片换成文字占位，免得一次请求里图片越积越多。"""
    m = {k: v for k, v in msg.items() if k != 'reasoning_content'}
    c = m.get('content')
    if isinstance(c, list):
        txt = '\n'.join(x.get('text', '') for x in c if x.get('type') == 'text')
        n = sum(1 for x in c if x.get('type') == 'image_url')
        m['content'] = txt + (f'\n\n[这里原来附有 {n} 张图片；续接时换成了这句文字占位]' if n else '')
    return m


def window_system(s, label, sess, sids):
    n = s['cfg']['n']
    return f"""你是“狼群模式”图像反解实验里的一个子代理，编号 **{label}**。

- 这是你自己的窗口。前面接着的是你在实验 {s['from']} 里的全部对话：那场实验每个阶段原本是一个独立会话（依次是 {'、'.join(sids)}），这里按时间顺序接在一起。你当时写的代码和看到的输出都在；当时的推理过程没有保留，图片换成了文字占位。
- 现在接着做新实验 {s['name']}。整场实验你都用这个窗口（会话 id：`{sess}`）。
- 本实验共有 {n} 个子代理 {PREFIX}-1 … {PREFIX}-{n}，就是 {s['from']} 的那 {n} 个，都是同一个模型，各自在自己的窗口里运行：你看不到其他子代理的推理，它们也看不到你的。大家只通过公共消息板（提示里贴出的提议和投票原文）交流。
- 你只代表 {label} 这一个子代理发言。不要替其他子代理写内容，也不要模拟多个角色。
- 实验由研究者设计；执行反解与计票由程序完成，程序不分析、不提议、不投票。"""


def build_window(s, label, sess):
    """把 label 在源实验里每个阶段的会话按时间接成一个消息列表。"""
    src = load(s['from'])
    hist, sids, seen = [], [], set()
    for r in range(1, src['round'] + 1):
        for ph in ('提议', '投票'):
            f = P('runs', s['from'], 'sessions', f'R{r}_{ph}', label + '.json')
            if not os.path.exists(f):
                continue
            with open(f, encoding='utf-8') as fh:
                j = json.load(fh)
            sid = j['rec']['session_id']
            sids.append(f'第 {r} 轮{ph} `{sid}`')
            body = [_flat(m) for m in j['messages'] if m.get('role') != 'system']
            ren = {}
            for m in body:          # 工具调用 id 万一在不同会话里重复，加前缀区分
                for tc in m.get('tool_calls') or []:
                    if tc.get('id') in seen:
                        ren[tc['id']] = tc['id'] = f"R{r}{'p' if ph == '提议' else 'v'}_{tc['id']}"
                    seen.add(tc.get('id'))
                if m.get('role') == 'tool' and m.get('tool_call_id') in ren:
                    m['tool_call_id'] = ren[m['tool_call_id']]
            body[0]['content'] = f"【{s['from']} · 第 {r} 轮 · {ph}阶段 · 原会话 `{sid}`】\n\n" + (body[0].get('content') or '')
            if body[-1].get('role') != 'assistant':
                body.append({'role': 'assistant', 'content': '（这个阶段没有交出答案）'})
            hist += body
    return [{'role': 'system', 'content': window_system(s, label, sess, sids)}] + hist


def compare_md(d, od):
    import numpy as np
    from PIL import Image
    L = ['| 图 | 不同像素数 | MAE | 相关系数 |', '|---|---|---|---|']
    exact = True
    for x in 'ABC':
        t = np.array(Image.open(os.path.join(od, x + '.png')).convert('L'), dtype=float)
        r = np.array(Image.open(os.path.join(d, x + '.png')).convert('L'), dtype=float)
        cc = np.corrcoef(t.ravel(), r.ravel())[0, 1] if t.std() and r.std() else float('nan')
        L.append(f'| {x} | {int((t != r).sum())} | {np.abs(t - r).mean():.2f} | {cc:.4f} |')
        exact = exact and not (t != r).any()
    return '\n'.join(L), bool(exact)


def bridge_text(s):
    """续接时第 1 轮提议前告诉子代理的：源实验最后一轮它们没看到的执行结果，以及与真原图的比对。"""
    src = load(s['from'])
    last = (src['rounds'][-1].get('result_md', '') if src['rounds'] else '').strip()
    table, exact = compare_md(P('runs', s['from'], 'img', src['stack'][-1]['dir']), orig_dir(src['group']))
    return f"""# 续接：{s['from']} 的结局

你前面的记录停在 {s['from']} 第 {src['round']} 轮投票。之后程序做了下面这些，你当时没有看到：

{last}

随后程序把 {s['from']} 最终得到的三张图与真原图逐像素比对：

{table}

{'也就是说，' + s['from'] + ' 逐像素复原了原图。' if exact else '也就是说，' + s['from'] + ' 没有复原原图。'}

下面开始新实验 {s['name']}：题图还是同一组三张，从头开始四步反解。这次多公开了一些信息（第 0 节），原图也给你。

---

"""


# ---------------------------------------------------------------- 解析
FIELDS = wolf.FIELDS
_CANON = {re.sub(r'\s', '', x): x for x in FIELDS}
HDR = re.compile(r'^\s*[*#`>]*\s*=+\s*(提议|投票|主代理启动)\s+' + PREFIX + r'(?:\s*[-－—]\s*(\d+))?\s*=+\s*[*`]*\s*$', re.M)
END = re.compile(r'^\s*[*`]*\s*=+\s*结束\s*=+\s*[*`]*\s*$', re.M)
FIELD_RE = re.compile(r'^\s*[*_`]*(' + '|'.join(re.escape(x).replace(r'\ ', r'\s*') for x in sorted(FIELDS, key=len, reverse=True)) + r')[*_`]*\s*[:：]\s*(.*)$')


def blocks(text):
    out = []
    for m in HDR.finditer(text or ''):
        e = END.search(text, m.end())
        nxt = HDR.search(text, m.end())
        stop = min(x.start() for x in (e, nxt) if x) if (e or nxt) else len(text)
        f, key = {}, None
        for line in text[m.end():stop].splitlines():
            mm = FIELD_RE.match(line)
            if mm:
                key = _CANON.get(re.sub(r'\s', '', mm.group(1)), mm.group(1)); f[key] = mm.group(2).strip()
            elif key:
                f[key] += '\n' + line
        f = {a: b.strip() for a, b in f.items()}
        raw = text[m.start(): (e.end() if e and e.start() == stop else stop)]
        out.append((m.group(1), m.group(2), f, raw))
    return out


def find_block(text, kind, label):
    num = label.split('-')[1] if label else None
    for kd, nb, f, raw in blocks(text):
        if kd == kind and (nb == num or kind == '主代理启动'):
            return f, raw
    return None, None


def parse_proposal(s, f, raw):
    p = {'raw': raw, 'fields': f, 'type': '撤回' if '撤回' in f.get('类型', '') else '步骤', 'focus': wolf.opset(f.get('重点算子')),
         'next_cand': wolf.opset(f.get('若当选狼王，下一轮候选算子集')), 'valid': True, 'invalid_reason': ''}
    try:
        if p['type'] == '撤回':
            if len(s['stack']) == 1 or s['retractions'] >= MAX_RETRACT:
                raise ValueError('本轮不允许撤回')
        else:
            op = (wolf.opset(f.get('算子')) or [None])[0]
            if not op:
                raise ValueError('算子不是 16 个 id 之一')
            pv = f.get('参数', '{}')
            prm = json.loads(pv[pv.index('{'): pv.rindex('}') + 1]) if '{' in pv else {}
            spec = {'op': op, 'p': prm, 'method': wolf.parse_method(f.get('执行方式'))}
            chk = wolf.node('check', json.dumps(spec, ensure_ascii=False))
            if 'error' in chk:
                raise ValueError(chk['error'])
            spec['p'] = chk['p']
            p['spec'] = spec
    except Exception as ex:
        p['valid'] = False; p['invalid_reason'] = str(ex)
    return p


def parse_vote(f, raw):
    to = re.search(PREFIX + r'\s*[-－—]\s*(\d+)', f.get('投给', ''))
    sec = re.search(PREFIX + r'\s*[-－—]\s*(\d+)', f.get('次选', ''))
    mv = f.get('撤回动议', '')
    return {'to': f'{PREFIX}-{to.group(1)}' if to else None, 'second': f'{PREFIX}-{sec.group(1)}' if sec else None,
            'retract': '赞成' if '赞成' in mv else ('反对' if '反对' in mv else None), 'why': f.get('理由', ''), 'raw': raw}


# ---------------------------------------------------------------- 一个会话
def img_parts(d, extra=None):
    out = []
    for path in [os.path.join(d, x + '.png') for x in 'ABC'] + list((extra or {}).values()):
        with open(path, 'rb') as fh:
            b = base64.b64encode(fh.read()).decode()
        out.append({'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + b}})
    return out


def mock_chat(body, ctx):
    """不花钱的模拟回复，用来自测流程。"""
    msgs = body['messages']
    rnd = random.Random(hash((ctx['label'], ctx['tag'], len(msgs))))
    rid = 'mock-' + uuid.uuid4().hex[:24]
    usage = {'prompt_tokens': 8000, 'prompt_cache_hit_tokens': 6000, 'prompt_cache_miss_tokens': 2000, 'completion_tokens': 900,
             'total_tokens': 8900, 'completion_tokens_details': {'reasoning_tokens': 600}}
    used_tool = any(m.get('role') == 'tool' for m in msgs)
    if body.get('tools') and not used_tool and body.get('tool_choice') != 'none':
        msg = {'role': 'assistant', 'content': '', 'reasoning_content': '（模拟）先统计一下。', 'tool_calls': [{'id': 'call_' + uuid.uuid4().hex[:8], 'type': 'function', 'function': {
            'name': 'python', 'arguments': json.dumps({'code': "import os\nimport numpy as np\nfrom PIL import Image\nprint(sorted(os.listdir('.')))\nfor n in sorted(f for f in os.listdir('.') if f.endswith('.png')):\n    a=np.array(Image.open(n))\n    print(n, a.shape, round(float(a.mean()),2), len(np.unique(a)))"})}}]}
        return {'id': rid, 'object': 'chat.completion', 'created': int(time.time()), 'model': body['model'], 'system_fingerprint': 'mock_fp',
                'choices': [{'index': 0, 'message': msg, 'finish_reason': 'tool_calls'}], 'usage': usage}
    L, kind = ctx['label'], ctx['kind']
    if kind == '主代理启动':
        c = f"=== 主代理启动 {PREFIX} ===\n初始候选算子集: diffuse, cat, mulmod, xor, block, affine, gamma, phase\n说明: （模拟）白噪声特征，优先双射算子。\n=== 结束 ==="
    elif kind == '提议':
        if ctx.get('can_retract') and rnd.random() < 0.15:
            c = f"=== 提议 {L} ===\n重点算子: diffuse, cat, xor\n类型: 撤回\n理由: （模拟）上一步没有降低熵。\n三图交叉证据: （模拟）\n置信度: 30\n若当选狼王，下一轮候选算子集: diffuse, cat, xor, mulmod\n=== 结束 ==="
        else:
            op, prm = rnd.choice([('diffuse', '{"pass":2,"seed":42,"iv":77}'), ('xor', '{"m":90}'), ('cat', '{"k":5}'), ('mulmod', '{"k":37,"b":11}')])
            c = f"=== 提议 {L} ===\n重点算子: diffuse, cat, xor, mulmod\n类型: 步骤\n算子: {op}\n参数: {prm}\n执行方式: inv\n反解式: （模拟）\n理由: （模拟）\n三图交叉证据: （模拟）\n置信度: {rnd.randint(10, 60)}\n若当选狼王，下一轮候选算子集: diffuse, cat, xor, mulmod, block, affine\n=== 结束 ==="
    else:
        opts = ctx.get('options') or ['DS-1']
        mv = rnd.choice(['赞成', '反对']) if ctx.get('motion') else '无'
        c = f"=== 投票 {L} ===\n投给: {rnd.choice(opts)}\n次选: 无\n撤回动议: {mv}\n理由: （模拟）\n=== 结束 ==="
    return {'id': rid, 'object': 'chat.completion', 'created': int(time.time()), 'model': body['model'], 'system_fingerprint': 'mock_fp',
            'choices': [{'index': 0, 'message': {'role': 'assistant', 'content': c, 'reasoning_content': '（模拟推理）'}, 'finish_reason': 'stop'}], 'usage': usage}


def _prog(name, label, **kw):
    with LOCK:
        PROGRESS.setdefault(name, {}).setdefault(label, {}).update(kw)


def run_session(s, key, label, kind, tag, system, user_text, img_dir, ctx, mock=False):
    """跑一个子代理（或主代理）在一个阶段里的会话，直到交出格式正确的块。"""
    cfg = s['cfg']
    name = s['name']
    persist_file = P('runs', name, 'sessions', 'persist', label + '.json') if cfg['persist'] and label != '主代理' else None
    prev = None
    if persist_file and os.path.exists(persist_file):
        with open(persist_file, encoding='utf-8') as fh:
            prev = json.load(fh)
    sess = prev['session_id'] if prev else str(uuid.uuid4())
    user_id = f"wolf-{re.sub(r'[^A-Za-z0-9]', '', name.replace('DS实验', 'e'))}-{label.replace('主代理', 'main')}-{sess[:8]}"
    extra = bonus_extra(s) if is_bonus(s) else None   # 附加轮：三张原图也放进工作目录和图片输入
    content = [{'type': 'text', 'text': user_text}] + (img_parts(img_dir, extra) if vision_on(s) and kind in ('提议', '主代理启动') else [])
    if prev:
        messages = [_flat(m) for m in prev['messages']] + [{'role': 'user', 'content': content if len(content) > 1 else user_text}]
    else:
        messages = [{'role': 'system', 'content': system if not callable(system) else system(sess)},
                    {'role': 'user', 'content': content if len(content) > 1 else user_text}]
    rec = {'label': label, 'kind': kind, 'tag': tag, 'session_id': sess, 'user_id': user_id, 'model': cfg['model'], 'effort': cfg['effort'],
           'started': now(), 'ended': None, 'calls': [], 'tool_calls': 0, 'code': [], 'cost': 0.0, 'status': 'running', 'error': None,
           'usage': {'prompt_tokens': 0, 'prompt_cache_hit_tokens': 0, 'completion_tokens': 0, 'reasoning_tokens': 0}}
    _prog(name, label, status='running', session_id=sess, calls=0, tool_calls=0, cost=0.0, last_id=None, error=None, kind=kind)
    ctx = dict(ctx, label=label, kind=kind, tag=tag, mode=s.get('mode', 'main'))
    tools = [py_tool(s)] if cfg['tools'] and kind != '投票' else None   # 投票阶段不需要看图
    repairs = 0
    final = ''
    cancel = CANCEL.get(name)
    try:
        for _turn in range(cfg['max_tool_calls'] + 6):
            if cancel and cancel.is_set():
                raise RuntimeError('已停止')
            body = {'model': cfg['model'], 'messages': messages, 'thinking': {'type': 'enabled'}, 'reasoning_effort': cfg['effort'],
                    'user_id': user_id, 'stream': False}
            if tools:
                body['tools'] = tools
                if rec['tool_calls'] >= cfg['max_tool_calls']:
                    body['tool_choice'] = 'none'
            if cfg.get('max_tokens'):
                body['max_tokens'] = int(cfg['max_tokens'])
            resp = mock_chat(body, ctx) if mock else deepseek.chat(key, body)
            ch = resp['choices'][0]
            msg = ch['message']
            u = resp.get('usage') or {}
            c = deepseek.cost(cfg['model'], u)
            rec['cost'] += c
            rec['usage']['prompt_tokens'] += u.get('prompt_tokens', 0) or 0
            rec['usage']['prompt_cache_hit_tokens'] += u.get('prompt_cache_hit_tokens', 0) or 0
            rec['usage']['completion_tokens'] += u.get('completion_tokens', 0) or 0
            rec['usage']['reasoning_tokens'] += ((u.get('completion_tokens_details') or {}).get('reasoning_tokens', 0) or 0)
            rec['calls'].append({'id': resp.get('id'), 'system_fingerprint': resp.get('system_fingerprint'), 'model': resp.get('model'),
                                 'created': resp.get('created'), 'finish_reason': ch.get('finish_reason'), 'usage': u})
            am = {'role': 'assistant', 'content': msg.get('content') or ''}
            if msg.get('reasoning_content') is not None:
                am['reasoning_content'] = msg['reasoning_content']
            if msg.get('tool_calls'):
                am['tool_calls'] = msg['tool_calls']
            messages.append(am)
            _prog(name, label, calls=len(rec['calls']), cost=round(rec['cost'], 4), last_id=resp.get('id'))
            if msg.get('tool_calls'):
                for tc in msg['tool_calls']:
                    rec['tool_calls'] += 1
                    fn = (tc.get('function') or {})
                    if fn.get('name') == 'python' and rec['tool_calls'] <= cfg['max_tool_calls']:
                        try:
                            code = json.loads(fn.get('arguments') or '{}').get('code', '')
                        except Exception:
                            code = fn.get('arguments') or ''
                        res = sandbox.run_python(code, img_dir, extra)
                        rec['code'].append({'call_id': tc.get('id'), 'code': code, 'output': res['output'], 'returncode': res['returncode'], 'seconds': res['seconds'], 'blocked': res.get('blocked', False)})
                        out = res['output']
                    else:
                        out = 'python 工具调用次数已用完。请直接给出最终答案块。'
                    messages.append({'role': 'tool', 'tool_call_id': tc.get('id'), 'content': out})
                _prog(name, label, tool_calls=rec['tool_calls'])
                continue
            final = msg.get('content') or ''
            f, raw = find_block(final, kind, label if kind != '主代理启动' else None)
            if raw or repairs >= 2:
                break
            repairs += 1
            hdr = f'=== {kind} {label} ===' if kind != '主代理启动' else f'=== 主代理启动 {PREFIX} ==='
            messages.append({'role': 'user', 'content': f'你的回复里没有找到格式正确的 `{hdr}` 块（以 `=== 结束 ===` 收尾）。请只按提示里的输出格式重新输出这一个块。'})
        rec['status'] = 'done' if find_block(final, kind, label if kind != '主代理启动' else None)[1] else 'bad_format'
    except Exception as ex:
        rec['status'] = 'error'
        rec['error'] = f'{type(ex).__name__}: {ex}'
    rec['ended'] = now()
    rec['final'] = final
    d = P('runs', name, 'sessions', tag)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, label + '.json'), 'w', encoding='utf-8') as fh:
        json.dump({'rec': rec, 'messages': messages}, fh, ensure_ascii=False, indent=1)
    if persist_file and rec['status'] == 'done':
        os.makedirs(os.path.dirname(persist_file), exist_ok=True)
        with open(persist_file, 'w', encoding='utf-8') as fh:
            json.dump({'session_id': sess, 'messages': messages}, fh, ensure_ascii=False)
    _prog(name, label, status=rec['status'], error=rec['error'], cost=round(rec['cost'], 4))
    return rec


def summary(rec):
    return {k: rec[k] for k in ('label', 'kind', 'session_id', 'user_id', 'model', 'effort', 'started', 'ended', 'tool_calls', 'cost', 'status', 'error', 'usage')} | \
        {'ids': [c['id'] for c in rec['calls']], 'fingerprints': sorted({c['system_fingerprint'] for c in rec['calls'] if c['system_fingerprint']}),
         'n_code': len(rec['code'])}


# ---------------------------------------------------------------- 运行一个阶段
def phase_tag(s):
    return f"R{s['round']}_{s['phase']}"


def ensure_cur(s):
    if not s.get('cur') or s['cur'].get('round') != s['round']:
        s['cur'] = {'round': s['round'], 'k': k_now(s), 'startup': None, 'proposals': {}, 'votes': {}, 'agents': {}}
    s['cur'].setdefault('agents', {}).setdefault(s['phase'], {})
    return s['cur']


def run_phase(name, key, only=None, mock=False):
    """并行跑本阶段全部（或指定的）子代理。已成功的子代理不重跑。"""
    with LOCK:
        if RUNNING.get(name):
            raise ValueError('本阶段正在运行')
        s = load(name)
        if s['done']:
            raise ValueError('实验已结束')
        if not key and not mock:
            raise ValueError('没有 API key')
        RUNNING[name] = True
        CANCEL[name] = threading.Event()
        PROGRESS[name] = {}
    try:
        _run_phase(name, key, only, mock)
    finally:
        with LOCK:
            RUNNING[name] = False


def _run_phase(name, key, only, mock):
    with LOCK:
        s = load(name)
        cur = ensure_cur(s)
        ph, tag = s['phase'], phase_tag(s)
        save(s)
    img_dir = cur_dir(s)
    od = P('outbox', name, tag)
    os.makedirs(od, exist_ok=True)
    if ph == '提议':
        for x in 'ABC':
            shutil.copyfile(os.path.join(img_dir, x + '.png'), os.path.join(od, x + '.png'))
    first_src = not s['cfg']['persist'] or s['round'] == 1
    # 第 1 轮先由主代理启动
    if ph == '提议' and s['round'] == 1 and not is_bonus(s) and not (cur.get('startup') and cur['startup'].get('ok')):
        up = prompt_startup(s)
        _write_prompt(od, '主代理', '（主代理系统提示见会话记录）', up)
        rec = run_session(s, key, '主代理', '主代理启动', tag, lambda sess: sys_main(s, sess), up, img_dir, {}, mock)
        f, raw = find_block(rec.get('final', ''), '主代理启动', None)
        with LOCK:
            s = load(name); cur = ensure_cur(s)
            cur['startup'] = {'ok': bool(raw), 'set': wolf.opset((f or {}).get('初始候选算子集')), 'note': (f or {}).get('说明', ''), 'raw': raw or rec.get('final', ''), 'agent': summary(rec)}
            s['cost'] = round(s.get('cost', 0) + rec['cost'], 6)
            save(s)
            if raw:
                board(s, f"### [{now()}] 主代理启动（会话 `{rec['session_id']}`，请求 id {', '.join('`' + i + '`' for i in summary(rec)['ids'])}）\n\n{raw.strip()}")
        if not raw:
            raise RuntimeError('主代理没有交出启动块：' + (rec.get('error') or rec['status']))
    with LOCK:
        s = load(name); cur = ensure_cur(s)
    todo = [L for L in labels(s) if (only is None or L in only) and cur['agents'][ph].get(L, {}).get('status') != 'done']
    ctx = {}
    if ph == '投票':
        ctx['options'] = [pid for pid, p in cur['proposals'].items() if p['valid'] and p['type'] == '步骤']
        ctx['motion'] = any(p['type'] == '撤回' and p['valid'] for p in cur['proposals'].values())
    else:
        ctx['can_retract'] = len(s['stack']) > 1 and s['retractions'] < MAX_RETRACT
    jobs = {}
    for L in todo:
        up = prompt_propose(s, L, first_src) if ph == '提议' else prompt_vote(s, L)
        if ph == '提议' and s['round'] == 1 and s.get('bridge'):
            up = s['bridge'] + up
        _write_prompt(od, L, None, up)
        jobs[L] = up
    for L in todo:
        _prog(name, L, status='queued')
    with ThreadPoolExecutor(max_workers=min(16, max(1, len(todo)))) as ex:
        futs = {ex.submit(run_session, s, key, L, ph, tag, (lambda sess, L=L: sys_prompt(s, L, sess)), jobs[L], img_dir, ctx, mock): L for L in todo}
        for fu in as_completed(futs):
            L = futs[fu]
            rec = fu.result()
            _absorb(name, L, rec)
    with LOCK:
        s = load(name)
        write_collect(s)


def _write_prompt(od, label, system, text):
    with open(os.path.join(od, label + '.md'), 'w', encoding='utf-8') as fh:
        fh.write(text)


def _absorb(name, L, rec):
    with LOCK:
        s = load(name)
        cur = ensure_cur(s)
        ph = s['phase']
        cur['agents'][ph][L] = summary(rec)
        s['cost'] = round(s.get('cost', 0) + rec['cost'], 6)
        os.makedirs(P('inbox', name), exist_ok=True)
        with open(P('inbox', name, f"{phase_tag(s)}_{L}.md"), 'w', encoding='utf-8') as fh:
            fh.write(rec.get('final', ''))
        f, raw = find_block(rec.get('final', ''), ph, L)
        if raw:
            if ph == '提议':
                cur['proposals'][L] = parse_proposal(s, f, raw)
            else:
                cur['votes'][L] = parse_vote(f, raw)
        save(s)
        write_collect(s)


def stop(name):
    for d in (CANCEL, AUTO_STOP):
        ev = d.get(name)
        if ev:
            ev.set()


# ---------------------------------------------------------------- 一键跑完
def missing_now(name):
    s = load(name)
    cur = s.get('cur') or {}
    if cur.get('round') != s['round']:
        return labels(s)
    got = cur.get('proposals', {}) if s['phase'] == '提议' else cur.get('votes', {})
    return [L for L in labels(s) if L not in got]


def auto_run(name, key, mock=False, retries=2, max_cost=None, gate=None):
    """运行本阶段 → 没交的子代理再跑（最多 retries 次）→ 收束，循环到实验结束，最后与真原图比对。
    重跑后仍没交的：不超过一半就按弃权收束（消息板上写明），超过一半就停下，等人看。
    max_cost：本场累计费用到了这个数（美元）就停下，不再开新的阶段（实验组用）。
    gate：每个阶段开跑前调用 gate(停止事件)，可以在里面等（实验组用它避开高峰时段）。"""
    with LOCK:
        if AUTO.get(name) or RUNNING.get(name):
            raise ValueError('正在运行')
        s = load(name)
        if s['done']:
            raise ValueError('实验已结束')
        if not key and not mock:
            raise ValueError('没有 API key')
        AUTO[name] = True
        ev = AUTO_STOP[name] = threading.Event()
    try:
        while True:
            s = load(name)
            if s['done'] or ev.is_set():
                break
            if max_cost is not None and s.get('cost', 0) >= max_cost:
                raise RuntimeError(f"本场累计费用 ${s.get('cost', 0):.2f} 已到上限 ${max_cost:.2f}，一键跑完停下")
            if s['round'] > MAX_AUTO_ROUNDS:
                raise RuntimeError(f'已经到第 {s["round"]} 轮，一键跑完到此为止（上限 {MAX_AUTO_ROUNDS} 轮）')
            if gate and missing_now(name):
                gate(ev)
                if ev.is_set():
                    break
            for _ in range(retries + 1):
                if not missing_now(name) or ev.is_set():
                    break
                run_phase(name, key, None, mock)    # 已交的子代理不会重跑
            if ev.is_set():
                break
            miss = missing_now(name)
            if len(miss) > s['cfg']['n'] // 2:
                raise RuntimeError(f"重跑 {retries} 次后还有 {len(miss)} 个子代理没交（{'、'.join(miss)}），超过一半，一键跑完停下。"
                                   '请看表格里的错误，再决定重跑或强制收束。')
            if miss:
                board(s, f"### [{now()}] 程序：一键跑完\n\n第 {s['round']} 轮{s['phase']}阶段，{'、'.join(miss)} 重跑 {retries} 次后仍没有交出格式正确的块，按弃权收束。")
            close_phase(name, force=bool(miss))
        s = load(name)
        if s['done'] and not s.get('truth') and os.path.isdir(orig_dir(s['group'])):
            truth(name)
    finally:
        with LOCK:
            AUTO[name] = False


# ---------------------------------------------------------------- 收束
def close_phase(name, force=False):
    with LOCK:
        if RUNNING.get(name):
            raise ValueError('本阶段还在运行')
        s = load(name)
        cur = s.get('cur')
        if not cur or cur.get('round') != s['round']:
            raise ValueError('本阶段还没有运行')
        ph = s['phase']
        got = cur['proposals'] if ph == '提议' else cur['votes']
        missing = [L for L in labels(s) if L not in got]
        if missing and not force:
            raise ValueError('还缺：' + '，'.join(missing) + '。可以重跑缺的子代理，或强制收束（缺的算弃权）')
        if ph == '提议':
            return _close_propose(s, missing)
        return _close_vote(s, missing)


def _close_propose(s, missing):
    cur = s['cur']
    sec = []
    for pid in sorted(cur['proposals'], key=lambda x: int(x.split('-')[1])):
        p = cur['proposals'][pid]
        a = cur['agents']['提议'].get(pid, {})
        flag = '' if p['valid'] else f"\n\n> 程序校验：**无效**，{p['invalid_reason']}"
        sec.append(f"### [{now()}] 提议 {pid}（会话 `{a.get('session_id')}`，请求 id {', '.join('`' + i + '`' for i in a.get('ids', []))}，python 调用 {a.get('n_code', 0)} 次）\n\n{p['raw'].strip()}{flag}")
    v = [pid for pid, p in cur['proposals'].items() if p['valid'] and p['type'] == '步骤']
    sec.append(f"### [{now()}] 程序：第 {s['round']} 轮提议收齐\n\n共 {len(cur['proposals'])} 个提议，其中可当选的步骤提议 {len(v)} 个，撤回动议 {sum(p['type'] == '撤回' for p in cur['proposals'].values())} 个。"
               + (f"未交：{'、'.join(missing)}。" if missing else '') + '进入投票。')
    board(s, f"<!-- 第{s['round']}轮 提议 -->\n\n" + '\n\n'.join(sec))
    s['phase'] = '投票'
    save(s)
    write_collect(s)
    return '进入投票阶段'


def _close_vote(s, missing):
    n = s['name']
    rd = s['cur']
    steps = {pid: p for pid, p in rd['proposals'].items() if p['type'] == '步骤' and p['valid']}
    tally = {pid: 0 for pid in steps}
    abst = list(missing)
    for voter, v in rd['votes'].items():
        if v['to'] in tally:
            tally[v['to']] += 1
        else:
            abst.append(voter)
    has_motion = any(p['type'] == '撤回' and p['valid'] for p in rd['proposals'].values())
    yes = sum(1 for v in rd['votes'].values() if v['retract'] == '赞成') if has_motion else 0
    need = retract_pass(s)
    rec = {'round': s['round'], 'k': rd['k'], 'tally': tally, 'cross': {pid: 0 for pid in steps}, 'abstain': abst, 'retract_yes': yes,
           'votes': {a: {'to': b['to'], 'second': b['second'], 'retract': b['retract']} for a, b in rd['votes'].items()},
           'proposals': {a: {'type': b['type'], 'valid': b['valid'], 'spec': b.get('spec'), 'focus': b['focus'],
                             'cross_evidence': b['fields'].get('三图交叉证据', ''), 'conf': b['fields'].get('置信度', '')} for a, b in rd['proposals'].items()},
           'agents': rd['agents'], 'startup': (rd.get('startup') or {}).get('set'), 'cand_in_force': s['cand'], 'prev_king': s['king']}
    vsec = []
    for pid in sorted(rd['votes'], key=lambda x: int(x.split('-')[1])):
        a = rd['agents']['投票'].get(pid, {})
        vsec.append(f"### [{now()}] 投票 {pid}（会话 `{a.get('session_id')}`，请求 id {', '.join('`' + i + '`' for i in a.get('ids', []))}）\n\n{rd['votes'][pid]['raw'].strip()}")
    board(s, f"<!-- 第{s['round']}轮 投票 -->\n\n" + '\n\n'.join(vsec))
    lines = [f"### [{now()}] 程序：第 {s['round']} 轮计票与执行", '', '| 提议 | 得票 |', '|---|---|']
    for pid in sorted(tally, key=lambda x: -tally[x]):
        if tally[pid]:
            lines.append(f'| {pid} | {tally[pid]} |')
    lines.append(f"\n弃权、无效票或未交：{'、'.join(abst) or '无'}。" + (f"撤回动议赞成 {yes} 票（需 ≥{need}）。" if has_motion else ''))
    if has_motion and yes >= need:
        top = s['stack'].pop()
        s['retractions'] += 1
        rec.update(outcome='retract', retracted_k=top['step']['k'], king=None)
        lines.append(f"\n**撤回通过**：撤掉 f{top['step']['k']} = {top['step']['op']}，回到上一张中间图。本组已用撤回 {s['retractions']}/{MAX_RETRACT}。狼王与公共候选集保持不变。")
    elif not tally or max(tally.values()) == 0:
        rec.update(outcome='void', king=None)
        lines.append('\n**流局**：撤回未通过，且没有步骤提议得票。本轮不执行任何步骤，狼王与候选集不变。')
    else:
        best = max(tally.values())
        tied = sorted([pid for pid in tally if tally[pid] == best], key=lambda x: int(x.split('-')[1]))
        how = '得票最高'
        if len(tied) > 1:
            if s['king'] in tied:
                king, how = s['king'], '同票，上轮狼王优先'
            else:
                seed = 10000 + s['group'] * 100 + s['round']
                king, how = random.Random(seed).choice(tied), f'同票，抽签（种子 {seed}）'
        else:
            king = tied[0]
        spec = steps[king]['spec']
        k = rd['k']
        nd = f"S{len(s['stack'])}_R{s['round']}"
        out = P('runs', n, 'img', nd)
        ex = wolf.node('step', cur_dir(s), out, json.dumps(spec, ensure_ascii=False))
        if 'error' in ex:
            raise RuntimeError('执行失败：' + ex['error'])
        s['stack'].append({'dir': nd, 'step': {'k': k, 'op': spec['op'], 'p': ex['p'], 'method': spec['method'], 'round': s['round'], 'king': king}})
        changed = s['king'] is not None and s['king'] != king
        s['king'] = king
        if steps[king]['next_cand']:
            s['cand'] = steps[king]['next_cand']
        rec.update(outcome='step', king=king, how=how, winner_spec=spec, exec=ex, king_changed=changed, new_cand=s['cand'])
        rc = '；'.join(f"{x}: {v['recheck_diff_pixels']} 像素不同（MAE {v['recheck_mae']}），反解改动了 {v['changed_vs_input']} 像素" for x, v in ex['images'].items())
        lines.append(f"\n**狼王：{king}**（{how}{'，换王' if changed else ''}）。执行 f{k} = `{spec['op']}` 参数 `{json.dumps(ex['p'], ensure_ascii=False)}`，执行方式 `{json.dumps(spec['method'], ensure_ascii=False)}`，算子在该参数下为 {ex['kind']}。")
        lines.append(f"\n复核 f{k}(反解结果) 与反解前图：{rc}。")
        lines.append(f"\n下一轮推荐候选算子集（狼王指定，非限制）：{', '.join(s['cand']) if s['cand'] else '（无）'}。")
    rec['result_md'] = '\n'.join(lines)
    s['rounds'].append(rec)
    if len(s['stack']) - 1 == STEPS:
        s['done'] = True
        pipe = [{'op': e['step']['op'], 'p': e['step']['p']} for e in reversed(s['stack'][1:])]
        fw = wolf.node('forward', cur_dir(s), P('runs', n, 'img', 'S0'), json.dumps(pipe))
        s['final'] = {'pipeline': pipe, 'forward_check': fw}
        res = '；'.join(f"{x}: {v['diff_pixels']} 像素不同" for x, v in fw['images'].items())
        lines.append(f"\n## {n} 结束\n\n得到的正向管线 f1→f4：`{json.dumps(pipe, ensure_ascii=False)}`。从反解出的“原图”正向重跑，与给定图比对：{res}。注意：四步都用精确逆时，正向重跑必然一致，最终判据是与真原图比对。")
        rec['result_md'] = '\n'.join(lines)
    else:
        s['round'] += 1
        s['phase'] = '提议'
    s['cur'] = None
    save(s)
    board(s, '\n'.join(lines))
    write_collect(s)
    return '\n'.join(lines)


def truth(name):
    s = load(name)
    if not s['done']:
        raise ValueError('实验还没结束')
    if len(s['stack']) == 1:
        raise ValueError('没有执行任何步骤，没有复原图')
    od = orig_dir(s['group'])
    if not os.path.isdir(od):
        raise ValueError('找不到本组原图：' + od)
    table, exact = compare_md(cur_dir(s), od)
    L = [f"### [{now()}] 程序：{name} 复原图与真原图比对", '', table, '', '**逐像素复原成功。**' if exact else '**没有逐像素复原。**']
    s['truth'] = '\n'.join(L)
    s['truth_exact'] = exact
    save(s)
    board(s, s['truth'])
    write_collect(s)
    return s['truth']


# ---------------------------------------------------------------- 收集文本（一键复制用）
def _agent_table(s, agents, order):
    rows = ['| 子代理 | 会话 id | user_id | DeepSeek 请求 id | system_fingerprint | python 调用 | 输入 tokens（缓存命中） | 输出 tokens（推理） | 费用 $ | 状态 |',
            '|---|---|---|---|---|---|---|---|---|---|']
    for L in order:
        a = agents.get(L)
        if not a:
            rows.append(f'| {L} | — | — | — | — | — | — | — | — | 未运行 |'); continue
        u = a.get('usage', {})
        rows.append(f"| {L} | `{a['session_id']}` | `{a['user_id']}` | {'<br>'.join('`' + str(i) + '`' for i in a['ids'])} | {', '.join(a['fingerprints'])} | {a['tool_calls']} | "
                    f"{u.get('prompt_tokens', 0)}（{u.get('prompt_cache_hit_tokens', 0)}） | {u.get('completion_tokens', 0)}（{u.get('reasoning_tokens', 0)}） | {a['cost']:.4f} | {a['status']}{'：' + a['error'] if a.get('error') else ''} |")
    return '\n'.join(rows)


def _phase_md(s, r, ph, cur):
    c = s['cfg']
    agents = (cur.get('agents') or {}).get(ph, {})
    k = cur.get('k')
    title = f"# {s['name']} · {'附加轮 · ' if is_bonus(s) else ''}第 {r} 轮 · {ph}阶段（本轮要找 f{k}）"
    head = [title, '',
            f"- 模型 `{c['model']}`，thinking 开，reasoning_effort = `{c['effort']}`；子代理 {c['n']} 个，每个一个独立会话（{'整场实验一个会话' if c['persist'] else '每阶段新开'}）；python 工具{'开' if c['tools'] else '关'}；图片输入{'开' if vision_on(s) else '关'}。",
            f"- 本阶段费用估算：${sum(a.get('cost', 0) for a in agents.values()):.4f}（全实验累计 ${s.get('cost', 0):.4f}）。", '']
    out = head
    if ph == '提议' and r == 1 and cur.get('startup'):
        su = cur['startup']
        a = su.get('agent', {})
        out += ['## 主代理启动', '', f"会话 `{a.get('session_id')}`，请求 id {', '.join('`' + i + '`' for i in a.get('ids', []))}", '', (su.get('raw') or '').strip(), '']
    out += ['## 子代理与真实 id', '', _agent_table(s, agents, labels(s)), '']
    items = cur['proposals'] if ph == '提议' else cur['votes']
    for L in labels(s):
        if L in items:
            raw = items[L]['raw'].strip()
            note = ''
            if ph == '提议' and not items[L]['valid']:
                note = f"\n\n> 程序校验：无效，{items[L]['invalid_reason']}"
            out += [f"## {L}（会话 `{agents.get(L, {}).get('session_id')}`）", '', raw + note, '']
        elif L in agents:
            out += [f"## {L}", '', f"（没有交出格式正确的块，状态 {agents[L]['status']}）", '']
    return '\n'.join(out)


def _code_md(s, tag):
    d = P('runs', s['name'], 'sessions', tag)
    if not os.path.isdir(d):
        return ''
    out = [f"# {s['name']} · {tag} · python 代码记录", '']
    files = sorted(os.listdir(d), key=lambda x: (x != '主代理.json', int(re.sub(r'\D', '', x) or 0)))
    for fn in files:
        with open(os.path.join(d, fn), encoding='utf-8') as fh:
            rec = json.load(fh)['rec']
        if not rec['code']:
            continue
        out.append(f"## {rec['label']}（会话 `{rec['session_id']}`）")
        for i, c in enumerate(rec['code'], 1):
            out += ['', f'### 第 {i} 次（{c["seconds"]} 秒，返回 {c["returncode"]}{"，有操作被拦截" if c.get("blocked") else ""}）', '', '```python', c['code'].rstrip(), '```', '', '输出：', '', '```', c['output'].rstrip(), '```']
        out.append('')
    return '\n'.join(out) if len(out) > 2 else ''


def write_collect(s):
    d = P('collect', s['name'])
    os.makedirs(d, exist_ok=True)
    cur = s.get('cur')
    if cur and cur.get('round') == s['round']:
        for ph in ('提议', '投票'):
            if (cur.get('agents') or {}).get(ph) or (ph == '提议' and cur.get('startup')):
                _w(os.path.join(d, f"R{s['round']:02d}_{ph}.md"), _phase_md(s, s['round'], ph, cur))
                code = _code_md(s, f"R{s['round']}_{ph}")
                if code:
                    _w(os.path.join(d, f"R{s['round']:02d}_{ph}_代码.md"), code)
    for rec in s['rounds']:
        r = rec['round']
        if not os.path.exists(os.path.join(d, f'R{r:02d}_结果.md')):
            _w(os.path.join(d, f'R{r:02d}_结果.md'), f"# {s['name']} · 第 {r} 轮 · 计票与执行\n\n" + rec.get('result_md', ''))
    if s.get('truth'):
        _w(os.path.join(d, 'Z_真原图比对.md'), s['truth'])


def _w(p, text):
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write(text)


def collect_text(name, which, r=None):
    """which: phase（R?_阶段）/ round / code / all / summary"""
    s = load(name)
    d = P('collect', name)
    if not os.path.isdir(d):
        return ''
    files = sorted(os.listdir(d))

    def rd(fn):
        return open(os.path.join(d, fn), encoding='utf-8').read()
    if which == 'all':
        return '\n\n---\n\n'.join(rd(f) for f in files if not f.endswith('_代码.md'))
    if which == 'allcode':
        return '\n\n---\n\n'.join(rd(f) for f in files if f.endswith('_代码.md'))
    if which == 'round':
        r = int(r)
        want = [f'R{r:02d}_提议.md', f'R{r:02d}_投票.md', f'R{r:02d}_结果.md']
        return '\n\n---\n\n'.join(rd(f) for f in want if f in files)
    if which == 'summary':
        return summary_md(s)
    if which in files:
        return rd(which)
    return ''


def summary_md(s):
    L = [f"# {s['name']} 汇总", '', f"- 模型 `{s['cfg']['model']}`，effort `{s['cfg']['effort']}`，子代理 {s['cfg']['n']} 个；累计费用估算 ${s.get('cost', 0):.4f}",
         f"- 进度：第 {s['round']} 轮 {s['phase']}阶段，{'已结束' if s['done'] else '进行中'}；撤回 {s['retractions']}/{MAX_RETRACT}",
         *([f"- 附加轮：公开原图，f1 = `{s['bonus']['f1']['op']}` {json.dumps(s['bonus']['f1']['p'])}，f2 = `{s['bonus']['f2']['op']}` {json.dumps(s['bonus']['f2']['p'])}，"
            f"f3 = `{s['bonus']['f3']}`、f4 = `{s['bonus']['f4']}`（参数未知）；"
            + (f"子代理接着 {s['from']} 的窗口" if s.get('from') else '子代理新开')] if is_bonus(s) else []), '',
         '| 轮 | 结果 | 狼王 | 票数 | 执行 |', '|---|---|---|---|---|']
    for r in s['rounds']:
        if r['outcome'] == 'retract':
            L.append(f"| {r['round']} | 撤回 f{r['retracted_k']}（{r['retract_yes']} 票） | — | — | — |")
        elif r['outcome'] == 'void':
            L.append(f"| {r['round']} | 流局 | — | — | — |")
        else:
            L.append(f"| {r['round']} | f{r['k']} | {r['king']}（{r['how']}） | {r['tally'][r['king']]} | `{r['winner_spec']['op']}` {json.dumps(r['exec']['p'], ensure_ascii=False)} |")
    if s.get('final'):
        L += ['', f"最终管线：`{json.dumps(s['final']['pipeline'], ensure_ascii=False)}`"]
    if s.get('truth'):
        L += ['', s['truth']]
    return '\n'.join(L)


def state_view(name):
    s = load(name)
    cur = s.get('cur') or {}
    ph = s['phase']
    agents = (cur.get('agents') or {}).get(ph, {})
    prog = PROGRESS.get(name, {})
    rows = []
    for L in labels(s):
        a = agents.get(L, {})
        p = prog.get(L, {})
        got = L in (cur.get('proposals', {}) if ph == '提议' else cur.get('votes', {}))
        rows.append({'label': L, 'status': p.get('status') or a.get('status') or '未运行', 'session_id': p.get('session_id') or a.get('session_id'),
                     'ids': a.get('ids') or ([p['last_id']] if p.get('last_id') else []), 'calls': p.get('calls', len(a.get('ids', []))),
                     'tool_calls': p.get('tool_calls', a.get('tool_calls', 0)), 'cost': p.get('cost', a.get('cost', 0)), 'error': p.get('error') or a.get('error'), 'got': got})
    su = cur.get('startup')
    files = sorted(os.listdir(P('collect', name))) if os.path.isdir(P('collect', name)) else []
    return {'name': name, 'mode': s.get('mode', 'main'), 'auto': bool(AUTO.get(name)), 'bonus': s.get('bonus'), 'prev_king': s.get('prev_king'),
            'from': s.get('from'), 'truth_exact': s.get('truth_exact'),
            'cfg': s['cfg'], 'round': s['round'], 'phase': ph, 'k': k_now(s), 'done': s['done'], 'king': s['king'], 'cand': s['cand'],
            'retractions': s['retractions'], 'stack': [e['step'] for e in s['stack'][1:]], 'cost': s.get('cost', 0), 'running': bool(RUNNING.get(name)),
            'agents': rows, 'startup': {'status': (prog.get('主代理') or {}).get('status') or ('done' if su and su.get('ok') else None)} if s['round'] == 1 and ph == '提议' and not is_bonus(s) else None,
            'rounds': [{'round': r['round'], 'outcome': r['outcome'], 'king': r.get('king')} for r in s['rounds']], 'files': files,
            'truth': s.get('truth'), 'final': s.get('final')}
