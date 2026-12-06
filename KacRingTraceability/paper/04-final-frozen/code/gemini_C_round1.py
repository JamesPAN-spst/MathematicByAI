# Gemini P1 块C 数值脚本，原样摘自 inbox/Gemini_P1_C_20261206T0055Z.md（条目 C-004）
import numpy as np

rng = np.random.default_rng(20261206)

def build_W_explicit(eps):
    N = len(eps)
    W = np.empty((N, N), dtype=np.float64)
    W[0] = 1.0
    for t in range(1, N):
        W[t] = W[t - 1] * np.roll(eps, -(t - 1))
    return W

def twisted_spectrum(eps):
    N = len(eps)
    h_ext = np.ones(N + 1, dtype=np.int64)
    h_ext[1:] = np.cumprod(eps)
    h = h_ext[:N]
    P = int(h_ext[N])
    twist_inv = np.ones(N, dtype=np.complex128) if P == 1 else np.exp(-1j * np.pi * np.arange(N) / N)
    H_conj = np.fft.fft(h * twist_inv)
    return h, P, twist_inv, H_conj

def twisted_fft_decode(Y, eps, rank1_repair=False):
    N = len(eps)
    h, P, twist_inv, H_conj = twisted_spectrum(eps)
    Y_hat = np.fft.fft(Y * twist_inv)
    zero_mask = np.abs(H_conj) < 1e-9
    if not np.any(zero_mask):
        B = Y_hat / H_conj
        z_hat = (twist_inv * np.fft.fft(B) / N).real
        return h * np.where(z_hat >= 0.0, 1, -1)
    if rank1_repair and np.sum(zero_mask) == 1:
        idx0 = int(np.argmax(zero_mask))
        B = np.where(zero_mask, 0.0, Y_hat / np.where(zero_mask, 1.0, H_conj))
        z_perp = (twist_inv * np.fft.fft(B) / N).real
        # Null mode u0 in z-space satisfies zeta_idx0^j in {+1, -1}
        zeta0 = (1.0 if P == 1 else np.exp(1j * np.pi / N)) * np.exp(2j * np.pi * idx0 / N)
        sign_mode = np.round((zeta0 ** (-np.arange(N))).real).astype(np.int64)
        w_perp = sign_mode * z_perp
        c_est = -0.5 * (np.max(w_perp) + np.min(w_perp))
        z_rec = sign_mode * np.where(w_perp + c_est >= 0.0, 1, -1)
        return h * z_rec
    return None

print("=== Test 1: Exact SVD vs Twisted Littlewood Spectrum & Rank-1 Repair ===")
max_svd_err = 0.0
exact_ok = 0
for N_test in [18, 19]:
    for _ in range(10):
        eps = rng.choice([-1, 1], size=N_test)
        W = build_W_explicit(eps)
        svd_vals = np.sort(np.linalg.svd(W, compute_uv=False))
        h, P, _, H_conj = twisted_spectrum(eps)
        fft_vals = np.sort(np.abs(H_conj))
        max_svd_err = max(max_svd_err, float(np.max(np.abs(svd_vals - fft_vals))))
        if fft_vals[0] > 1e-9:
            eta0 = rng.choice([-1, 1], size=N_test)
            eta_rec = twisted_fft_decode(W @ eta0, eps)
            exact_ok += int(np.array_equal(eta0, eta_rec))
print(f"Max |SVD(W_N) - |H(zeta)|| error: {max_svd_err:.3e}, Full-rank FFT exact trials: {exact_ok}")

# Test rank-1 repair on even N=18 with H(1)=0 and P=+1
repair_trials, repair_ok = 0, 0
while repair_trials < 50:
    eps = rng.choice([-1, 1], size=18)
    h, P, _, H_conj = twisted_spectrum(eps)
    if P == 1 and abs(H_conj[0]) < 1e-9 and np.sum(np.abs(H_conj) < 1e-9) == 1:
        W = build_W_explicit(eps)
        eta0 = rng.choice([-1, 1], size=18)
        if not (np.array_equal(eta0, h) or np.array_equal(eta0, -h)):
            repair_trials += 1
            eta_rec = twisted_fft_decode(W @ eta0, eps, rank1_repair=True)
            repair_ok += int(eta_rec is not None and np.array_equal(eta0, eta_rec))
print(f"Rank-1 (H(1)=0) pseudoinverse+1D repair exact recovery: {repair_ok}/{repair_trials}\n")

