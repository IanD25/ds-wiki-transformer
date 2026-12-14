import json, time, sys
from q5_growth import grow
SN = (500, 1000, 2000, 4000, 8000, 16000)
forms = [("none", 0.0, 0), ("orig", 10.0, 2), ("orig", 10.0, 6), ("corr", 1.0, 2), ("corr", 1.0, 6)]
gammas = [0.0, 0.5, 1.0, 2.0, 3.0]
jobs = []
for proto, L in [("UA", 2), ("WL", 2), ("WL", 4)]:
    jobs.append(dict(protocol=proto, L=L, g=0.0, a=0.0, k=0, form="none", m=0, r=0, seed=0))  # tree baseline
    for (form, a, k) in forms:
        for g in gammas:
            jobs.append(dict(protocol=proto, L=L, g=g, a=a, k=k, form=form, m=2, r=1, seed=0))
# seed replicates and m/r variation on a few configs
for proto, L in [("UA", 2), ("WL", 2)]:
    for seed in (1, 2):
        for g in (1.0, 3.0):
            jobs.append(dict(protocol=proto, L=L, g=g, a=1.0, k=2, form="corr", m=2, r=1, seed=seed))
    for (m, r) in [(1, 0), (4, 2)]:
        jobs.append(dict(protocol=proto, L=L, g=1.0, a=1.0, k=2, form="corr", m=m, r=r, seed=0))
res = []
t0 = time.time()
for j in jobs:
    t = time.time()
    out = grow(j["protocol"], j["g"], j["a"], j["k"], j["form"], m=j["m"], r=j["r"], L=j["L"], snaps=SN, seed=j["seed"])
    res.append(dict(params=j, snaps=out, secs=time.time() - t))
    json.dump(res, open("grid_results.json", "w"))
    print(len(res), "/", len(jobs), j, round(time.time() - t, 1), flush=True)
print("total", time.time() - t0)
