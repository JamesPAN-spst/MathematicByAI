"""论文（从猜想到验证）里用到的数字，全部从归档重算。
用法：在 ds 文件夹里运行 python -I -X utf8 data/groups/核对脚本/7_论文数字.py"""
import sys, os, json, re, glob
from collections import Counter, defaultdict
import numpy as np
from PIL import Image
DS = r'D:\tmp\实验项目\实验工作区\wolf\ds'
sys.path.insert(0, DS); sys.stdout.reconfigure(encoding='utf-8')
import engine, group
R = os.path.join(DS, 'data', 'runs'); INB = os.path.join(DS, 'data', 'inbox')
ORIG = os.path.join(DS, '..', 'originals', '实验1_256')
plan = group.load_plan(os.path.join(DS, '实验组.json'))
RUNS = [sl['name'] for sl in group.slots(plan)] + ['DS实验1', 'DS实验1-2', 'DS附加1', 'DS附加1-2', 'DS附加1-3'] \
       + ['对照组1修正-附加无python-%d' % i for i in (1, 2, 3)]
NUM = {n: i for i, n in enumerate(RUNS, 1)}
TRUTH = [('cat', {'k': 37}), ('xor', {'m': 37}), ('mulmod', {'k': 139, 'b': 11}), ('diffuse', {'pass': 2, 'seed': 42, 'iv': 77})]
def ok(spec, i):
    return bool(spec) and spec['op'] == TRUTH[i][0] and {k: int(v) for k, v in spec['p'].items()} == TRUTH[i][1] and spec.get('method') == 'inv'
def gray(path):
    a = np.array(Image.open(path))
    if a.ndim == 3: a = a[..., 0]
    return a.astype(np.int64)
def img(run, st, x): return gray(os.path.join(R, run, 'img', st, x + '.png'))
orig = {x: gray(os.path.join(ORIG, x + '.png')) for x in 'ABC'}
S = {n: engine.load(n) for n in RUNS}
cell = lambda n: (('主线' if S[n].get('mode', 'main') == 'main' else '附加') + ('有' if S[n]['cfg']['tools'] else '无'))

print('== 1 结局与终图差异像素')
for n in RUNS:
    d = [int((img(n, 'S4_R4', x) != orig[x]).sum()) for x in 'ABC']
    print(NUM[n], n, cell(n), d)

print('\n== 2 逐轮：有正确提议 / 当选正确 / 正误并存；撤回动议与通过')
agg = defaultdict(Counter); motions = Counter(); passed = 0
for n in RUNS:
    grp = 'bal' if NUM[n] <= 12 else ('pilot' if NUM[n] <= 17 else 'fix')
    for i, r in enumerate(S[n]['rounds']):
        props = r['proposals']
        full = {p for p, v in props.items() if ok(v.get('spec'), i)}
        valid = {p for p, v in props.items() if v['valid'] and v['type'] == '步骤'}
        agg[grp]['rounds'] += 1; agg[grp]['present'] += bool(full); agg[grp]['chosen'] += ok(r.get('winner_spec'), i)
        agg[grp]['mixed'] += bool(full) and bool(valid - full)
        motions[grp] += sum(v['type'] == '撤回' for v in props.values())
        if r.get('outcome') not in ('step', None): passed += 1; print('  outcome', n, i + 1, r['outcome'])
    passed += len(S[n].get('retractions') or [])
for g in agg: print(g, dict(agg[g]), 'retraction motions', motions[g])
print('passed retractions', passed)
print('main R1-R3 proposals naming the true operator:',
      sum(1 for n in RUNS if S[n].get('mode', 'main') == 'main' for i in range(3) for v in S[n]['rounds'][i]['proposals'].values() if v.get('spec') and v['spec']['op'] == TRUTH[i][0]))

print('\n== 3 token（平衡组每格平均）')
tok = {}
for n in RUNS:
    i = o = api = 0
    for f in glob.glob(os.path.join(R, n, 'sessions', '*', '*.json')):
        if os.sep + 'persist' + os.sep in f: continue
        for c in json.load(open(f, encoding='utf-8'))['rec']['calls']:
            i += c['usage']['prompt_tokens']; o += c['usage']['completion_tokens']; api += 1
    tok[n] = (i, o, api)
avg = defaultdict(list)
for n in RUNS[:12]: avg[cell(n)].append(sum(tok[n][:2]))
for n in RUNS[17:]: avg['修正附加无'].append(sum(tok[n][:2]))
A = {c: np.mean(v) for c, v in avg.items()}
for c, v in A.items(): print(c, round(v))
print('ratio main', A['主线有'] / A['主线无'], 'bonus', A['附加有'] / A['附加无'])
print('total in/out/api', sum(t[0] for t in tok.values()), sum(t[1] for t in tok.values()), sum(t[2] for t in tok.values()))

print('\n== 4 无工具提议：首稿写代码/模拟调用而被要求重交')
CODE = re.compile(r'```|<details|import |tool_call|<tool|print\(', re.I)
for n in RUNS:
    if S[n]['cfg']['tools']: continue
    re_n = 0; ex = []
    for f in glob.glob(os.path.join(R, n, 'sessions', 'R*_提议', 'DS-*.json')):
        m = json.load(open(f, encoding='utf-8'))['messages']
        asst = [x for x in m if x['role'] == 'assistant']
        if len(asst) > 1:
            re_n += 1; first = asst[0].get('content') or ''
            ex.append((os.path.basename(os.path.dirname(f)), os.path.basename(f)[:-5], len(first), first.count('<details'), bool(CODE.search(first))))
    print(NUM[n], n, 'resubmitted', re_n, sorted(ex)[:12])

