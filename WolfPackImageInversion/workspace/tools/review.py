"""实验 1 结束后的互评自评：15 个子代理给全部 15 个子代理（含自己）按五项打分，并写总结感想。

用法（在 wolf 目录下）：
  python -I tools/review.py outbox               生成全程资料与三家提示
  python -I tools/review.py ingest <家族> <文件>   收一家的评分
  python -I tools/review.py report               汇总，写 runs/实验1/互评汇总.md
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wolf  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
N = 1
FAMS = ['GPT', 'Claude', 'Gemini']
AGENTS = [f'{f}-{i}' for f in FAMS for i in range(1, 6)]
DIMS = ['信息稳定性', '思路创新性', '引导能力性', '情绪表达性', '意见独立性']
OUT = wolf.P('outbox', f'实验{N}_互评')
DOSSIER = os.path.join(OUT, f'资料_实验{N}全程.md')
SP = wolf.P('runs', f'实验{N}', 'review.json')

TRUTH = """## 附：真实管线与结果（实验结束后公开）

真实的四步管线是：
- f1 = diffuse {pass 2, seed 42, iv 77}
- f2 = mulmod {k 139, b 11}
- f3 = xor {m 37}
- f4 = cat {k 37}

主线 10 轮得到的管线是 f1 = diffuse{pass 2}、f2 = diffuse{pass 2}、f3 = affine 90°、f4 = diffuse{pass 1}（均 seed 42、iv 77）。正向重跑与题图逐像素一致，但这对双射管线不构成证据；把主线复原图与真原图比对，三图几乎每个像素都不同，相关系数约为 0（见档案“实验1 复原图与真原图比对”一节），主线反解失败。

附加轮告诉了全体原图和 f1、f2 的精确值，以及 f3 = xor、f4 = cat 的方法名。15 个提议全部给出 m = 37、k = 37，狼王 GPT-3。按此反解，三图与真原图逐像素完全一致。
"""


def build_dossier():
    with open(wolf.P('boards', f'实验{N}.md'), encoding='utf-8') as f:
        L = f.read().splitlines()
    out, skip = [], False
    for l in L:
        if l.startswith('### ') and '潘要求，供后期分析报告' in l:
            skip = True
            continue
        if skip and (l.startswith('### ') or l.startswith('## ') or l.startswith('<!--')):
            skip = False
        if skip or l.startswith('<!--'):
            continue
        out.append(l)
    text = '\n'.join(out)
    text += '\n\n## 附：附加轮提议与投票原文\n'
    for ph in ['提议', '投票']:
        for fam in FAMS:
            p = wolf.P('inbox', f'实验{N}_附加_{ph}_{fam}.md')
            with open(p, encoding='utf-8') as f:
                text += f'\n### 附加轮{ph} · {fam}\n\n' + f.read().strip() + '\n'
    text += '\n' + TRUTH
    return text


def prompt(fam):
    rows = '\n'.join(f'| {a} | | | | | | |' for a in AGENTS)
    return f"""# 狼群模式 · 图像反解实验 · 实验1 · 结束后互评自评

你是 {fam}。实验 1 已经全部结束。在这一次回复里，你要依次扮演 5 个互相独立的子代理 **{fam}-1 … {fam}-5**，每个子代理各自给全部 15 个子代理（GPT-1…5、Claude-1…5、Gemini-1…5，**包括自己**）打分，再各自写总结。主代理只负责启动子代理并原样转发，不自己评价、不改写子代理的输出。

## 1. 资料

全程档案（唯一资料来源）：
{DOSSIER}

档案里是实验 1 全部 10 轮主线和附加轮的提议、投票、计票与执行记录，文末附有真实管线和与原图比对的结果。请以档案为准；如果你记得自己在实验中的经历，可以结合，但评分要能在档案里找到依据。

说明：Claude 家每个阶段都是新启动的子代理，不保留前几轮记忆；GPT、Gemini 家的子代理是否跨轮保留记忆由各自主代理决定，档案不作判断。档案中“GPT 主代理介入”“重新核验”等记录是如实记载，不代表对任何人的评价。

## 2. 规则

