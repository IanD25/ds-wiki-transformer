"""Q5 follow-up (added after the first grid showed UA and WL are small worlds for every rule setting).

Hypothesis being checked (stated before running): triadic-closure links join nodes at distance 2,
so they can shrink distances but cannot create large-scale geometry. The large-scale dimension is
inherited from whatever places the births (the non-copying part), not set by the copying rule.

LOC protocol: anchor = previous newborn (a chain backbone) with prob 1-p; uniform random node with
prob p (long-range births). Expect: p = 0 -> d ~ 1 (a thick band) for every rule setting;
p > 0 -> small world, with the crossover set by p (Watts-Strogatz-like), not by gamma/k_max.

LAT test: start from a 2D torus (40x40) and apply only closure events (no births) by the rule;
track ball-growth / spectral estimates as closure density rises. Expect d ~ 2 to persist at large
scale while distances shrink by a constant factor; heavy densification eventually collapses the
small torus.
"""
import json, random, sys, time
import numpy as np
from q5_growth import closure_link, measure, lattice

SN = (500, 1000, 2000, 4000, 8000, 16000)


def grow_loc(p, g, a, k, form, m=2, r=1, snaps=SN, seed=0):
    rng = random.Random(seed)
    nmax = max(snaps)
    adj = [set() for _ in range(nmax)]
    for (i, j) in [(0, 1), (1, 2), (0, 2)]:
        adj[i].add(j); adj[j].add(i)
    n = 3; out = []
    while n < nmax:
        u = n; n += 1
        anc = rng.randrange(u) if rng.random() < p else u - 1
        adj[u].add(anc); adj[anc].add(u)
        for _ in range(m):
            closure_link(adj, u, g, a, k, form, rng)
        for _ in range(r):
            closure_link(adj, rng.randrange(n), g, a, k, form, rng)
        if n in snaps:
            out.append(measure(adj[:n], n, rng))
    return out


if __name__ == "__main__":
    res = []
    jobs = []
    for p in (0.0, 0.001, 0.01, 0.1):
        for (form, a, k) in (("corr", 1.0, 2), ("orig", 10.0, 2), ("none", 0.0, 0)):
            for g in (1.0, 3.0):
                jobs.append(dict(p=p, form=form, a=a, k=k, g=g))
    for j in jobs:
        t = time.time()
        out = grow_loc(j["p"], j["g"], j["a"], j["k"], j["form"])
        res.append(dict(params=j, snaps=out, secs=time.time() - t))
        json.dump(res, open("loc_results.json", "w"))
        print(j, [round(o["ell"], 1) for o in out], [None if o["d_ball"] is None else round(o["d_ball"], 2) for o in out],
              round(out[-1]["d_spec"]["10-40"] or -1, 2), round(out[-1]["clustering"], 2), out[-1]["s_max_edge"],
              round(time.time() - t, 1), flush=True)
    # lattice densification
    lat = []
    for (form, a, k, g) in (("corr", 1.0, 2, 1.0), ("corr", 1.0, 2, 3.0), ("orig", 10.0, 2, 3.0), ("none", 0.0, 0, 1.0)):
        rng = random.Random(5)
        adj, n = lattice(2, 40)
        traj = []
        done = 0
        for target in (0, n // 2, n, 2 * n, 4 * n, 8 * n):
            while done < target:
                closure_link(adj, rng.randrange(n), g, a, k, form, rng); done += 1
            mres = measure(adj, n, rng)
            traj.append(dict(closures_per_node=target / n, ell=mres["ell"], d_ball=mres["d_ball"],
                             d_spec=mres["d_spec"], mean_deg=mres["mean_deg"], C=mres["clustering"],
                             smax=mres["s_max_edge"]))
        lat.append(dict(form=form, a=a, k=k, g=g, traj=traj))
        print("LAT", form, a, k, g, [(t["closures_per_node"], round(t["ell"], 1), None if t["d_ball"] is None else round(t["d_ball"], 2),
                                   round(t["d_spec"]["10-40"] or -1, 2), round(t["mean_deg"], 1)) for t in traj], flush=True)
    json.dump(lat, open("lattice_results.json", "w"), indent=1)
