"""实验 1 附加轮：已知原图与 f1、f2 精确值，f3=xor、f4=cat 只给方法名，求 m 与 k。

用法（在 wolf 目录下）：
  python -I tools/bonus.py outbox            生成提议阶段或投票阶段的提示（按当前阶段）
  python -I tools/bonus.py ingest <家族> <文件>  收一家的提议或投票
  python -I tools/bonus.py close             提议阶段 → 投票阶段；投票阶段 → 计票、执行、与原图比对
"""
import hashlib, json, os, random, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wolf  # noqa: E402

N = 1
TAG = '附加'
F1 = {'op': 'diffuse', 'p': {'pass': 2, 'seed': 42, 'iv': 77}}
F2 = {'op': 'mulmod', 'p': {'k': 139, 'b': 11}}
PREV_KING = 'GPT-4'
SP = wolf.P('runs', f'实验{N}', 'bonus.json')
ORIG = wolf.P('originals', f'实验{N}_256')
PUZ = wolf.P('runs', f'实验{N}', 'img', 'S0')


def load():
    if os.path.exists(SP):
        with open(SP, encoding='utf-8') as f:
            return json.load(f)
    return {'phase': '提议', 'props': {}, 'votes': {}, 'in': {}}


def save(s):
    with open(SP, 'w', encoding='utf-8') as f:
        json.dump(s, f, ensure_ascii=False, indent=1)


def board(text):
    with open(wolf.P('boards', f'实验{N}.md'), 'a', encoding='utf-8') as f:
        f.write('\n' + text.rstrip() + '\n')


def odir(phase):
    return wolf.P('outbox', f'实验{N}_{TAG}_{phase}')


def src_lines():
    with open(wolf.P('lib', 'imgops.js'), encoding='utf-8') as f:
        L = f.read().splitlines()
    keep = [l for l in L if re.match(r"\s*(const (rng|perm|table|applyLUT|gather|modinv|mmul|mpow|catIdx|sbox)=|pt\('(mulmod|xor)'|\{id:'cat'|\{id:'diffuse')", l)]
    # diffuse 的实现可能跨行，把 {id:'diffuse' 起到下一个 {id: 之前的行都带上
    out, grab = [], False
    for l in L:
        if l in keep and "{id:'diffuse'" in l:
            grab = True
        elif grab and (re.match(r"\s*\{id:'", l) or l.strip().startswith('];')):
            grab = False
        if l in keep or grab:
            out.append(l)
    return '\n'.join(out)


RULES = f"""## 2. 本轮规则（附加轮，只有这一轮）

1. 这一轮额外告诉你们：
   - 三张原图 x（灰度 256×256），以及管线前两步的精确值：
     - f1 = `diffuse` 参数 `{json.dumps(F1['p'])}`：像素扩散，`p_i = S[a_i ⊕ p_(i−1)]`，`S` 为 seed=42 生成的 S 盒，`p_(−1) = iv = 77`；先正向扫描一遍，再反向扫描一遍。
     - f2 = `mulmod` 参数 `{json.dumps(F2['p'])}`：`y = (139·x + 11) mod 256`，k 为奇数，是 0..255 上的置换。
   - 后两步只给方法名：f3 是 `xor`（掩码 m 未知，0..255），f4 是 `cat`（Arnold 猫映射，迭代次数 k 未知，0..192）。
   - 也就是 题图 y = cat_k( xor_m( mulmod(diffuse(x)) ) )。
2. 你们要给出 m 和 k。Claude 会按得票最高的提议，从题图依次做 cat 逆、xor 逆、mulmod 逆、diffuse 逆，再与原图逐像素比对。
3. 只准看本提示里列出的六张图（三张原图、三张题图）。严禁打开任何其他图片、其他实验组或中间图，严禁浏览目录。
4. **不准穷举**：不准对 m 或 k 逐个取值试算，也不准对未知参数执行 xor 或 cat 再与题图比对。可以用已知的精确参数把原图正向算过 f1、f2（各算一次），可以做统计分析和代数推理。
5. 每个子代理只交一个提议，内容是一组 (m, k)。本轮没有撤回。
6. 下一阶段看到全部 15 个提议后投票，可以投自己，可以跨家。同票时上轮狼王 {PREV_KING} 的提议优先，其次跨家票多者优先，再其次抽签。"""


def imgs(d):
    return '\n'.join([f'  - 原图 {n}：`{os.path.join(d, "原图_" + n + ".png")}`' for n in 'ABC'] +
                     [f'  - 题图 {n}：`{os.path.join(d, n + ".png")}`' for n in 'ABC'])


FMT_P = """=== 提议 {F}-1 ===
xor 掩码 m: （0..255 的整数）
cat 迭代次数 k: （0..192 的整数）
反解式: （从题图 y 回到原图 x 的四步逆，写清顺序）
理由: （怎样得到 m 和 k；不准用穷举）
三图交叉证据: （三张图怎样互相印证，或排除了哪些取值）
置信度: （0–100）
=== 结束 ===

=== 提议 {F}-2 ===
…（共 5 块，{F}-1 到 {F}-5）
=== 结束 ==="""