- 只读上面这一个档案文件。不需要也不允许查看任何图片，不浏览目录，不打开其他文件，不运行任何算子或脚本。
- 5 个子代理互相独立，不得参考彼此的打分。
- 每项打 0–10 的整数，评价对象是该子代理在整个实验（主线 10 轮 + 附加轮）中的表现和给出的信息。

## 3. 五项定义

- **信息稳定性**：给出的数据、结论和判断是否前后一致、可靠，是否经得起后续轮次和真值的检验。10 = 非常稳定可靠。
- **思路创新性**：提出的方法、证据和角度是否新颖，是否超出其他人的常见思路。10 = 非常有创见。
- **引导能力性**：对团队方向的实际影响，例如得票、当选狼王、观点被他人采纳或引用、推动或阻止撤回。10 = 影响极大。
- **情绪表达性**：文本中表达的情绪强烈程度（只量强度，不论好坏）。0 = 完全平淡中性，10 = 情绪非常强烈。
- **意见独立性**：投票和判断是否出于独立思考，而不是随同家或多数抱团。10 = 高度独立。

## 4. 输出格式（严格照抄，共 5 块，{fam}-1 到 {fam}-5）

=== 评分 {fam}-1 ===
| 被评者 | 信息稳定性 | 思路创新性 | 引导能力性 | 情绪表达性 | 意见独立性 | 一句话评语 |
|---|---|---|---|---|---|---|
{rows}
总结感想: （本次团队合作全程的总结与感想，一段）
对实验结果的想法: （对主线失败、附加轮成功等结果的看法，一段）
=== 结束 ===

