# G5 triviality check: what median-binarised LZ76 complexity reduces to for AR(1) processes.
import numpy as np
rng = np.random.default_rng(1)

def lz76(s):
    # Kaspar & Schuster 1987 LZ76 phrase count for a 0/1 sequence
    n = len(s); i, k, l = 0, 1, 1; c, kmax = 1, 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n: c += 1; break
        else:
            kmax = max(k, kmax); i += 1
            if i == l:
                c += 1; l += kmax
                if l + 1 > n: break
                i, k, kmax = 0, 1, 1
            else: k = 1
    return c * np.log2(n) / n

def ar1(phi, n, noise):
    e = noise(n); x = np.zeros(n)
    for t in range(1, n): x[t] = phi * x[t - 1] + e[t]
    return x

def binar(x): return (x > np.median(x)).astype(int)
def rank_ac1(x):
    r = np.argsort(np.argsort(x)); return np.corrcoef(r[:-1], r[1:])[0, 1]
def phase_surr(x):
    f = np.fft.rfft(x - x.mean()); ph = rng.uniform(0, 2*np.pi, len(f)); ph[0] = 0
    return np.fft.irfft(np.abs(f) * np.exp(1j*ph), len(x)) + x.mean()

n, reps = 500, 40
gauss = lambda n: rng.normal(size=n)
stable = lambda n: rng.standard_cauchy(size=n)   # alpha = 1, heavy tails
print("phi   LZ(gauss,sd1) LZ(gauss,sd10) LZ(cauchy)  rankAC1(gauss) rankAC1(cauchy)  LZ-surrogateZ(gauss)")
for phi in [0.3, 0.5, 0.7, 0.8, 0.9, 0.95]:
    a = [lz76(binar(ar1(phi, n, gauss))) for _ in range(reps)]
    b = [lz76(binar(10 * ar1(phi, n, gauss))) for _ in range(reps)]
    c = [lz76(binar(ar1(phi, n, stable))) for _ in range(reps)]
    ra = [rank_ac1(ar1(phi, n, gauss)) for _ in range(reps)]
    rc = [rank_ac1(ar1(phi, n, stable)) for _ in range(reps)]
    z = []
    for _ in range(15):
        x = ar1(phi, n, gauss); s = [lz76(binar(phase_surr(x))) for _ in range(19)]
        z.append((lz76(binar(x)) - np.mean(s)) / np.std(s))
    print(f"{phi:4.2f}  {np.mean(a):.3f}         {np.mean(b):.3f}          {np.mean(c):.3f}       {np.mean(ra):.3f}          {np.mean(rc):.3f}           {np.mean(z):+.2f}")

# how tightly does LZ follow rank AC1 across series? (pooled over phi)
L, R = [], []
for phi in np.linspace(0.3, 0.95, 14):
    for _ in range(20):
        x = ar1(phi, n, gauss); L.append(lz76(binar(x))); R.append(rank_ac1(x))
print("Spearman-like corr(LZ, rankAC1) gauss pooled:", round(np.corrcoef(np.argsort(np.argsort(L)), np.argsort(np.argsort(R)))[0,1], 3))
