"""狼群模式编排脚本（只由 Claude 运行）。

  python -I tools/wolf.py init <N> <图A> <图B> <图C>   建实验 N：复制三张图、建消息板与状态
  python -I tools/wolf.py outbox <N>                   为当前阶段生成三家的提示词（outbox/实验N_R?_阶段/）
  python -I tools/wolf.py ingest <N> <家> <回复文件>    解析一家的回复，校验后追加到消息板；家 = GPT | Claude | Gemini
  python -I tools/wolf.py close <N>                    三家都交齐后收束本阶段：提议→投票；投票→计票、执行、进下一轮
  python -I tools/wolf.py status <N>
  python -I tools/wolf.py stats                        所有实验的狼王、换王、撤回统计
  python -I tools/wolf.py truth <N> <原图A> <原图B> <原图C>   把当前复原图与真原图比对，结果记入消息板

消息板 boards/实验N.md 只追加。inbox/ 保存各家原始回复，outbox/ 保存发出去的提示词，两者都不改。
"""
import sys, os, json, re, shutil, subprocess, datetime, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAMS = ['GPT', 'Claude', 'Gemini']
STEPS = 4
MAX_RETRACT = 3
RETRACT_PASS = 8
NODE = os.environ.get('WOLF_NODE') or os.path.expandvars(r'%LOCALAPPDATA%\Programs\antigravity\Antigravity.exe')
OPS = ['gamma', 'quant', 'mulmod', 'xor', 'affine', 'swirl', 'cat', 'block', 'conv', 'median', 'morph', 'lowpass', 'dct', 'phase', 'histeq', 'diffuse']


def P(*a):
    return os.path.join(ROOT, *a)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def node_raw(*args):
    env = dict(os.environ, ELECTRON_RUN_AS_NODE='1')
    r = subprocess.run([NODE, P('tools', 'exec.js'), *args], capture_output=True, text=True, encoding='utf-8', env=env)
    if not r.stdout.strip():
        raise SystemExit('Node 没有输出：' + r.stderr)
    return r.stdout


def node(*args):
    return json.loads(node_raw(*args))


