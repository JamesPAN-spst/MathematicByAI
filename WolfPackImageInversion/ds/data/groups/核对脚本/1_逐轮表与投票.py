import sys, os, json, re, glob
from collections import Counter
DS = r'D:\tmp\实验项目\实验工作区\wolf\ds'
sys.path.insert(0, DS); sys.stdout.reconfigure(encoding='utf-8')
import engine, group
REP = sys.argv[1]
plan = group.load_plan(os.path.join(DS, '实验组.json'))
RUNS = [sl['name'] for sl in group.slots(plan)] + ['DS实验1', 'DS实验1-2', 'DS附加1', 'DS附加1-2', 'DS附加1-3']
TRUTH = [('cat', {'k': 37}), ('xor', {'m': 37}), ('mulmod', {'k': 139, 'b': 11}), ('diffuse', {'pass': 2, 'seed': 42, 'iv': 77})]
def lab(spec):
    if not spec: return '?'
    op, p = spec['op'], spec['p']
    return {'cat': 'C' + str(p.get('k')), 'xor': 'X' + str(p.get('m'))}.get(op) or ({'mulmod': 'M', 'diffuse': 'D'}[op] if (op, p) in TRUTH else op + json.dumps(p))
def ok(spec, i):
    return bool(spec) and spec['op'] == TRUTH[i][0] and {k: int(v) for k, v in spec['p'].items()} == TRUTH[i][1] and spec.get('method') == 'inv'
# 解析 GPT 附录甲
txt = open(REP, encoding='utf-8').read()
gpt = {}
for blk in re.split(r'\n(?=\d\d　)', txt.split('附录甲　逐轮')[1].split('附录乙　')[0])[1:]:
    num = int(blk[:2])
    rows = re.findall(r'^(R\d) \| (.*)$', blk, re.M)
    gpt[num] = [r[1].replace(' ', '') for r in rows]
mism = 0; vg = {'rounds': 0, 'correct_present': 0, 'chosen': 0, 'mixed': []}
selfv = Counter(); validv = Counter()
for n, name in enumerate(RUNS, 1):
    s = engine.load(name)
    for i, r in enumerate(s['rounds']):
        props = r['proposals']; votes = r['votes']
        same = sum(1 for p in props.values() if p.get('spec') and p['spec']['op'] == TRUTH[i][0])
        full = [pid for pid, p in props.items() if ok(p.get('spec'), i)]
        valid = [pid for pid, p in props.items() if p['valid'] and p['type'] == '步骤']
        nv = sum(r['tally'].values())
        cv = sum(v for pid, v in r['tally'].items() if pid in full)
        win = r['king']; wv = r['tally'].get(win)
        ex = lab(r.get('winner_spec')); j = '√' if ok(r.get('winner_spec'), i) else '×'
        mine = f"{same}/15|{len(full)}/15|{len(valid)}|{cv}/{nv}|{win}({wv})|{ex}|{j}"
        if gpt.get(n, [None]*4)[i] != mine:
            mism += 1; print('MISMATCH', n, name, 'R%d' % (i + 1), 'GPT', gpt.get(n, [None]*4)[i], 'MINE', mine)
        vg['rounds'] += 1
        if full: vg['correct_present'] += 1
        if j == '√': vg['chosen'] += 1
        vs = set(valid)
        if full and vs - set(full): vg['mixed'].append((n, i + 1, len(full), len(vs)))
        if n <= 12:
            cell = name.split('-')[1]
            for L, v in votes.items():
                if v.get('to') in vs or v.get('to') in props:
                    validv[cell] += 1
                    if v.get('to') == L: selfv[cell] += 1
print('appendix A mismatches:', mism)
print('vote:', vg)
print('self votes', {c: f'{selfv[c]}/{validv[c]}' for c in validv})
