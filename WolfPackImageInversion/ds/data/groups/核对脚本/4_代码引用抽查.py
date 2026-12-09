import sys, os, json, glob, re
sys.stdout.reconfigure(encoding='utf-8')
R = r'D:\tmp\实验项目\实验工作区\wolf\ds\data\runs'
NUM = {3: '对照组1-附加有python-1', 7: '对照组1-附加有python-2', 11: '对照组1-附加有python-3', 15: 'DS附加1', 16: 'DS附加1-2'}
for n, run in NUM.items():
    c = [sum(len(json.load(open(f, encoding='utf-8'))['rec']['code']) for f in glob.glob(os.path.join(R, run, 'sessions', f'R{r}_提议', 'DS-*.json'))) for r in (1, 2)]
    print(n, 'R1/R2 calls', c)
def code(n, r, L, i):
    rec = json.load(open(os.path.join(R, NUM[n], 'sessions', f'R{r}_提议', f'DS-{L}.json'), encoding='utf-8'))['rec']
    return rec['code'][i - 1]
for (n, r, L, i) in [(3, 1, 5, 11), (3, 1, 15, 4), (11, 1, 8, 8), (16, 2, 5, 1), (7, 2, 2, 2), (11, 1, 8, 4)]:
    c = code(n, r, L, i)
    loops = re.findall(r'for\s+\w+\s+in\s+range\([^)]*\)', c['code'])
    print(f'--- {n:02d} R{r} {L}#{i} rc={c["returncode"]} loops={loops[:4]}')
    print('  code:', re.sub(r'\s+', ' ', c['code'])[:420])
    print('  out :', re.sub(r'\s+', ' ', c['output'])[:300])