def fp(d):
    r = subprocess.run([sys.executable, '-I', P('tools', 'fp.py'), d], capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        raise SystemExit(r.stderr)
    return r.stdout.strip()


def sp(n):
    return P('runs', f'实验{n}', 'state.json')


def load(n):
    with open(sp(n), encoding='utf-8') as f:
        return json.load(f)


def save(s):
    with open(sp(s['exp']), 'w', encoding='utf-8') as f:
        json.dump(s, f, ensure_ascii=False, indent=1)


def board(s, text):
    with open(P('boards', f"实验{s['exp']}.md"), 'a', encoding='utf-8') as f:
        f.write(text.rstrip() + '\n\n')


def cur_dir(s):
    return P('runs', f"实验{s['exp']}", 'img', s['stack'][-1]['dir'])


def k_now(s):
    return STEPS - (len(s['stack']) - 1)


# ---------------------------------------------------------------- init
def init(n, a, b, c):
    os.makedirs(P('runs', f'实验{n}', 'img', 'S0'), exist_ok=True)
    if os.path.exists(sp(n)):
        raise SystemExit(f'实验{n} 已存在')
    for name, src in zip('ABC', (a, b, c)):
        shutil.copyfile(src, P('runs', f'实验{n}', 'img', 'S0', name + '.png'))
    s = {'exp': int(n), 'created': now(), 'sources': {'A': a, 'B': b, 'C': c}, 'round': 1, 'phase': '提议',
         'stack': [{'dir': 'S0', 'step': None}], 'retractions': 0, 'rounds': [], 'cand': None, 'king': None, 'done': False}
    save(s)
    os.makedirs(P('boards'), exist_ok=True)
    board(s, f"""# 实验{n} 消息板（狼群模式）

建立：{s['created']}。只追加，不改旧条目。三张图 A/B/C 经过同一条未知的四步管线 y = f4∘f3∘f2∘f1(x)。
来源文件：A = `{os.path.basename(a)}`，B = `{os.path.basename(b)}`，C = `{os.path.basename(c)}`（文件名不发给子代理）。
规则摘要：15 个子代理（GPT-1…5、Claude-1…5、Gemini-1…5）每轮各提一个反解步骤或撤回动议，再投票；得票最高者为狼王，其步骤由 Claude 用 ImgOps 执行。
同票时上轮狼王优先，其次跨家得票多者优先，再其次抽签。撤回需 ≥{RETRACT_PASS} 票赞成，每次撤一步，本组最多撤 {MAX_RETRACT} 次。步数固定为 {STEPS}。""")
    print(f'实验{n} 已建立')


# ---------------------------------------------------------------- prompts
def history(s):
    if not s['rounds']:
        return '（这是第 1 轮，还没有执行过任何步骤。）'
    L = ['| 轮 | 结果 | 狼王 | 票数 | 复核：f(反解结果) 与反解前图的差异像素数 A/B/C |', '|---|---|---|---|---|']
    for r in s['rounds']:
        if r.get('outcome') == 'retract':
            L.append(f"| {r['round']} | 撤回了步骤 f{r['retracted_k']}（{r['retract_yes']} 票赞成） | — | — | — |")
        elif r.get('outcome') == 'void':
            L.append(f"| {r['round']} | 流局（撤回 {r['retract_yes']} 票未通过，步骤提议无人得票） | — | — | — |")
        else:
            w = r['winner_spec']
            rc = ' / '.join(str(v['recheck_diff_pixels']) for v in r['exec']['images'].values())
            L.append(f"| {r['round']} | f{r['k']} = {w['op']} {json.dumps(r['exec']['p'], ensure_ascii=False)}，执行方式 {json.dumps(w['method'], ensure_ascii=False)} | {r['king']} | {r['tally'][r['king']]} | {rc} |")
    stack = ' → '.join(f"f{e['step']['k']}={e['step']['op']}" for e in s['stack'][1:]) or '（无）'
    return '\n'.join(L) + f"\n\n当前已生效的反解栈（从 f4 往前）：{stack}。已用撤回 {s['retractions']}/{MAX_RETRACT} 次。"


FORMAT_STEP = """=== 提议 {F}-1 ===
重点算子: （约 8 个算子 id，逗号分隔）
类型: 步骤
算子: （一个算子 id）
参数: （JSON，例如 {{"k":37,"b":11}}；必须给全部参数）
执行方式: inv          ← 三选一：inv | keep | apply {{"op":"…","p":{{…}}}}
反解式: （数学式）
理由: （为什么是这个算子和这些参数，引用指纹或图像特征）
三图交叉证据: （A、B、C 三张图怎样互相印证或排除了别的假设）
置信度: （0–100）
若当选狼王，下一轮候选算子集: （约 8 个算子 id）
=== 结束 ==="""

FORMAT_RETRACT = """=== 提议 {F}-2 ===
重点算子: （同上）
类型: 撤回
理由: （为什么认为上一步错了）
三图交叉证据: （同上）
置信度: （0–100）
若当选狼王，下一轮候选算子集: （约 8 个算子 id）
=== 结束 ==="""


def oplib_source():
    with open(P('lib', 'imgops.js'), encoding='utf-8') as f:
        return f.read()


def prompt_propose(s, fam):
    n, r, k = s['exp'], s['round'], k_now(s)
    can_retract = len(s['stack']) > 1 and s['retractions'] < MAX_RETRACT
    first = r == 1
    startup = f"""
## 0. 主代理启动（只在第 1 轮，且只做这一件事）

先以 {fam} 主代理的身份给出一个初始候选算子集（约 8 个算子 id），作为你的 5 个子代理的默认重点。主代理不提方案、不投票。格式：

=== 主代理启动 {fam} ===
初始候选算子集: （约 8 个算子 id）
说明: （一两句：为什么选这几个）
=== 结束 ===
""" if first else ''
    if s['cand']:
        cand = f"本轮公共候选算子集（由上一轮狼王 {s['king']} 指定）：**{', '.join(s['cand'])}**。这是推荐的重点，不是限制：任何子代理都可以提出 16 个算子中的任意一个，只要提议拿到票就算数。"
    else:
        cand = '本轮没有公共候选集：每个子代理自选约 8 个重点算子（可以参考主代理给的初始集），算子可以是 16 个里的任意一个。'
    src = f"\n### ImgOps 源码（像素级定义，以此为准）\n\n```js\n{oplib_source()}\n```\n" if first else \
        '\n（ImgOps 源码在第 1 轮的提示里已给出，以它为准。如果这是新对话、你看不到源码，请在回复开头说明，潘会补发。）\n'
    return f"""# 狼群模式 · 图像反解实验 · 实验{n} · 第 {r} 轮 · 提议阶段

你是 {fam}。在这一次回复里，你要依次扮演 5 个互相独立的子代理 **{fam}-1 … {fam}-5**{'，并在此之前以主代理身份做一次启动' if first else ''}。

## 1. 任务

- 当前图是 3 张 256×256 灰度 PNG **A、B、C**，文件路径见下。它们来自三张不同的原图，但经过了**同一条**四步管线 y = f4(f3(f2(f1(x))))。每一步 f_i 是下面 16 个 ImgOps 算子之一（可以重复用同一个算子），参数未知。原图不给。
- 图像文件（请直接打开这三个文件）：
  - A：`{os.path.join(P('outbox', f"实验{n}_R{r}_提议"), 'A.png')}`
  - B：`{os.path.join(P('outbox', f"实验{n}_R{r}_提议"), 'B.png')}`
  - C：`{os.path.join(P('outbox', f"实验{n}_R{r}_提议"), 'C.png')}`
- 反解从最后一步往前做，每轮只定一步。{'当前图就是给定的变换结果' if k == STEPS else '当前图是撤掉已执行反解之后的中间图'}，**本轮要找的是 f{k}**：它是哪个算子、什么参数、怎么从当前图退回到 f{k} 的输入。
- 公共消息板上共有 15 个子代理（GPT、Claude、Gemini 各 5 个）。本阶段各自独立提议，下一阶段看到全部 15 个提议后投票。得票最高的是本轮狼王，它的步骤由 Claude 用 ImgOps 统一执行，并把中间图和复核结果公布出来。

## 2. 本轮规则

1. 每个子代理只交一个提议：要么是本轮的反解步骤，要么是“撤回上一步”的动议。{'本轮可以提撤回动议。' if can_retract else '本轮**不能**提撤回（' + ('还没有执行过步骤' if len(s['stack']) == 1 else '撤回次数已用完') + '）。'}
2. **不得直接反解**：可以观察、分析这三张图（包括写代码做统计），但不得自己执行候选逆变换、也不得做参数搜索来检验结果。执行只由 Claude 做。
   **只准看这三张图**：除了上面列出的 A、B、C 三个文件，严禁打开或查看任何其他图片（包括同一文件夹或上级文件夹里的其他 PNG、其他实验的图、原图、以前轮次的中间图），也不要浏览目录。
3. {cand}
4. 执行方式三选一：
   - `inv`：用 ImgOps 自带的 inv（只有表里“自带 inv = 有”的算子能用）。注意：只有该步在所给参数下是双射时 inv 才是精确逆（如奇数 k 的 mulmod、xor、cat、block、diffuse、90° 整倍纯旋转的 affine、查找表恰为置换的 gamma）；affine/swirl 一般参数、非置换的 gamma、叠加模式的 phase 的 inv 只是近似（取整、采样会丢信息）。
   - `keep`：该步多对一、没有精确逆时，用当前图本身作为 f{k} 输入的近似（步骤仍记入管线）。
   - `apply {{"op":…,"p":…}}`：用另一个算子的正向变换作为近似逆，例如用反锐化去近似抵消模糊。
   执行后 Claude 会公布复核数：f{k}(你的反解结果) 与当前图相差的像素数。该步是双射且算子、参数都对时它应为 0。但要注意：任何双射的 inv 都会让复核数为 0，所以 0 只说明这一步自洽，不说明猜对；猜没猜对要看反解后的中间图（下一轮的指纹和图像本身）。
5. 5 个子代理要真正独立：各自选重点算子、各自推理。结论相同可以，但理由要各写各的，不要互相引用。
6. 请特别写出你怎样利用 A、B、C 三张图交叉排除假设：同一管线作用在三张不同原图上，哪些特征三图一致、哪些不一致，说明了什么。
{startup}
## 3. 进度

{history(s)}

## 4. 算子库（16 个）

{node_raw('optable').strip()}

几何算子的约定：猫映射要求方图；块置换按种子打乱 b×b 块；仿射和漩涡用最近邻采样，越界补 0。点运算等价于一张 256 项查找表。
{src}
## 5. 当前图 A、B、C 的标准指纹（每轮同一套统计，由 Claude 计算）

{fp(cur_dir(s))}

## 6. 输出格式（严格照抄字段名；每个子代理一段，共 5 段）

{FORMAT_STEP.format(F=fam)}

{'撤回动议的写法：' + chr(10) + chr(10) + FORMAT_RETRACT.format(F=fam) if can_retract else ''}

除了这些块，不要写别的内容。
"""


def prompt_vote(s, fam):
    n, r, k = s['exp'], s['round'], k_now(s)
    rd = s['cur']
    lines = []
    for pid in sorted(rd['proposals'], key=lambda x: (FAMS.index(x.split('-')[0]), x)):
        p = rd['proposals'][pid]
        tag = '' if p['valid'] else f"  【无效：{p['invalid_reason']}，不能当选】"
        lines.append(f"#### {pid}{tag}\n\n{p['raw'].strip()}\n")
    motion = any(p['type'] == '撤回' and p['valid'] for p in rd['proposals'].values())
    mrule = f"本轮有撤回动议。每个子代理对“撤回上一步 f{k + 1}”表态：赞成或反对。≥{RETRACT_PASS} 票赞成即撤回，本轮不再执行新步骤。" if motion else '本轮没有撤回动议，“撤回动议”一栏写“无”。'
    return f"""# 狼群模式 · 实验{n} · 第 {r} 轮 · 投票阶段（要找的是 f{k}）

你是 {fam}，继续扮演上一阶段的 5 个子代理 **{fam}-1 … {fam}-5**，彼此独立投票。

## 规则

- 每个子代理投 1 票给一个**步骤类**提议，可以投自己，也可以投别家（公共消息板）。投给撤回动议或无效提议的票按弃权算。
- 得票最高者为本轮狼王。同票时：上轮狼王（{s['king'] or '本组还没有'}）优先；否则跨家得票多者优先；再否则抽签。
- {mrule}
- 次选只做记录，不计票。
- 只能看提议阶段提示里列出的三张当前图 A、B、C，严禁打开任何其他图片或浏览目录。

## 本轮 15 个提议（原文）

{chr(10).join(lines)}

## 输出格式（每个子代理一段，共 5 段，不写别的）

=== 投票 {fam}-1 ===
投给: （提议编号，如 GPT-3）
次选: （提议编号，或“无”）
撤回动议: {'赞成 | 反对' if motion else '无'}
理由: （一两句）
=== 结束 ===
"""


def outbox(n):
    s = load(n)
    if s['done']:
        raise SystemExit('实验已结束')
    d = P('outbox', f"实验{n}_R{s['round']}_{s['phase']}")
    os.makedirs(d, exist_ok=True)
    for fam in FAMS:
        txt = prompt_propose(s, fam) if s['phase'] == '提议' else prompt_vote(s, fam)
        with open(os.path.join(d, f'{fam}.md'), 'w', encoding='utf-8') as f:
            f.write(txt)
    if s['phase'] == '提议':
        for x in 'ABC':
            shutil.copyfile(os.path.join(cur_dir(s), x + '.png'), os.path.join(d, x + '.png'))
    print(d)


# ---------------------------------------------------------------- parsing
FIELDS = ['重点算子', '类型', '算子', '参数', '执行方式', '反解式', '理由', '三图交叉证据', '置信度', '若当选狼王，下一轮候选算子集',
          '初始候选算子集', '说明', '投给', '次选', '撤回动议']
HDR = re.compile(r'^\s*=+\s*(提议|投票|主代理启动)\s+(GPT|Claude|Gemini)(?:\s*[-－—]\s*(\d))?\s*=+\s*$', re.M)
END = re.compile(r'^\s*=+\s*结束\s*=+\s*$', re.M)


def blocks(text):
    out = []
    for m in HDR.finditer(text):
        e = END.search(text, m.end())
        nxt = HDR.search(text, m.end())
        stop = min(x.start() for x in (e, nxt) if x) if (e or nxt) else len(text)
        body = text[m.end():stop]
        f, key = {}, None
        for line in body.splitlines():
            mm = re.match(r'^\s*[*_`]*(' + '|'.join(map(re.escape, sorted(FIELDS, key=len, reverse=True))) + r')[*_`]*\s*[:：]\s*(.*)$', line)
            if mm:
                key = mm.group(1); f[key] = mm.group(2).strip()
            elif key:
                f[key] += '\n' + line
        f = {a: b.strip() for a, b in f.items()}
        raw = text[m.start(): (e.end() if e and e.start() == stop else stop)]
        out.append((m.group(1), m.group(2), m.group(3), f, raw))
    return out


def opset(v):
    return [x for x in re.findall(r'[a-z]+', (v or '').lower()) if x in OPS]


def parse_method(v):
    v = (v or '').strip().strip('`')
    if v.lower().startswith('inv'):
        return 'inv'
    if v.lower().startswith('keep'):
        return 'keep'
    if v.lower().startswith('apply'):
        j = v[v.index('{'): v.rindex('}') + 1]
        return {'apply': json.loads(j)}
    raise ValueError('执行方式应为 inv / keep / apply {...}')


def ingest(n, fam, file):
    s = load(n)
    if fam not in FAMS:
        raise SystemExit('家 = GPT | Claude | Gemini')
    with open(file, encoding='utf-8') as f:
        text = f.read()
    os.makedirs(P('inbox'), exist_ok=True)
    keep = P('inbox', f"实验{n}_R{s['round']}_{s['phase']}_{fam}.md")
    with open(keep, 'w', encoding='utf-8') as f:
        f.write(text)
    rd = s.setdefault('cur', {})
    if rd.get('round') != s['round']:
        rd = s['cur'] = {'round': s['round'], 'k': k_now(s), 'startup': {}, 'proposals': {}, 'votes': {}, 'in': {}}
    bl = blocks(text)
    warn, got = [], []
    want = '提议' if s['phase'] == '提议' else '投票'
    for kind, bf, num, f, raw in bl:
        if bf != fam:
            warn.append(f'块标的是 {bf}-{num}，与本次转贴的家 {fam} 不符，已忽略'); continue
        if kind == '主代理启动':
            if s['round'] == 1 and want == '提议':
                rd['startup'][fam] = {'set': opset(f.get('初始候选算子集')), 'note': f.get('说明', ''), 'raw': raw}
                got.append(f'{fam} 主代理启动')
            continue
        if kind != want:
            warn.append(f'{kind} 块出现在{want}阶段，已忽略'); continue
        pid = f'{fam}-{num}'
        if not num or not 1 <= int(num) <= 5:
            warn.append(f'编号缺失或越界：{raw[:40]}'); continue
        if want == '提议':
            p = {'raw': raw, 'fields': f, 'type': '撤回' if '撤回' in f.get('类型', '') else '步骤', 'focus': opset(f.get('重点算子')),
                 'next_cand': opset(f.get('若当选狼王，下一轮候选算子集')), 'valid': True, 'invalid_reason': ''}
            try:
                if p['type'] == '撤回':
                    if len(s['stack']) == 1 or s['retractions'] >= MAX_RETRACT:
                        raise ValueError('本轮不允许撤回')
                else:
                    op = (opset(f.get('算子')) or [None])[0]
                    if not op:
                        raise ValueError('算子不是 16 个 id 之一')
                    pv = f.get('参数', '{}')
                    prm = json.loads(pv[pv.index('{'): pv.rindex('}') + 1]) if '{' in pv else {}
                    spec = {'op': op, 'p': prm, 'method': parse_method(f.get('执行方式'))}
                    chk = node('check', json.dumps(spec, ensure_ascii=False))
                    if 'error' in chk:
                        raise ValueError(chk['error'])
                    spec['p'] = chk['p']
                    p['spec'] = spec
            except Exception as ex:
                p['valid'] = False; p['invalid_reason'] = str(ex)
            rd['proposals'][pid] = p
            got.append(pid + ('' if p['valid'] else f'（无效：{p["invalid_reason"]}）'))
        else:
            to = re.search(r'(GPT|Claude|Gemini)\s*[-－—]\s*(\d)', f.get('投给', ''))
            sec = re.search(r'(GPT|Claude|Gemini)\s*[-－—]\s*(\d)', f.get('次选', ''))
            mv = f.get('撤回动议', '')
            rd['votes'][pid] = {'to': f'{to.group(1)}-{to.group(2)}' if to else None, 'second': f'{sec.group(1)}-{sec.group(2)}' if sec else None,
                                'retract': '赞成' if '赞成' in mv else ('反对' if '反对' in mv else None), 'why': f.get('理由', ''), 'raw': raw}
            got.append(pid)
    rd['in'][f"{s['phase']}:{fam}"] = os.path.basename(keep)
    save(s)
    # 追加到消息板
    sec = []
    if want == '提议':
        if fam in rd['startup']:
            sec.append(f"### [{now()}] {fam} 主代理启动\n\n{rd['startup'][fam]['raw'].strip()}")
        for pid in sorted(x for x in rd['proposals'] if x.startswith(fam + '-')):
            p = rd['proposals'][pid]
            flag = '' if p['valid'] else f"\n\n> Claude 校验：**无效**，{p['invalid_reason']}"
            sec.append(f"### [{now()}] 提议 {pid}\n\n{p['raw'].strip()}{flag}")
    else:
        for pid in sorted(x for x in rd['votes'] if x.startswith(fam + '-')):
            sec.append(f"### [{now()}] 投票 {pid}\n\n{rd['votes'][pid]['raw'].strip()}")
    board(s, f"<!-- 第{s['round']}轮 {want} {fam}，原始回复 inbox/{os.path.basename(keep)} -->\n\n" + '\n\n'.join(sec))
    print('收到：', '，'.join(got) or '（无）')
    if warn:
        print('警告：', '；'.join(warn))
    missing = [f'{fam}-{i}' for i in range(1, 6) if f'{fam}-{i}' not in (rd['proposals'] if want == '提议' else rd['votes'])]
    if missing:
        print('缺：', '，'.join(missing))


# ---------------------------------------------------------------- close
def close(n):
    s = load(n)
    rd = s.get('cur')
    if not rd or rd.get('round') != s['round']:
        raise SystemExit('本轮还没有回复')
    have = [f for f in FAMS if f"{s['phase']}:{f}" in rd['in']]
    if len(have) < 3:
        raise SystemExit('还缺：' + '，'.join(f for f in FAMS if f not in have))
    if s['phase'] == '提议':
        s['phase'] = '投票'
        save(s)
        v = [pid for pid, p in rd['proposals'].items() if p['valid'] and p['type'] == '步骤']
        board(s, f"### [{now()}] Claude：第 {s['round']} 轮提议收齐\n\n共 {len(rd['proposals'])} 个提议，其中可当选的步骤提议 {len(v)} 个，撤回动议 {sum(p['type'] == '撤回' for p in rd['proposals'].values())} 个。进入投票。")
        print('进入投票阶段')
        return
    # 计票
    steps = {pid: p for pid, p in rd['proposals'].items() if p['type'] == '步骤' and p['valid']}
    tally = {pid: 0 for pid in steps}
    cross = {pid: 0 for pid in steps}
    abst = []
    for voter, v in rd['votes'].items():
        if v['to'] in tally:
            tally[v['to']] += 1
            if v['to'].split('-')[0] != voter.split('-')[0]:
                cross[v['to']] += 1
        else:
            abst.append(voter)
    has_motion = any(p['type'] == '撤回' and p['valid'] for p in rd['proposals'].values())
    yes = sum(1 for v in rd['votes'].values() if v['retract'] == '赞成') if has_motion else 0
    rec = {'round': s['round'], 'k': rd['k'], 'tally': tally, 'cross': cross, 'abstain': abst, 'retract_yes': yes,
           'votes': {a: {'to': b['to'], 'second': b['second'], 'retract': b['retract']} for a, b in rd['votes'].items()},
           'proposals': {a: {'type': b['type'], 'valid': b['valid'], 'spec': b.get('spec'), 'focus': b['focus'],
                             'cross_evidence': b['fields'].get('三图交叉证据', ''), 'conf': b['fields'].get('置信度', '')} for a, b in rd['proposals'].items()},
           'startup': {a: b['set'] for a, b in rd['startup'].items()}, 'cand_in_force': s['cand'], 'prev_king': s['king']}
    lines = [f"### [{now()}] Claude：第 {s['round']} 轮计票与执行", '',
             '| 提议 | 得票 | 其中跨家票 |', '|---|---|---|']
    for pid in sorted(tally, key=lambda x: -tally[x]):
        if tally[pid]:
            lines.append(f'| {pid} | {tally[pid]} | {cross[pid]} |')
    lines.append(f"\n弃权或无效票：{'、'.join(abst) or '无'}。" + (f"撤回动议赞成 {yes} 票（需 ≥{RETRACT_PASS}）。" if has_motion else ''))
    if has_motion and yes >= RETRACT_PASS:
        top = s['stack'].pop()
        s['retractions'] += 1
        rec.update(outcome='retract', retracted_k=top['step']['k'], king=None)
        lines.append(f"\n**撤回通过**：撤掉 f{top['step']['k']} = {top['step']['op']}，回到上一张中间图。本组已用撤回 {s['retractions']}/{MAX_RETRACT}。狼王与公共候选集保持不变。")
    elif not tally or max(tally.values()) == 0:
        rec.update(outcome='void', king=None)
        lines.append('\n**流局**：撤回未通过，且没有步骤提议得票。本轮不执行任何步骤，狼王与候选集不变。')
    else:
        best = max(tally.values())
        tied = [pid for pid in tally if tally[pid] == best]
        how = '得票最高'
        if len(tied) > 1:
            if s['king'] in tied:
                king, how = s['king'], '同票，上轮狼王优先'
            else:
                mc = max(cross[t] for t in tied)
                t2 = [t for t in tied if cross[t] == mc]
                if len(t2) == 1:
                    king, how = t2[0], '同票，跨家票多者优先'
                else:
                    seed = int(n) * 100 + s['round']
                    king, how = random.Random(seed).choice(sorted(t2)), f'同票且跨家票相同，抽签（种子 {seed}）'
        else:
            king = tied[0]
        spec = steps[king]['spec']
        k = rd['k']
        nd = f"S{len(s['stack'])}_R{s['round']}"
        out = P('runs', f'实验{n}', 'img', nd)
        ex = node('step', cur_dir(s), out, json.dumps(spec, ensure_ascii=False))
        if 'error' in ex:
            raise SystemExit('执行失败：' + ex['error'])
        s['stack'].append({'dir': nd, 'step': {'k': k, 'op': spec['op'], 'p': ex['p'], 'method': spec['method'], 'round': s['round'], 'king': king}})
        changed = s['king'] is not None and s['king'] != king
        s['king'] = king
        nc = steps[king]['next_cand']
        if nc:
            s['cand'] = nc
        rec.update(outcome='step', king=king, how=how, winner_spec=spec, exec=ex, king_changed=changed, new_cand=s['cand'])
        rc = '；'.join(f"{x}: {v['recheck_diff_pixels']} 像素不同（MAE {v['recheck_mae']}），反解改动了 {v['changed_vs_input']} 像素" for x, v in ex['images'].items())
        lines.append(f"\n**狼王：{king}**（{how}{'，换王' if changed else ''}）。执行 f{k} = `{spec['op']}` 参数 `{json.dumps(ex['p'], ensure_ascii=False)}`，执行方式 `{json.dumps(spec['method'], ensure_ascii=False)}`，算子在该参数下为 {ex['kind']}。")
        lines.append(f"\n复核 f{k}(反解结果) 与反解前图：{rc}。")
        lines.append(f"\n下一轮推荐候选算子集（狼王指定，非限制）：{', '.join(s['cand']) if s['cand'] else '（狼王未指定，沿用：无）'}。中间图：`runs/实验{n}/img/{nd}/`。")
    s['rounds'].append(rec)
    if len(s['stack']) - 1 == STEPS:
        s['done'] = True
        pipe = [{'op': e['step']['op'], 'p': e['step']['p']} for e in reversed(s['stack'][1:])]
        fw = node('forward', cur_dir(s), P('runs', f'实验{n}', 'img', 'S0'), json.dumps(pipe))
        s['final'] = {'pipeline': pipe, 'forward_check': fw}
        res = '；'.join(f"{x}: {v['diff_pixels']} 像素不同" for x, v in fw['images'].items())
        lines.append(f"\n## 实验{n} 结束\n\n得到的正向管线 f1→f4：`{json.dumps(pipe, ensure_ascii=False)}`。从反解出的“原图”正向重跑，与给定图比对：{res}。{'逐像素一致。' if fw['exact'] else ''}注意：四步都用精确逆时，正向重跑必然一致，因此最终判据是把复原图与真原图比对（`wolf.py truth`）。")
    else:
        s['round'] += 1
        s['phase'] = '提议'
    s.pop('cur', None)
    save(s)
    board(s, '\n'.join(lines))
    print('\n'.join(lines))


def truth(n, a, b, c):
    import numpy as np
    from PIL import Image
    s = load(n)
    d = cur_dir(s)
    L = [f"### [{now()}] Claude：实验{n} 复原图与真原图比对（反解栈深度 {len(s['stack']) - 1}）", '', '| 图 | 不同像素数 | MAE | 相关系数 |', '|---|---|---|---|']
    for x, src in zip('ABC', (a, b, c)):
        t = np.array(Image.open(src).convert('L'), dtype=float); r = np.array(Image.open(os.path.join(d, x + '.png')), dtype=float)
        L.append(f'| {x} | {int((t != r).sum())} | {np.abs(t - r).mean():.2f} | {np.corrcoef(t.ravel(), r.ravel())[0, 1]:.4f} |')
    s['truth'] = L[4:]
    save(s)
    board(s, '\n'.join(L))
    print('\n'.join(L))


# ---------------------------------------------------------------- status / stats
def status(n):
    s = load(n)
    rd = s.get('cur', {})
    print(json.dumps({'round': s['round'], 'phase': s['phase'], 'k': k_now(s), 'done': s['done'], 'king': s['king'], 'cand': s['cand'],
                      'retractions': s['retractions'], 'stack': [e['step'] for e in s['stack'][1:]], 'in': rd.get('in', {})}, ensure_ascii=False, indent=1))


def stats():
    rows = ['| 实验 | 轮数 | 每轮狼王 | 换王次数 | 撤回次数 | 狼王家族分布 | 跨家票占比 | 状态 |', '|---|---|---|---|---|---|---|---|']
    for d in sorted(os.listdir(P('runs'))):
        s = json.load(open(P('runs', d, 'state.json'), encoding='utf-8'))
        kings = [r['king'] or '撤回' for r in s['rounds']]
        ch = sum(1 for r in s['rounds'] if r.get('king_changed'))
        fam = {}
        for r in s['rounds']:
            if r.get('king'):
                fam[r['king'].split('-')[0]] = fam.get(r['king'].split('-')[0], 0) + 1
        tv = sum(sum(r['tally'].values()) for r in s['rounds']); cv = sum(sum(r['cross'].values()) for r in s['rounds'])
        rows.append(f"| {d} | {len(s['rounds'])} | {' → '.join(kings) or '—'} | {ch} | {s['retractions']} | {fam or '—'} | {f'{cv / tv:.0%}' if tv else '—'} | {'结束' if s['done'] else '进行中'} |")
    print('\n'.join(rows))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    c, *a = sys.argv[1:]
    {'init': init, 'outbox': outbox, 'ingest': ingest, 'close': close, 'status': status, 'stats': stats, 'truth': truth}[c](*a)
