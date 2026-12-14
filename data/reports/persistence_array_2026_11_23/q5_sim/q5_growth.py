"""Q5 toy: graph growth by local copying (triadic closure) with the owner's crowding rule.

Rule weights for linking u-v, s = number of shared neighbours:
  orig: (s+1)^g / (1 + a*max(0, s-k))
  corr: (s+1)^g * exp(-a*max(0, s-k))
Protocols:
  UA: newborn links to a uniformly random anchor, then m rule-weighted links to distance-2 nodes;
      plus r closure events (random existing node x links to a distance-2 node by the rule).
  WL: same, but the anchor is the end of an L-step random walk from the previous anchor.
Measures at snapshots: mean distance, ball growth N(r), spectral dimension from lazy-walk
return probability, clustering, max shared neighbours over edges, max degree.
Pure python + numpy (no networkx, to keep imports light).
"""
import json, math, random, sys, time
from collections import deque
import numpy as np


def weight(s, g, a, k, form):
    if form == "orig":
        return (s + 1) ** g / (1.0 + a * max(0, s - k))
    if form == "corr":
        return (s + 1) ** g * math.exp(-a * max(0, s - k))
    return (s + 1) ** g  # 'none'


def closure_link(adj, x, g, a, k, form, rng):
    """x links to a distance-2 node chosen with prob ∝ weight(shared neighbours)."""
    ax = adj[x]
    cnt = {}
    for y in ax:
        for z in adj[y]:
            if z != x and z not in ax:
                cnt[z] = cnt.get(z, 0) + 1
    if not cnt:
        return False
    cands = list(cnt.keys())
    w = [weight(cnt[z], g, a, k, form) for z in cands]
    tot = sum(w)
    r = rng.random() * tot
    acc = 0.0
    for z, wz in zip(cands, w):
        acc += wz
        if acc >= r:
            break
    adj[x].add(z); adj[z].add(x)
    return True


def bfs_dist(adj, src, n):
    dist = [-1] * n
    dist[src] = 0
    q = deque([src])
    while q:
        v = q.popleft()
        dv = dist[v] + 1
        for w in adj[v]:
            if dist[w] < 0:
                dist[w] = dv
                q.append(w)
    return dist


