"""Claude 对 Gemini 脚本 Test 3 的核对与修正（2026-12-06）。
(a) 检查 Gemini 的 FFT 正向合成 S_true 与显式 W@eta0 的比例；
(b) 用显式 S = W@eta0 重跑 Test 3（N=256, T=N-1，模型 G / Q，各 300 个满秩环）。
其余函数原样从 gemini_C_round1.py 复制。用法: python3 -I claude_C_test3_fix.py
"""
import numpy as np
rng = np.random.default_rng(20261206)
def build_W_explicit(eps):
    N = len(eps); W = np.empty((N, N)); W[0] = 1.0
    for t in range(1, N): W[t] = W[t - 1] * np.roll(eps, -(t - 1))
    return W
def twisted_spectrum(eps):
    N = len(eps); h_ext = np.ones(N + 1, dtype=np.int64); h_ext[1:] = np.cumprod(eps)
    h = h_ext[:N]; P = int(h_ext[N])
    twist_inv = np.ones(N, dtype=np.complex128) if P == 1 else np.exp(-1j * np.pi * np.arange(N) / N)
    return h, P, twist_inv, np.fft.fft(h * twist_inv)
def twisted_fft_decode(Y, eps):
    N = len(eps); h, P, twist_inv, H_conj = twisted_spectrum(eps)
    z_hat = (twist_inv * np.fft.fft(np.fft.fft(Y * twist_inv) / H_conj) / N).real
    return h * np.where(z_hat >= 0.0, 1, -1)
N = 256
# (a)
eps = rng.choice([-1, 1], size=N); h, P, tw, Hc = twisted_spectrum(eps); eta0 = rng.choice([-1, 1], size=N)
z = h * eta0; B = N * np.fft.ifft(z * np.conj(tw)); S_g = (np.conj(tw) * np.fft.ifft(B * Hc) * N).real
S_x = build_W_explicit(eps) @ eta0
print("(a) Gemini S_true / explicit S: ratio =", np.round(np.linalg.lstsq(S_x[:, None], S_g, rcond=None)[0][0], 3),
      " max|S_true|=", np.abs(S_g).max().round(1), " max|S|=", np.abs(S_x).max())
# (b)
print("(b) corrected Test 3, N=256, reference sqrt(N)/lnN =", round(np.sqrt(N) / np.log(N), 2))
for alpha in [0.10, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50]:
    delta = N ** alpha; okG = okQ = 0; berG = berQ = 0.0; valid = 0
    while valid < 300:
        eps = rng.choice([-1, 1], size=N)
        if np.min(np.abs(twisted_spectrum(eps)[3])) < 1e-8: continue
        valid += 1; eta0 = rng.choice([-1, 1], size=N); S = build_W_explicit(eps) @ eta0
        eG = np.mean(twisted_fft_decode(S + rng.normal(0, delta, N), eps) != eta0)
        eQ = np.mean(twisted_fft_decode(delta * np.floor(S / delta + 0.5), eps) != eta0)
        okG += eG == 0; berG += eG; okQ += eQ == 0; berQ += eQ
    print(f"alpha={alpha:.2f} (Delta={delta:5.2f}) | G: Exact={okG/valid:.3f} BER={berG/valid:.4f} | Q: Exact={okQ/valid:.3f} BER={berQ/valid:.4f}")