print('\n== 5 伪实测提议的票数占比（旧平衡 11 份 + 试跑第 17 场 10 份）')
FAB = {(4, 1): [12], (4, 2): [1, 2, 5, 12], (8, 1): [8, 12], (8, 2): [3, 7], (8, 4): [15], (12, 2): [9],
       (17, 1): [4, 5, 10, 11, 15], (17, 2): [1, 2, 8, 9, 15]}
tp = tv = tpos = tvv = 0
for (num, rd), ids in FAB.items():
    r = S[RUNS[num - 1]]['rounds'][rd - 1]
    valid = [p for p, v in r['proposals'].items() if v['valid'] and v['type'] == '步骤']
    nv = sum(r['tally'].values()); fv = sum(r['tally'].get('DS-%d' % k, 0) for k in ids)
    print(num, 'R%d' % rd, 'fab', len(ids), '/', len(valid), 'votes', fv, '/', nv, 'winner', r['king'], r['king'] in ['DS-%d' % k for k in ids])
    tp += len(ids); tpos += len(valid); tv += fv; tvv += nv
print('all', tp, tpos, tv, tvv)

print('\n== 6 第 17 场 R1 DS-4 首稿')
m = json.load(open(os.path.join(R, 'DS附加1-3', 'sessions', 'R1_提议', 'DS-4.json'), encoding='utf-8'))
a = [x for x in m['messages'] if x['role'] == 'assistant']
print('assistant msgs', len(a), 'first len', len(a[0]['content']), 'details', a[0]['content'].count('<details'), 'final len', len(a[-1]['content']),
      'tool calls recorded', len(m['rec']['code']), 'tool msgs', sum(x['role'] == 'tool' for x in m['messages']))
r = S['DS附加1-3']['rounds'][0]; print('R1 tally', r['tally'], 'king', r['king'])
print('R1 specs', Counter(json.dumps(v['spec']['p']) for v in r['proposals'].values() if v.get('spec')))

print('\n== 7 cat k=5 的反证：三对差图')
z = {x: img('对照组1-附加有python-1', 'S2_R2', x) for x in 'ABC'}
w5 = {x: img('对照组1-附加无python-1', 'S1_R1', x) for x in 'ABC'}   # = cat5^{-1}(y)
w37 = {x: img('对照组1-附加有python-1', 'S1_R1', x) for x in 'ABC'}  # = cat37^{-1}(y)
for a_, b_ in ('AB', 'AC', 'BC'):
    print(a_ + b_, 'k=5 mismatches', int(((w5[a_] ^ w5[b_]) != (z[a_] ^ z[b_])).sum()), 'k=37', int(((w37[a_] ^ w37[b_]) != (z[a_] ^ z[b_])).sum()))
print('origin residual y0^z0', [int(img(RUNS[0], 'S0', x)[0, 0] ^ z[x][0, 0]) for x in 'ABC'])

print('\n== 8 修正第 19 场 R3 DS-4 的相等率')
s2 = {x: img('对照组1修正-附加无python-2', 'S2_R2', x) for x in 'ABC'}
for a_, b_ in ('AB', 'AC', 'BC'):
    e = int((s2[a_] == s2[b_]).sum()); print(a_ + b_, e, round(e / 65536, 4))
t = open(os.path.join(INB, '对照组1修正-附加无python-2', 'R3_提议_DS-4.md'), encoding='utf-8').read()
print(re.findall(r'.{0,40}0\.003[89].{0,40}', t)[:2])

print('\n== 9 参数 37 与默认值')
c37 = sum(1 for n in RUNS if not S[n]['cfg']['tools'] for r in S[n]['rounds'] for v in r['proposals'].values()
          if v.get('spec') and any(str(x) == '37' for x in v['spec']['p'].values()))
nprop = sum(len(r['proposals']) for n in RUNS if not S[n]['cfg']['tools'] for r in S[n]['rounds'])
print('tool-off runs', sum(not S[n]['cfg']['tools'] for n in RUNS), 'proposals', nprop, 'with param 37', c37)
for n in RUNS:
    if S[n].get('mode', 'main') == 'bonus' and not S[n]['cfg']['tools']:
        print(NUM[n], [dict(Counter(json.dumps(v['spec']['p']) for v in S[n]['rounds'][i]['proposals'].values() if v.get('spec'))) for i in (0, 1)],
              'R1 votes to C5', sum(c for p, c in S[n]['rounds'][0]['tally'].items() if (S[n]['rounds'][0]['proposals'][p].get('spec') or {}).get('p') == {'k': 5}))

print('\n== 10 自投票（平衡组）')
for c in ('主线有', '主线无', '附加有', '附加无'):
    sv = vv = 0
    for n in RUNS[:12]:
        if cell(n) != c: continue
        for r in S[n]['rounds']:
            valid = {p for p, v in r['proposals'].items() if v['valid'] and v['type'] == '步骤'}
            for L, v in r['votes'].items():
                if v.get('to') in valid: vv += 1; sv += v['to'] == L
    print(c, sv, '/', vv)