print("=== Test 2: Spectral Conditioning & Rayleigh Law across Biases r ===")
for r in [0.0, 0.4, 0.7]:
    p_plus = 0.5 * (1.0 + r)
    rayleigh_mean_th = np.sqrt(0.5 * np.pi * (1.0 - r**2) / (1.0 + r**2))
    for N in [128, 512, 1024]:
        trials = 1000
        smins, inv_sq_sums, l1_norms, kappas = [], [], [], []
        full_rank_cnt = 0
        for _ in range(trials):
            eps = np.where(rng.random(N) < p_plus, 1, -1)
            _, _, _, H_conj = twisted_spectrum(eps)
            absH = np.abs(H_conj)
            smin = float(np.min(absH))
            if smin > 1e-8:
                full_rank_cnt += 1
                smins.append(smin)
                inv_sq_sums.append(float(np.sum(1.0 / (absH ** 2))))
                g = np.fft.fft(1.0 / H_conj) / N
                l1_norms.append(float(np.sum(np.abs(g))))
                kappas.append(float(np.max(absH) / smin))
        smins = np.array(smins)
        surv_1 = float(np.mean(smins > 1.0))
        surv_1_th = float(np.exp(-0.5 * (1.0 + r**2) / (1.0 - r**2)))
        print(
            f"r={r:.1f}, N={N:4d} | FullRank={full_rank_cnt/trials:.3f} | "
            f"E[smin]={np.mean(smins):.3f} (th={rayleigh_mean_th:.3f}), P(smin>1)={surv_1:.3f} (th={surv_1_th:.3f}) | "
            f"med(sum|H|^-2)/lnN={np.median(inv_sq_sums)/np.log(N):.3f} | "
            f"med(||W^-1||_inf)/sqrt(lnN)={np.median(l1_norms)/np.sqrt(np.log(N)):.3f} | "
            f"med(kappa)/sqrt(N lnN)={np.median(kappas)/np.sqrt(N*np.log(N)):.3f}"
        )
print()

print("=== Test 3: Single-Period (T=N-1, N=256) Twisted-FFT Decoding vs Precision Exponent alpha ===")
N = 256
pred_delta_fft = np.sqrt(N) / np.log(N)
print(f"N={N}, reference scale sqrt(N)/ln(N) = {pred_delta_fft:.2f} (alpha_ref = {np.log(pred_delta_fft)/np.log(N):.3f})")
for alpha in [0.10, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50]:
    delta = N ** alpha
    ok_G, ber_G, ok_Q, ber_Q = 0, 0.0, 0, 0.0
    valid = 0
    while valid < 300:
        eps = rng.choice([-1, 1], size=N)
        h, P, twist_inv, H_conj = twisted_spectrum(eps)
        if np.min(np.abs(H_conj)) < 1e-8:
            continue
        valid += 1
        eta0 = rng.choice([-1, 1], size=N)
        # Fast forward synthesis S = W_N eta0 in O(N log N) via twisted FFT!
        z = h * eta0
        B_true = N * np.fft.ifft(z * np.conj(twist_inv))
        S_true = (np.conj(twist_inv) * np.fft.ifft(B_true * H_conj) * N).real
        # Model G: Gaussian noise
        Y_G = S_true + rng.normal(0.0, delta, size=N)
        rec_G = twisted_fft_decode(Y_G, eps)
        err_G = np.mean(rec_G != eta0)
        ber_G += err_G
        ok_G += int(err_G == 0.0)
        # Model Q: Deterministic quantization
        Y_Q = delta * np.floor(S_true / delta + 0.5)
        rec_Q = twisted_fft_decode(Y_Q, eps)
        err_Q = np.mean(rec_Q != eta0)
        ber_Q += err_Q
        ok_Q += int(err_Q == 0.0)
    print(
        f"alpha={alpha:.2f} (Delta={delta:5.2f}) | "
        f"Model G: Exact={ok_G/valid:.3f}, BER={ber_G/valid:.4f} | "
        f"Model Q: Exact={ok_Q/valid:.3f}, BER={ber_Q/valid:.4f}"
    )
print()

print("=== Test 4: Exact Conditional Entropy R_T(Delta)/N on N=14 (All 16384 States, Model Q) ===")
N_sm = 14
bits = ((np.arange(1 << N_sm)[:, None] >> np.arange(N_sm)) & 1) * 2 - 1  # (2^N, N)
full_eps_list = []
while len(full_eps_list) < 20:
    e = rng.choice([-1, 1], size=N_sm)
    if np.min(np.abs(twisted_spectrum(e)[3])) > 1e-8:
        full_eps_list.append(e)

for delta in [1.0, 3.0, 5.0, 8.0, 12.0]:
    R_curve = np.zeros(N_sm)
    for e in full_eps_list:
        W_sm = build_W_explicit(e)
        S_all = bits @ W_sm.T  # (2^N, N)
        Q_all = np.floor(S_all / delta + 0.5).astype(np.int32)
        for t in range(N_sm):
            _, counts = np.unique(Q_all[:, : t + 1], axis=0, return_counts=True)
            probs = counts / float(1 << N_sm)
            H_Y = -np.sum(probs * np.log2(probs))
            R_curve[t] += (N_sm - H_Y) / N_sm
    R_curve /= len(full_eps_list)
    snap = ", ".join([f"T={t}:{R_curve[t]:.3f}" for t in [3, 6, 9, 13]])
    print(f"Delta={delta:4.1f} (Delta/sqrt(N)={delta/np.sqrt(N_sm):.2f}) | R_T/N -> {snap}")
