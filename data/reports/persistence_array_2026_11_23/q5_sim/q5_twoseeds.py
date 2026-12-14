"""Reviewer request: run disconnected 'regions' (independent seeds, same rule) and compare settled statistics.
Adds a copied trait: each newborn copies the binary trait of its anchor (with UA this is exactly a Polya urn).
Question: are settled statistics self-averaging (same in every region) or random-limit (differ by region)?"""
import json, random, sys, statistics as st
sys.path.insert(0, '.')
from q5_growth import closure_link, measure

def grow_trait(protocol, g, a, k, form, n_final, seed, m=2, r=1, L=2):
    rng = random.Random(seed)
    adj = [set() for _ in range(n_final)]
    for (i, j) in [(0, 1), (1, 2), (0, 2)]:
        adj[i].add(j); adj[j].add(i)
    trait = [0] * n_final
    trait[0] = 1  # seed triangle: 1 of type A, 2 of type B
    n = 3; prev = 0; traj = []
    while n < n_final:
        u = n; n += 1
        if protocol == "UA":
            anc = rng.randrange(u)
        else:
            anc = prev
            for _ in range(L):
                anc = rng.choice(tuple(adj[anc]))
        prev = anc
        adj[u].add(anc); adj[anc].add(u)
        trait[u] = trait[anc]
        for _ in range(m):
            closure_link(adj, u, g, a, k, form, rng)
        for _ in range(r):
            closure_link(adj, rng.randrange(n), g, a, k, form, rng)
        if n in (500, 1000, 2000, 4000):
            traj.append(sum(trait[:n]) / n)
    res = measure(adj[:n], n, rng, nsrc=20, tmax=120)
    return dict(ell=res["ell"], clus=res["clustering"], s_mean=res["s_mean_edge"],
                maxdeg_frac=res["max_deg"] / n, mean_deg=res["mean_deg"], d_spec=res["d_spec"]["10-40"],
                traitA=traj)

settings = [("UA", 1.0, 0, 0, "none"), ("UA", 3.0, 0, 0, "none"), ("UA", 3.0, 10, 2, "orig"), ("WL", 3.0, 0, 0, "none")]
out = {}
for s in settings:
    key = "_".join(map(str, s))
    runs = [grow_trait(*s, n_final=4000, seed=100 + i) for i in range(8)]
    out[key] = runs
    def summ(f):
        v = [x[f] for x in runs]; return (round(st.mean(v), 4), round(st.stdev(v), 4), round(min(v), 4), round(max(v), 4))
    print(key)
    for f in ["ell", "clus", "s_mean", "maxdeg_frac", "d_spec"]:
        print("  ", f, "mean,sd,min,max =", summ(f))
    tA = [x["traitA"] for x in runs]
    print("   traitA at N=4000 per region:", [round(t[-1], 3) for t in tA])
    drift = [round(abs(t[-1] - t[-2]), 4) for t in tA]
    print("   |traitA(4000)-traitA(2000)|:", drift)
    sys.stdout.flush()
json.dump(out, open("twoseeds_results.json", "w"), indent=1)