def measure(adj, n, rng, nsrc=40, tmax=120):
    srcs = rng.sample(range(n), min(nsrc, n))
    # distances and ball growth
    maxr = 0
    hist_all = []
    dsum = 0.0; dcount = 0
    for s in srcs:
        d = bfs_dist(adj, s, n)
        d = np.array(d)
        d = d[d >= 0]
        dsum += d.sum(); dcount += len(d) - 1
        h = np.bincount(d)
        hist_all.append(h)
        maxr = max(maxr, len(h))
    H = np.zeros(maxr)
    for h in hist_all:
        H[:len(h)] += h
    H /= len(srcs)
    Nr = np.cumsum(H)  # mean ball volume N(r)
    ell = dsum / max(dcount, 1)
    # ball-growth slope over r in [2, r*] where N(r*) <= n/10
    rs = np.arange(len(Nr))
    sel = (rs >= 2) & (Nr <= n / 10.0)
    d_ball = None
    if sel.sum() >= 2:
        d_ball = float(np.polyfit(np.log(rs[sel]), np.log(Nr[sel]), 1)[0])
    # spectral dimension: lazy walk return probability, exact propagation
    deg = np.array([len(adj[i]) for i in range(n)], dtype=float)
    rows = []; cols = []
    for i in range(n):
        for j in adj[i]:
            rows.append(i); cols.append(j)
    rows = np.array(rows); cols = np.array(cols)
    E2 = deg.sum()
    nsp = min(20, n)
    sp_src = srcs[:nsp]
    P = np.zeros((n, nsp))
    for c, s in enumerate(sp_src):
        P[s, c] = 1.0
    ret = np.zeros(tmax + 1)
    ret[0] = 1.0
    pi_src = np.array([deg[s] / E2 for s in sp_src])
    for t in range(1, tmax + 1):
        # lazy step: p' = p/2 + (1/2) sum_j p_j / deg_j over neighbours
        flow = P[cols] / deg[cols][:, None]
        newP = 0.5 * P
        np.add.at(newP, rows, 0.5 * flow)
        P = newP
        ret[t] = np.mean([P[s, c] - pi_src[c] for c, s in enumerate(sp_src)])
    ds = {}
    for (t1, t2) in [(4, 16), (10, 40), (30, 120)]:
        a1, a2 = ret[t1], ret[t2]
        ds[f"{t1}-{t2}"] = (float(-2 * (math.log(a2) - math.log(a1)) / (math.log(t2) - math.log(t1)))
                            if a1 > 0 and a2 > 0 else None)
    # clustering (sampled) and shared-neighbour stats over edges
    clus = []
    for v in rng.sample(range(n), min(400, n)):
        nb = list(adj[v]); kv = len(nb)
        if kv < 2:
            clus.append(0.0); continue
        links = sum(1 for i in range(kv) for j in range(i + 1, kv) if nb[j] in adj[nb[i]])
        clus.append(2.0 * links / (kv * (kv - 1)))
    smax = 0; ssum = 0; ecount = 0
    for v in rng.sample(range(n), min(400, n)):
        for w in adj[v]:
            sh = len(adj[v] & adj[w]); smax = max(smax, sh); ssum += sh; ecount += 1
    return dict(N=n, E=int(E2 // 2), mean_deg=float(E2 / n), max_deg=int(deg.max()), ell=float(ell),
                diam_est=int(maxr - 1), d_ball=d_ball, d_spec=ds, clustering=float(np.mean(clus)),
                s_mean_edge=ssum / max(ecount, 1), s_max_edge=int(smax),
                Nr=[float(x) for x in Nr[:30]])


def grow(protocol, g, a, k, form, m=2, r=1, L=2, snaps=(500, 1000, 2000, 4000, 8000), seed=0):
    rng = random.Random(seed)
    nmax = max(snaps)
    adj = [set() for _ in range(nmax)]
    # seed: triangle
    for (i, j) in [(0, 1), (1, 2), (0, 2)]:
        adj[i].add(j); adj[j].add(i)
    n = 3
    prev_anchor = 0
    out = []
    while n < nmax:
        u = n; n += 1
        if protocol == "UA":
            anc = rng.randrange(u)
        else:  # WL: L-step random walk from previous anchor
            anc = prev_anchor
            for _ in range(L):
                anc = rng.choice(tuple(adj[anc]))
        prev_anchor = anc
        adj[u].add(anc); adj[anc].add(u)
        for _ in range(m):
            closure_link(adj, u, g, a, k, form, rng)
        for _ in range(r):
            x = rng.randrange(n)
            closure_link(adj, x, g, a, k, form, rng)
        if n in snaps:
            res = measure(adj[:n], n, rng)
            out.append(res)
    return out


def lattice(dim, side):
    n = side ** dim
    adj = [set() for _ in range(n)]
    for idx in range(n):
        c = np.unravel_index(idx, (side,) * dim)
        for ax in range(dim):
            cc = list(c); cc[ax] = (cc[ax] + 1) % side
            j = int(np.ravel_multi_index(cc, (side,) * dim))
            adj[idx].add(j); adj[j].add(idx)
    return adj, n


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "calib":
        rng = random.Random(1)
        res = {}
        for dim, side in [(1, 4000), (2, 64), (3, 20)]:
            adj, n = lattice(dim, side)
            res[f"torus_d{dim}"] = measure(adj, n, rng)
        json.dump(res, open("calib.json", "w"), indent=1)
        for kk, v in res.items():
            print(kk, "ell", round(v["ell"], 2), "d_ball", v["d_ball"], "d_spec", v["d_spec"])
    elif mode == "one":
        t0 = time.time()
        out = grow(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
        for o in out:
            print(o["N"], round(o["ell"], 2), o["d_ball"], o["d_spec"], round(o["clustering"], 3), o["s_max_edge"], o["max_deg"])
        print("time", time.time() - t0)
