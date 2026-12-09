import sys, os, json, re, glob
from collections import Counter
DS = r'D:\tmp\实验项目\实验工作区\wolf\ds'
sys.path.insert(0, DS); sys.stdout.reconfigure(encoding='utf-8')
import engine, group
plan = group.load_plan(os.path.join(DS, '实验组.json'))
RUNS = [sl['name'] for sl in group.slots(plan)] + ['DS实验1', 'DS实验1-2', 'DS附加1', 'DS附加1-2', 'DS附加1-3'] + ['对照组1修正-附加无python-%d' % i for i in (1, 2, 3)]
fps = Counter(); ids = set(); allpy = Counter(); T = Counter()
for n, name in enumerate(RUNS, 1):
    inp = out = cache = reas = api = py = 0; rc = Counter()
    for f in glob.glob(engine.P('runs', name, 'sessions', 'R*_*', '*.json')):
        rec = json.load(open(f, encoding='utf-8'))['rec']
        ph = os.path.basename(os.path.dirname(f)).split('_')[1]
        for c in rec['calls']:
            u = c.get('usage') or {}
            inp += u.get('prompt_tokens', 0); out += u.get('completion_tokens', 0)
            cache += u.get('prompt_cache_hit_tokens', 0) or 0
            reas += ((u.get('completion_tokens_details') or {}).get('reasoning_tokens') or 0)
            api += 1; fps[c.get('system_fingerprint')] += 1; ids.add(c['id'])
        for c in rec['code']:
            py += 1
            k = 'blocked' if c.get('blocked') else ('ok' if c['returncode'] == 0 else f"rc{c['returncode']}")
            rc[k] += 1; allpy[k] += 1
            allpy['startup' if os.path.basename(f) == '主代理.json' else ph] += 1
    T['in'] += inp; T['out'] += out; T['api'] += api; T['py'] += py
    print(f'{n:02d} in {inp:,} out {out:,} cache {cache:,} reas {reas:,} api {api} py {py} {dict(rc)}')
print('total', dict(T), 'unique ids', len(ids))
print('fingerprints', fps)
print('python', allpy)
# 实测 计数（无工具场）
for name in RUNS:
    s = engine.load(name)
    if s['cfg']['tools']: continue
    fs = glob.glob(engine.P('inbox', name, 'R*_提议_DS-*.md'))
    print(name, 'proposals', len(fs), '含实测', sum('实测' in open(f, encoding='utf-8').read() for f in fs))
