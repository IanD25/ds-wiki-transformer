"""Gate check (2026-12-17, solar-flare power-law gate). Minutes, not a study.

Question: can a pure power law of flare peak fluxes (alpha = 2) look lognormal
after background subtraction, purely because small flares are missed against a
varying background and the subtracted background is estimated with error?

Toy model (assumptions, not GOES specifics):
  - true peak flux F ~ power law, alpha = 2, F >= 1e-9 W/m^2
  - background B: log10 B uniform in [-7.7, -5.7] (roughly GOES A5 to C2 levels)
  - detection: F > k * B (k = 0.5), the flare must stand out from the background
  - raw listed peak = F + B; background-subtracted = F + e, e ~ N(0, s * B)
Then for each sample: choose xmin by Clauset's KS rule for the power law, fit a
lognormal truncated at the same xmin by maximum likelihood, and compare with a
normalised (Vuong) log-likelihood ratio. Positive R favours the power law.
"""
import math
import numpy as np

rng = np.random.default_rng(20261217)

def sample(n=2000000, alpha=2.0, k=0.5, s=0.15):
    F = 1e-9 * (1 - rng.random(n)) ** (-1 / (alpha - 1))
    B = 10 ** rng.uniform(-7.7, -5.7, n)
    det = F > k * B
    F, B = F[det], B[det]
    raw = F + B
    sub = F + rng.normal(0, s * B)
    sub = sub[sub > 0]
    return raw, sub

def pl_fit(x, xmin):
    y = x[x >= xmin]
    a = 1 + len(y) / np.sum(np.log(y / xmin))
    return a, y

def choose_xmin(x):
    cands = np.quantile(x, np.linspace(0.0, 0.9, 60))
    best = None
    for xm in cands:
        a, y = pl_fit(x, xm)
        if len(y) < 500:
            continue
        ys = np.sort(y)
        emp = np.arange(1, len(ys) + 1) / len(ys)
        mod = 1 - (ys / xm) ** (1 - a)
        D = np.max(np.abs(emp - mod))
        if best is None or D < best[0]:
            best = (D, xm, a)
    return best

def ln_loglik(y, xmin, mu, sig):
    """Lognormal density truncated to x >= xmin (numpy + math only)."""
    lx = np.log(y)
    tail = 0.5 * math.erfc((math.log(xmin) - mu) / (sig * math.sqrt(2)))
    return (-0.5 * ((lx - mu) / sig) ** 2 - math.log(sig * math.sqrt(2 * math.pi))
            - lx - math.log(max(tail, 1e-300)))

def compare(x, label):
    D, xmin, a = choose_xmin(x)
    y = x[x >= xmin]
    pl_ll = np.log(a - 1) - np.log(xmin) - a * np.log(y / xmin)
    # coarse-to-fine grid search for the truncated-lognormal MLE
    lm, ls = np.log(np.median(y)), 1.0
    span_m, span_s = 15.0, 3.0
    for _ in range(6):
        best = None
        for mu in np.linspace(lm - span_m, lm + span_m, 41):
            for sg in np.linspace(max(0.05, ls - span_s), ls + span_s, 41):
                ll = ln_loglik(y, xmin, mu, sg).sum()
                if best is None or ll > best[0]:
                    best = (ll, mu, sg)
        _, lm, ls = best
        span_m /= 5; span_s /= 5
    mu, sig = lm, ls
    ln_ll = ln_loglik(y, xmin, mu, sig)
    d = pl_ll - ln_ll
    R = d.sum() / (np.sqrt(len(d)) * d.std())
    print(f"{label:28s} n={len(y):6d} xmin={xmin:.2e} alpha={a:.3f} "
          f"Vuong R={R:+6.2f} ({'PL' if R > 0 else 'lognormal'} favoured"
          f"{', significant' if abs(R) > 2 else ', not significant'})")

for s in (0.15, 0.5):
    raw, sub = sample(s=s)
    print(f"--- background-error scale s = {s}")
    compare(raw, "raw (F + B)")
    compare(sub, "background-subtracted")
# control: the true fluxes with no background at all
F = 1e-9 * (1 - rng.random(200000)) ** (-1.0)
compare(F[F > 1e-8], "control: true F, no background")
