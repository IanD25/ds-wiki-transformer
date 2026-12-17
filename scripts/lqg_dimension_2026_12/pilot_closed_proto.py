import sys, time; sys.path.insert(0, "scripts/lqg_dimension_2026_12")
import numpy as np, lqg_dim as q
# 1. cyclic visibility vs brute force
rng=np.random.default_rng(2)
for _ in range(40):
    n=int(rng.integers(3,60)); x=rng.standard_normal(n)
    br=set()
    for i in range(n):
        for j in range(i+1,n):
            M=max(x[i],x[j]); a1=x[i+1:j]; a2=np.concatenate([x[j+1:],x[:i]])
            if (len(a1)==0 or a1.min()>=M) or (len(a2)==0 or a2.min()>=M): br.add((i,j))
    ei=np.empty(4*n+4,np.int64); ej=np.empty_like(ei); e=q.cyclic_edges(x,ei,ej,0)
    got={(min(a,b),max(a,b)) for a,b in zip(ei[:e].tolist(),ej[:e].tolist())}
    assert got==br, (n, got^br)
print("cyclic visibility: OK (40 random cycles vs brute force)")
# 2/3. local law + growth, pilot gammas only
for g in (0.1,1.8):
    for n in (1<<18,1<<20):
        t=time.time(); mL,mR=q.cell_minima_bridge(n,32,q.rho_of(g),seed=9); t1=time.time()
        ip,ix=q.build_closed(mL,mR); t2=time.time()
        dist=-np.ones(n,np.int64); queue=np.empty(n,np.int64)
        prof=[q.full_ball_profile(ip,ix,r0,dist,queue) for r0 in q.roots_for(n,8)]
        t3=time.time()
        R=min(len(p) for p in prof)
        f=np.array([np.mean([np.log(p[r]) for p in prof]) for r in range(R)])
        rs=[4,8,16,32,64,128,256]
        sl=[round((f[2*r]-f[r])/np.log(2),2) for r in rs if 2*r<R]
        print(f"g={g} n=2^{int(np.log2(n))}: minima {t1-t:.1f}s graph {t2-t1:.1f}s bfs8 {t3-t:.1f}s ecc~{R} "
              f"slopes r->2r at r={rs[:len(sl)]}: {sl}")
