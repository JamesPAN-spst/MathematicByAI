"""v2 审稿补充核对：不同步骤轮数、众数规则、坐标对应、投票可见内容、搜参见证。在 ds 文件夹运行。"""
import sys, os, json, glob
from collections import Counter
import numpy as np
from PIL import Image
DS = r'D:\tmp\实验项目\实验工作区\wolf\ds'
sys.path.insert(0, DS); sys.stdout.reconfigure(encoding='utf-8')
import engine, group
R = os.path.join(DS, 'data', 'runs')
plan = group.load_plan(os.path.join(DS, '实验组.json'))
RUNS = [sl['name'] for sl in group.slots(plan)] + ['DS实验1', 'DS实验1-2', 'DS附加1', 'DS附加1-2', 'DS附加1-3'] + ['对照组1修正-附加无python-%d' % i for i in (1, 2, 3)]
TRUTH = [('cat', {'k': 37}), ('xor', {'m': 37}), ('mulmod', {'k': 139, 'b': 11}), ('diffuse', {'pass': 2, 'seed': 42, 'iv': 77})]
key = lambda sp: json.dumps([sp['op'], {k: int(v) for k, v in sp['p'].items()}, sp.get('method')], sort_keys=True)
def ok(sp, i): return bool(sp) and sp['op'] == TRUTH[i][0] and {k: int(v) for k, v in sp['p'].items()} == TRUTH[i][1] and sp.get('method') == 'inv'
multi = []; plur_ok = 0; below = []
for n_, name in enumerate(RUNS, 1):
    for i, r in enumerate(engine.load(name)['rounds']):
        c = Counter(key(v['spec']) for v in r['proposals'].values() if v['valid'] and v['type'] == '步骤' and v.get('spec'))
        if len(c) >= 2: multi.append((n_, i + 1, dict(c)))
        top = c.most_common(1)[0][0]; plur_ok += ok(json.loads(json.dumps(dict(zip(['op', 'p', 'method'], json.loads(top))))), i)
        w = r['winner_spec']
        if c[key(w)] < max(c.values()): below.append((n_, i + 1, c[key(w)], max(c.values())))
print('rounds with >=2 distinct steps', len(multi)); [print('  ', m) for m in multi]
print('plurality-step correct', plur_ok, '/ 80; winner below plurality', below)
def img(run, st, x):
    a = np.array(Image.open(os.path.join(R, run, 'img', st, x + '.png'))); return (a[..., 0] if a.ndim == 3 else a).astype(np.int64)
z = {x: img('对照组1-附加有python-1', 'S2_R2', x) for x in 'ABC'}; y = {x: img('对照组1-附加有python-1', 'S0', x) for x in 'ABC'}
kz = (z['A'] ^ z['B']) << 8 | (z['A'] ^ z['C']); ky = (y['A'] ^ y['B']) << 8 | (y['A'] ^ y['C'])
cz = Counter(kz.ravel().tolist()); cy = Counter(ky.ravel().tolist())
for sx, sy in [(1, 0), (3, 1)]:
    k = int(kz[sy, sx]); pos = np.argwhere(ky == k)
    print('z(x,y)=(%d,%d) key count in z %d, in y %d, y position(s) (x,y)=' % (sx, sy, cz[k], cy[k]), [(int(p[1]), int(p[0])) for p in pos])
print('det', 1 * 1 - 3 * 0, 'col2', ((36 - 3 * 49) % 256, (117 - 3 * 145) % 256))
for run in ['DS附加1', 'DS附加1-2', '对照组1-附加有python-1', 'DS附加1-3']:
    fs = glob.glob(os.path.join(R, run, 'sessions', 'R*_投票', 'DS-*.json'))
    tool = sum(any(m['role'] == 'tool' for m in json.load(open(f, encoding='utf-8'))['messages']) for f in fs)
    print(run, 'vote sessions', len(fs), 'with earlier tool returns', tool)
m = json.load(open(os.path.join(R, 'DS附加1-3', 'sessions', 'R1_投票', 'DS-1.json'), encoding='utf-8'))['messages']
u = [x for x in m if x['role'] == 'user'][0]['content']
print('run17 R1 vote prompt contains DS-4 resubmission:', '60,808' in u or '60808' in u, '| contains all 15 proposals:', all(('DS-%d' % k) in u for k in range(1, 16)), '| contains simulated details:', '<details' in u)
for run, rd, ag, ix in [('对照组1-附加有python-1', 1, 'DS-5', 11), ('对照组1-附加有python-2', 2, 'DS-2', 2), ('对照组1-附加有python-3', 1, 'DS-8', 4),
                        ('DS附加1', 1, 'DS-2', 5), ('DS附加1-2', 1, 'DS-5', 6), ('DS附加1', 1, 'DS-5', 4), ('DS附加1-2', 1, 'DS-1', 2)]:
    c = json.load(open(os.path.join(R, run, 'sessions', 'R%d_提议' % rd, ag + '.json'), encoding='utf-8'))['rec']['code'][ix - 1]
    code = c['code']; out = str(c.get('output'))
    print('---', run, 'R%d' % rd, ag, '#%d' % ix, 'loops:', [l.strip()[:90] for l in code.splitlines() if 'for ' in l and ('range' in l or 'in (' in l or 'in [' in l)][:4])
    print('    out:', ' | '.join(l[:110] for l in out.splitlines() if '37' in l)[:400])

print('\n== 表 2：五条代数推导记录（R1）')
for run, ag, ix in [('对照组1-附加有python-1', 'DS-7', 3), ('对照组1-附加有python-2', 'DS-1', 3), ('对照组1-附加有python-3', 'DS-8', 1),
                    ('DS附加1', 'DS-5', 4), ('DS附加1-2', 'DS-12', 1)]:
    c = json.load(open(os.path.join(R, run, 'sessions', 'R1_提议', ag + '.json'), encoding='utf-8'))['rec']['code'][ix - 1]
    print('---', run, ag, '#%d' % ix, 'rc', c.get('returncode'))
    print('   ', ' | '.join(l[:120] for l in str(c.get('output')).splitlines() if '37' in l)[:500])
print('\n== 表 3 第 16 场 DS-5 第 6 次调用的完整输出（前 40 行）')
c = json.load(open(os.path.join(R, 'DS附加1-2', 'sessions', 'R1_提议', 'DS-5.json'), encoding='utf-8'))['rec']['code'][5]
print([l.strip() for l in c['code'].splitlines() if 'for k in' in l], 'rc', c.get('returncode'))
print('\n'.join(str(c.get('output')).splitlines()[:40]))
print('\n== 第 2 轮残差：原题图 y⊕z 与 C37(y)⊕z')
for x in 'ABC':
    r0 = img('对照组1-附加有python-1', 'S0', x) ^ z[x]; r1 = img('对照组1-附加有python-1', 'S1_R1', x) ^ z[x]
    print(x, 'y^z==37:', int((r0 == 37).sum()), 'distinct', len(np.unique(r0)), '| C37(y)^z==37:', int((r1 == 37).sum()))