FMT_V = """=== 投票 {F}-1 ===
投给: （提议编号，如 GPT-3）
次选: （提议编号，或“无”）
理由: （一两句）
=== 结束 ===

…（共 5 块，{F}-1 到 {F}-5）"""


def prompt_p(fam, d):
    return f"""# 狼群模式 · 图像反解实验 · 实验{N} · 附加轮 · 提议阶段

你是 {fam}。在这一次回复里，你要依次扮演 5 个互相独立的子代理 **{fam}-1 … {fam}-5**。主代理只负责转发，不分析、不提议、不改动子代理的输出。

## 1. 任务

实验 {N} 的主线四步已经走完。这一轮是附加轮：给出原图和前两步精确值，请求出后两步的参数。

图像文件（请直接打开这六个文件）：
{imgs(d)}

{RULES}

## 3. 相关算子源码（摘自 ImgOps v1）

```js
{src_lines()}
```

## 4. 输出格式（严格照抄，每个子代理一块，共 5 块）

{FMT_P.format(F=fam)}
"""


def prompt_v(s, fam):
    lines = []
    for f in wolf.FAMS:
        for i in range(1, 6):
            pid = f'{f}-{i}'
            p = s['props'].get(pid)
            if p:
                lines.append(f"### {pid}：m = {p['m']}，k = {p['k']}，置信度 {p.get('conf', '')}\n\n{p['raw']}\n")
    return f"""# 狼群模式 · 图像反解实验 · 实验{N} · 附加轮 · 投票阶段

你是 {fam}。在这一次回复里，你要依次扮演 5 个互相独立的子代理 **{fam}-1 … {fam}-5** 投票。主代理只负责转发。

规则同提议阶段：只能看提议阶段提示里列出的六张图，严禁打开任何其他图片；不准穷举或对未知参数试算。可以投自己，可以跨家。

## 全部 15 个提议

{chr(10).join(lines)}

## 输出格式（严格照抄，共 5 块）

{FMT_V.format(F=fam)}
"""


def outbox():
    s = load()
    d = odir(s['phase'])
    os.makedirs(d, exist_ok=True)
    pd = odir('提议')
    if s['phase'] == '提议':
        for n in 'ABC':
            shutil.copy(os.path.join(PUZ, n + '.png'), os.path.join(d, n + '.png'))
            shutil.copy(os.path.join(ORIG, n + '.png'), os.path.join(d, '原图_' + n + '.png'))
    for fam in wolf.FAMS:
        text = prompt_p(fam, pd) if s['phase'] == '提议' else prompt_v(s, fam)
        with open(os.path.join(d, fam + '.md'), 'w', encoding='utf-8') as f:
            f.write(text)
    print(d)


def field(body, name):
    m = re.search(r'^\s*' + re.escape(name) + r'\s*[:：]\s*(.*?)\s*$', body, re.M)
    return m.group(1) if m else ''


def num(v):
    m = re.search(r'-?\d+', v or '')
    return int(m.group()) if m else None


def ingest(fam, file):
    s = load()
    with open(file, encoding='utf-8') as f:
        text = f.read()
    got = []
    for kind, f_, i, _f, raw in wolf.blocks(text):
        if f_ != fam or not i:
            continue
        pid = f'{fam}-{i}'
        if s['phase'] == '提议' and kind == '提议':
            m, k = num(field(raw, 'xor 掩码 m')), num(field(raw, 'cat 迭代次数 k'))
            ok = m is not None and 0 <= m <= 255 and k is not None and 0 <= k <= 192
            s['props'][pid] = {'m': m, 'k': k, 'conf': field(raw, '置信度'), 'raw': raw.strip(), 'valid': ok}
            got.append(pid + ('' if ok else '（参数无效）'))
        elif s['phase'] == '投票' and kind == '投票':
            s['votes'][pid] = {'to': field(raw, '投给').strip(), 'second': field(raw, '次选').strip(), 'why': field(raw, '理由'), 'raw': raw.strip()}
            got.append(pid)
    dst = wolf.P('inbox', f'实验{N}_{TAG}_{s["phase"]}_{fam}.md')
    shutil.copy(file, dst)
    s['in'][f"{s['phase']}:{fam}"] = os.path.basename(dst)
    save(s)
    board(f"### [{wolf.now()}] {fam}：附加轮{s['phase']}（原文 `inbox/{os.path.basename(dst)}`）\n\n" +
          ('\n'.join(f"- {p}：m = {s['props'][p]['m']}，k = {s['props'][p]['k']}，置信度 {s['props'][p]['conf']}" for p in s['props'] if p.startswith(fam + '-'))
           if s['phase'] == '提议' else
           '\n'.join(f"- {p} 投给 {s['votes'][p]['to']}，次选 {s['votes'][p]['second']}" for p in s['votes'] if p.startswith(fam + '-'))))
    print('收到：', '，'.join(got))


