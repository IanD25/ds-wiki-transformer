import json, math
import numpy as np
res = json.load(open("grid_results.json"))
rows = []
lines = []
hdr = ("proto L  form  a    k  g    m r seed | ell@1k ell@16k | d_ell(1k-2k) d_ell(8k-16k) | "
       "ell~lnN R2  ell~N^x R2 | d_ball@16k | dspec10-40@2k @16k | C@16k smax@16k kmax@16k")
lines.append(hdr)
for r in res:
    p = r["params"]; S = r["snaps"]
    N = np.array([s["N"] for s in S], float); ell = np.array([s["ell"] for s in S])
    dloc = np.diff(np.log(N)) / np.diff(np.log(ell))
    # fits: ell = a + b lnN  vs  ln ell = c + x lnN
    A = np.vstack([np.log(N), np.ones_like(N)]).T
    def r2(y, X):
        coef, *_ = np.linalg.lstsq(X, y, rcond=None); yh = X @ coef
        return 1 - ((y - yh) ** 2).sum() / ((y - y.mean()) ** 2).sum(), coef
    r2log, cl = r2(ell, A)
    r2pow, cp = r2(np.log(ell), A)
    ds2k = S[2]["d_spec"]["10-40"]; ds16 = S[-1]["d_spec"]["10-40"]
    row = dict(params=p, ell=ell.tolist(), d_ell_local=dloc.tolist(), r2_log=r2log, r2_pow=r2pow,
               pow_exp=float(cp[0]), d_ball_16k=S[-1]["d_ball"], dspec_2k=ds2k, dspec_16k=ds16,
               C=S[-1]["clustering"], smax=S[-1]["s_max_edge"], kmax_deg=S[-1]["max_deg"],
               mean_deg=S[-1]["mean_deg"])
    rows.append(row)
    fmt = lambda x: "  -  " if x is None else f"{x:5.2f}"
    lines.append(f"{p['protocol']:3s} {p['L']}  {p['form']:4s} {p['a']:4.0f} {p['k']}  {p['g']:3.1f}  {p['m']} {p['r']} {p['seed']}    | "
                 f"{ell[1]:5.2f} {ell[-1]:6.2f} | {dloc[0]:6.2f} {dloc[-1]:6.2f} | {r2log:.3f} {r2pow:.3f} | "
                 f"{fmt(S[-1]['d_ball'])} | {fmt(ds2k)} {fmt(ds16)} | {S[-1]['clustering']:.2f} {S[-1]['s_max_edge']:4d} {S[-1]['max_deg']:5d}")
open("summary_table.txt", "w").write("\n".join(lines) + "\n")
json.dump(rows, open("summary.json", "w"), indent=1)
print("\n".join(lines))
