import sys; sys.path.insert(0, "scripts/lqg_dimension_2026_12")
import numpy as np, lqg_dim as q
from collections import deque
def full_bfs(ip, ix, root):
    n=len(ip)-1; d=-np.ones(n,np.int64); d[root]=0; dq=deque([root])
    while dq:
        v=dq.popleft()
        for p in range(ip[v],ip[v+1]):
            w=ix[p]
            if d[w]<0: d[w]=d[v]+1; dq.append(w)
    return d
for g in (0.1,1.8):
    n=1<<18; rng=np.random.Generator(np.random.PCG64(5))
    ip,ix,bm,_=q.build_from_minima(*q.cell_minima(n,32,q.rho_of(g),rng))
    root=n//2; d=full_bfs(ip,ix,root)
    bd=d[bm]
    print(f"g={g}: dist to nearest boundary {bd.min()}, median dist to boundary cells {int(np.median(bd))}, "
          f"median dist to all cells {int(np.median(d))}, max {d.max()}, #boundary {bm.sum()}")