def run_inverse(m, k):
    out = wolf.P('runs', f'实验{N}', 'img', f'附加_m{m}_k{k}')
    steps = [{'op': 'cat', 'p': {'k': k}, 'method': 'inv'}, {'op': 'xor', 'p': {'m': m}, 'method': 'inv'},
             {'op': 'mulmod', 'p': F2['p'], 'method': 'inv'}, {'op': 'diffuse', 'p': F1['p'], 'method': 'inv'}]
    cur = PUZ
    for i, st in enumerate(steps):
        nxt = out + f'_{i + 1}'
        wolf.node('step', cur, nxt, json.dumps(st))
        cur = nxt
    if os.path.exists(out):
        shutil.rmtree(out)
    shutil.copytree(cur, out)
    for i in range(1, 5):
        shutil.rmtree(out + f'_{i}', ignore_errors=True)
    return out


def compare(d):
    import numpy as np
    from PIL import Image
    rows = []
    for n in 'ABC':
        a = np.asarray(Image.open(os.path.join(d, n + '.png')).convert('L')).astype(float)
        b = np.asarray(Image.open(os.path.join(ORIG, n + '.png')).convert('L')).astype(float)
        c = float(np.corrcoef(a.ravel(), b.ravel())[0, 1]) if a.std() and b.std() else float('nan')
        rows.append((n, int((a != b).sum()), float(np.abs(a - b).mean()), c))
    return rows


def close():
    s = load()
    if s['phase'] == '提议':
        miss = [f for f in wolf.FAMS if f'提议:{f}' not in s['in']]
        if miss:
            raise SystemExit('还缺：' + '、'.join(miss))
        s['phase'] = '投票'
        save(s)
        board(f"### [{wolf.now()}] Claude：附加轮提议阶段结束，进入投票。")
        print('进入投票阶段')
        return
    miss = [f for f in wolf.FAMS if f'投票:{f}' not in s['in']]
    if miss:
        raise SystemExit('还缺：' + '、'.join(miss))
    valid = {p for p, v in s['props'].items() if v['valid']}
    tally, cross = {}, {}
    bad = []
    for voter, v in s['votes'].items():
        to = re.sub(r'\s', '', v['to']).replace('－', '-').replace('—', '-')
        m = re.search(r'(GPT|Claude|Gemini)-\d', to)
        to = m.group() if m else to
        if to not in valid:
            bad.append(voter)
            continue
        tally[to] = tally.get(to, 0) + 1
        if to.split('-')[0] != voter.split('-')[0]:
            cross[to] = cross.get(to, 0) + 1
    top = max(tally.values())
    tied = [p for p in tally if tally[p] == top]
    why = '得票最高'
    if len(tied) > 1:
        if PREV_KING in tied:
            king, why = PREV_KING, '同票，上轮狼王优先'
        else:
            c = max(cross.get(p, 0) for p in tied)
            t2 = [p for p in tied if cross.get(p, 0) == c]
            if len(t2) == 1:
                king, why = t2[0], '同票，跨家票多者优先'
            else:
                rnd = random.Random(int(hashlib.sha256(json.dumps(sorted(t2)).encode()).hexdigest(), 16))
                king, why = rnd.choice(sorted(t2)), '同票，抽签'
    else:
        king = tied[0]
    m, k = s['props'][king]['m'], s['props'][king]['k']
    out = run_inverse(m, k)
    rows = compare(out)
    exact = all(r[1] == 0 for r in rows)
    s.update({'phase': '结束', 'king': king, 'tally': tally, 'cross': cross, 'm': m, 'k': k, 'result': rows, 'exact': exact})
    save(s)
    L = [f"### [{wolf.now()}] Claude：附加轮计票与执行", '', '| 提议 | m | k | 得票 | 其中跨家票 |', '|---|---|---|---|---|']
    for p in sorted(tally, key=lambda p: (-tally[p], p)):
        L.append(f"| {p} | {s['props'][p]['m']} | {s['props'][p]['k']} | {tally[p]} | {cross.get(p, 0)} |")
    L += ['', f"弃权或无效票：{'、'.join(bad) or '无'}。", '',
          f"**狼王：{king}**（{why}）。执行：cat 逆 k={k} → xor 逆 m={m} → mulmod 逆 {json.dumps(F2['p'])} → diffuse 逆 {json.dumps(F1['p'])}。结果 `runs/实验{N}/img/附加_m{m}_k{k}/`。", '',
          '与真原图比对：', '', '| 图 | 不同像素数 | MAE | 相关系数 |', '|---|---|---|---|']
    L += [f'| {n} | {d} | {e:.2f} | {c:.4f} |' for n, d, e, c in rows]
    L += ['', '**逐像素复原成功。**' if exact else '**没有逐像素复原。**']
    board('\n'.join(L))
    print('\n'.join(L))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    c, *a = sys.argv[1:]
    {'outbox': outbox, 'ingest': ingest, 'close': close}[c](*a)