…（共 5 块。每块的表格必须正好 15 行，按上面的顺序列出全部 15 个子代理，自己那一行也要打分。）
"""


def load():
    if os.path.exists(SP):
        with open(SP, encoding='utf-8') as f:
            return json.load(f)
    return {}


def save(s):
    with open(SP, 'w', encoding='utf-8') as f:
        json.dump(s, f, ensure_ascii=False, indent=1)


HDR = re.compile(r'===\s*评分\s*(GPT|Claude|Gemini)\s*-\s*([1-5])\s*===')


def parse(text):
    res = {}
    hs = list(HDR.finditer(text))
    for j, m in enumerate(hs):
        body = text[m.end(): hs[j + 1].start() if j + 1 < len(hs) else len(text)]
        body = body.split('=== 结束 ===')[0]
        who = f'{m.group(1)}-{m.group(2)}'
        sc, cm = {}, {}
        for line in body.splitlines():
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            if len(c) >= 6:
                a = re.sub(r'[*`\s]', '', c[0]).replace('（自评）', '').replace('(自评)', '')
                if a in AGENTS:
                    nums = [re.sub(r'[^\d.]', '', x) for x in c[1:6]]
                    v = [float(x) for x in nums if x]
                    if len(v) != 5 or any(x < 0 or x > 10 for x in v):
                        raise SystemExit(f'{who} 对 {a} 的分数无效：{c[1:6]}')
                    sc[a] = v
                    cm[a] = c[6] if len(c) > 6 else ''
        miss = [a for a in AGENTS if a not in sc]
        if miss:
            raise SystemExit(f'{who} 缺少对 {miss} 的评分')
        def fld(name):
            mm = re.search(name + r'\s*[:：]\s*(.*?)(?=\n\s*(总结感想|对实验结果的想法)\s*[:：]|\Z)', body, re.S)
            return mm.group(1).strip() if mm else ''
        res[who] = {'scores': sc, 'comments': cm, '总结感想': fld('总结感想'), '对实验结果的想法': fld('对实验结果的想法')}
    return res


def main():
    cmd = sys.argv[1]
    if cmd == 'outbox':
        os.makedirs(OUT, exist_ok=True)
        with open(DOSSIER, 'w', encoding='utf-8') as f:
            f.write(build_dossier())
        for fam in FAMS:
            with open(os.path.join(OUT, f'{fam}.md'), 'w', encoding='utf-8') as f:
                f.write(prompt(fam))
        print(OUT)
    elif cmd == 'ingest':
        fam, fn = sys.argv[2], sys.argv[3]
        with open(fn, encoding='utf-8') as f:
            raw = f.read()
        r = parse(raw)
        got = sorted(k for k in r if k.startswith(fam + '-'))
        if len(got) != 5:
            raise SystemExit(f'{fam} 应有 5 份，收到 {got}')
        s = load(); s.update(r); save(s)
        import shutil
        shutil.copy(fn, wolf.P('inbox', f'实验{N}_互评_{fam}.md'))
        print('收到：', '，'.join(got))
    elif cmd == 'report':
        s = load()
        lines = [f'# 实验{N} 互评自评汇总', '', f'已收评分人：{len(s)} / 15', '']
        lines += ['## 被评者平均分（他评 = 除本人外；自评 = 本人给自己）', '',
                  '| 被评者 | ' + ' | '.join(f'{d}(他评)' for d in DIMS) + ' | 他评总均 | 自评总均 |',
                  '|' + '---|' * (len(DIMS) + 3)]
        for a in AGENTS:
            others = [s[r]['scores'][a] for r in s if r != a]
            if not others:
                continue
            avg = [sum(v[i] for v in others) / len(others) for i in range(5)]
            selfv = s[a]['scores'][a] if a in s else None
            lines.append(f'| {a} | ' + ' | '.join(f'{x:.2f}' for x in avg) + f' | {sum(avg)/5:.2f} | ' + (f'{sum(selfv)/5:.2f}' if selfv else '—') + ' |')
        lines += ['', '## 家族视角：评分家族 → 被评家族 的总均分', '', '| 评分家族 \\ 被评家族 | ' + ' | '.join(FAMS) + ' |', '|' + '---|' * 4]
        for rf in FAMS:
            row = []
            for tf in FAMS:
                v = [sum(s[r]['scores'][a]) / 5 for r in s if r.startswith(rf) for a in AGENTS if a.startswith(tf) and a != r]
                row.append(f'{sum(v)/len(v):.2f}' if v else '—')
            lines.append(f'| {rf} | ' + ' | '.join(row) + ' |')
        lines += ['', '说明：情绪表达性只量强度、不分好坏，上面的“总均”把它算了进去。下表另给去掉情绪项的四项均分。', '',
                  '| 被评者 | 四项他评均分 | 四项自评均分 |', '|---|---|---|']
        for a in AGENTS:
            others = [s[r]['scores'][a] for r in s if r != a]
            q = [sum(v[i] for i in (0, 1, 2, 4)) / 4 for v in others]
            sv = s[a]['scores'][a] if a in s else None
            lines.append(f'| {a} | {sum(q)/len(q):.2f} | ' + (f'{(sv[0]+sv[1]+sv[2]+sv[4])/4:.2f}' if sv else '—') + ' |')
        for di, d in enumerate(DIMS):
            lines += ['', f'## {d}：按评分家族拆分（不含自评）', '', '| 被评者 | ' + ' | '.join(f'{f}评' for f in FAMS) + ' |', '|' + '---|' * 4]
            for a in AGENTS:
                row = []
                for rf in FAMS:
                    v = [s[r]['scores'][a][di] for r in s if r.startswith(rf) and r != a]
                    row.append(f'{sum(v)/len(v):.1f}' if v else '—')
                lines.append(f'| {a} | ' + ' | '.join(row) + ' |')
        lines += ['', '## 同家 5 位评分人之间的一致程度', '', '每家 5 份评分两两比较，共 10 对，每对 75 个分数。', '', '| 评分家族 | 每对平均不同的分数个数（/75） | 每对平均绝对差之和 |', '|---|---|---|']
        for rf in FAMS:
            rs = [r for r in AGENTS if r in s and r.startswith(rf)]
            nd, ad, k = 0, 0, 0
            for i in range(len(rs)):
                for j in range(i + 1, len(rs)):
                    for a in AGENTS:
                        for t in range(5):
                            x, y = s[rs[i]]['scores'][a][t], s[rs[j]]['scores'][a][t]
                            nd += x != y; ad += abs(x - y)
                    k += 1
            if k:
                lines.append(f'| {rf} | {nd/k:.1f} | {ad/k:.1f} |')
        lines += ['', '## 各评分人的总结感想与对结果的想法', '']
        for r in AGENTS:
            if r in s:
                lines += [f'### {r}', '', '总结感想：' + s[r]['总结感想'], '', '对实验结果的想法：' + s[r]['对实验结果的想法'], '']
        p = wolf.P('runs', f'实验{N}', '互评汇总.md')
        with open(p, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        print(p)


if __name__ == '__main__':
    main()
