import sys, os
import numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
R = r'D:\tmp\实验项目\实验工作区\wolf\ds\data\runs'
def img(run, st, x):
    a = np.array(Image.open(os.path.join(R, run, 'img', st, x + '.png')))
    if a.ndim == 3:
        assert (a[..., 0] == a[..., 1]).all() and (a[..., 0] == a[..., 2]).all(); a = a[..., 0]
    return a.astype(np.int64)
y = {x: img('DS附加1-3', 'S0', x) for x in 'ABC'}
z = {x: img('对照组1-附加有python-1', 'S2_R2', x) for x in 'ABC'}
for x in 'ABC':   # S0 应等于 cat37(xor37(z))：先验证 z 正确（原点残差 37）
    print(x, 'y0^z0', y[x][0, 0] ^ z[x][0, 0])
ky = ((y['A'] ^ y['B']) << 8 | (y['A'] ^ y['C'])).ravel()
kz = ((z['A'] ^ z['B']) << 8 | (z['A'] ^ z['C'])).ravel()
print('multiset equal', np.array_equal(np.sort(ky), np.sort(kz)), 'distinct keys', len(np.unique(kz)))
from collections import Counter
cz = Counter(kz.tolist())
cnt = Counter(cz[k] for k in ky.tolist())
print('positions with 1/2/4 candidates', cnt[1], cnt[2], cnt[4], 'sum', sum(cnt.values()))
pos = {}
for i, k in enumerate(kz.tolist()): pos.setdefault(k, []).append(i)
print('cands idx256', pos[ky[256]], 'idx1', pos[ky[1]])
M = np.array([[1, 1], [1, 2]]); P = np.eye(2, dtype=np.int64)
for _ in range(37): P = P @ M % 256
print('M^37', P.tolist())
for run in ['对照组1-附加无python-1', '对照组1-附加无python-2', '对照组1-附加无python-3', 'DS附加1-3']:
    out = []
    for x in 'ABC':
        r = img(run, 'S1_R1', x) ^ z[x]
        out.append((int((r == 90).sum()), len(np.unique(r)), int(r[0, 0])))
    print(run, 'S1_R1^z: (==90, distinct, origin)', out)
