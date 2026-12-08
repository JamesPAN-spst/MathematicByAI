"""标准指纹：对一个目录里的 A/B/C 三张图做固定的一组统计，每轮都用同一套，不针对任何假设。
用法: python -I fp.py <目录>  → 打印 Markdown
"""
import sys, os
import numpy as np
from PIL import Image

NAMES = ['A', 'B', 'C']


def load(d):
    return {n: np.array(Image.open(os.path.join(d, n + '.png')).convert('L'), dtype=np.int64) for n in NAMES}


def corr(a, b):
    a = a.astype(float).ravel(); b = b.astype(float).ravel()
    if a.std() == 0 or b.std() == 0:
        return float('nan')
    return float(np.corrcoef(a, b)[0, 1])


def f2(x):
    return 'nan' if x != x else f'{x:.3f}'


def dct8_profile(x):
    n = 8
    C = np.array([[(np.sqrt(1 / n) if u == 0 else np.sqrt(2 / n)) * np.cos((2 * k + 1) * u * np.pi / 16) for k in range(n)] for u in range(n)])
    h, w = x.shape
    B = x[:h // 8 * 8, :w // 8 * 8].astype(float).reshape(h // 8, 8, w // 8, 8).transpose(0, 2, 1, 3)
    Y = np.einsum('uk,abkl,vl->abuv', C, B, C)
    uv = np.add.outer(np.arange(8), np.arange(8))
    return [float(np.abs(Y[:, :, uv == s]).mean()) for s in range(15)]


def spectrum(x):
    F = np.fft.fft2(x.astype(float))
    P = np.abs(F) ** 2
    P[0, 0] = 0
    h, w = x.shape
    fy = np.fft.fftfreq(h) * h; fx = np.fft.fftfreq(w) * w
    r = np.sqrt(fy[:, None] ** 2 + fx[None, :] ** 2)
    bands = [(0, 8), (8, 16), (16, 32), (32, 64), (64, 128), (128, 999)]
    tot = P.sum()
    if tot <= 0:   # 常量图：去掉直流分量后没有能量，能量占比和累计半径都无定义
        return [0.0] * len(bands), float('nan'), float('nan')
    frac = [P[(r > lo) & (r <= hi)].sum() / tot for lo, hi in bands]
    order = np.argsort(r.ravel()); cum = np.cumsum(P.ravel()[order]) / tot
    rs = r.ravel()[order]
    r99 = rs[min(np.searchsorted(cum, 0.99), cum.size - 1)]
    r999 = rs[min(np.searchsorted(cum, 0.999), cum.size - 1)]
    return frac, r99, r999


def boundary_ratio(x, b):
    dx = np.abs(np.diff(x, axis=1)).astype(float)
    cols = np.arange(dx.shape[1])
    on = (cols + 1) % b == 0
    if dx[:, ~on].mean() == 0:
        return float('nan')
    return dx[:, on].mean() / dx[:, ~on].mean()


def report(d):
    im = load(d)
    out = []
    out.append('### 单图统计\n')
    out.append('| 指标 | ' + ' | '.join(NAMES) + ' |')
    out.append('|---|' + '---|' * len(NAMES))
    rows = {}
    for n, x in im.items():
        H = np.bincount(x.ravel(), minlength=256)
        used = np.nonzero(H)[0]
        steps = np.diff(used)
        r = rows.setdefault
        r('尺寸', []).append(f'{x.shape[1]}×{x.shape[0]}')
        r('灰度级数 / min / max', []).append(f'{len(used)} / {x.min()} / {x.max()}')
        r('均值 / 标准差', []).append(f'{x.mean():.1f} / {x.std():.1f}')
        r('直方图非均匀度 (计数的 std/mean)', []).append(f2(H.std() / H.mean()))
        r('相邻已用灰度级的间隔 (最常见 / 最小 / 最大)', []).append(
            '—' if len(steps) == 0 else f'{np.bincount(steps).argmax()} / {steps.min()} / {steps.max()}')
        r('偶数值占比', []).append(f2((x % 2 == 0).mean()))
        r('值=0 像素数 / 值=255 像素数', []).append(f'{(x == 0).sum()} / {(x == 255).sum()}')
        r('位平面 1 的占比 (bit7…bit0)', []).append(' '.join(f'{((x >> k) & 1).mean():.2f}' for k in range(7, -1, -1)))
        r('最低位平面水平相邻一致率', []).append(f2(((x[:, 1:] & 1) == (x[:, :-1] & 1)).mean()))
        r('相邻相关 水平 / 垂直 / 对角', []).append(
            f'{f2(corr(x[:, 1:], x[:, :-1]))} / {f2(corr(x[1:], x[:-1]))} / {f2(corr(x[1:, 1:], x[:-1, :-1]))}')
        r('平均绝对差 水平 / 垂直', []).append(f'{np.abs(np.diff(x, axis=1)).mean():.2f} / {np.abs(np.diff(x, axis=0)).mean():.2f}')
        frac, r99, r999 = spectrum(x)
        r('FFT 能量占比 半径 (0,8] (8,16] (16,32] (32,64] (64,128] >128', []).append(' '.join(f'{v:.3f}' for v in frac))
        r('FFT 累计能量 99% / 99.9% 所在半径', []).append(f'{r99:.1f} / {r999:.1f}')
        r('8×8 DCT 系数平均绝对值 按 u+v=0…14', []).append(' '.join(f'{v:.1f}' for v in dct8_profile(x)))
        r('列边界跳变比 b=4/8/16/32/64 (边界处绝对差 ÷ 其他处)', []).append(
            ' '.join(f2(boundary_ratio(x, b)) for b in (4, 8, 16, 32, 64)))
        r('四角 16×16 区域均值 (左上 右上 左下 右下)', []).append(
            ' '.join(f'{v.mean():.0f}' for v in (x[:16, :16], x[:16, -16:], x[-16:, :16], x[-16:, -16:])))
    for k, v in rows.items():
        out.append(f'| {k} | ' + ' | '.join(v) + ' |')
    out.append('\n### 三图之间\n')
    out.append('| 对 | 像素相关 | 直方图 L1 距离 (占像素数比例) | 同位置相等的比例 | 值=0 位置的 Jaccard |')
    out.append('|---|---|---|---|---|')
    for i in range(3):
        for j in range(i + 1, 3):
            a, b = im[NAMES[i]], im[NAMES[j]]
            Ha, Hb = np.bincount(a.ravel(), minlength=256), np.bincount(b.ravel(), minlength=256)
            za, zb = a == 0, b == 0
            jac = (za & zb).sum() / max(1, (za | zb).sum())
            out.append(f'| {NAMES[i]}–{NAMES[j]} | {f2(corr(a, b))} | {np.abs(Ha - Hb).sum() / a.size:.3f} | {(a == b).mean():.3f} | {jac:.3f} |')
    allx = np.stack([im[n] for n in NAMES])
    out.append(f'\n三图同位置全相等的像素比例：{(np.ptp(allx, axis=0) == 0).mean():.3f}')
    return '\n'.join(out)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    print(report(sys.argv[1]))
