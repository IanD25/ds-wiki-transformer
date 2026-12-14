import json, numpy as np
res = json.load(open("grid_results.json"))
out = []
def agg(sel, label):
    R = [r for r in res if sel(r["params"])]
    if not R: return
    ell16 = np.array([r["snaps"][-1]["ell"] for r in R]); ell1 = np.array([r["snaps"][1]["ell"] for r in R])
    db = np.array([[np.nan if s["d_ball"] is None else s["d_ball"] for s in r["snaps"]] for r in R])
    ds = np.array([[np.nan if s["d_spec"]["10-40"] is None else s["d_spec"]["10-40"] for s in r["snaps"]] for r in R])
    C = np.array([r["snaps"][-1]["clustering"] for r in R]); sm = np.array([r["snaps"][-1]["s_max_edge"] for r in R])
    kd = np.array([r["snaps"][-1]["max_deg"] for r in R])
    out.append(f"{label}: n={len(R)} ell@1k {ell1.mean():.2f}±{ell1.std():.2f}  ell@16k {ell16.mean():.2f}±{ell16.std():.2f} "
               f"(ell/lnN@16k {np.mean(ell16/np.log(16000)):.2f}) | d_ball by N {np.round(np.nanmean(db,0),2).tolist()} "
               f"| d_spec10-40 by N {np.round(np.nanmean(ds,0),2).tolist()} (range@16k {np.nanmin(ds[:,-1]):.2f}-{np.nanmax(ds[:,-1]):.2f}) "
               f"| C {C.min():.2f}-{C.max():.2f} | smax {sm.min()}-{sm.max()} | maxdeg {kd.min()}-{kd.max()}")
for proto, L in [("UA",2),("WL",2),("WL",4)]:
    agg(lambda p: p["protocol"]==proto and p["L"]==L and p["m"]==2 and p["seed"]==0, f"{proto}L{L} all closure runs (seed0)")
    agg(lambda p: p["protocol"]==proto and p["L"]==L and p["m"]==0, f"{proto}L{L} tree baseline")
    for g in [0.0,0.5,1.0,2.0,3.0]:
        agg(lambda p: p["protocol"]==proto and p["L"]==L and p["m"]==2 and p["seed"]==0 and p["g"]==g, f"  {proto}L{L} gamma={g}")
    for f,k in [("none",0),("orig",2),("orig",6),("corr",2),("corr",6)]:
        agg(lambda p: p["protocol"]==proto and p["L"]==L and p["m"]==2 and p["seed"]==0 and p["form"]==f and p["k"]==k, f"  {proto}L{L} form={f} k={k}")
for proto in ["UA","WL"]:
    for g in [1.0,3.0]:
        agg(lambda p: p["protocol"]==proto and p["form"]=="corr" and p["k"]==2 and p["g"]==g and p["m"]==2, f"SEEDS {proto} corr k2 g{g} (3 seeds)")
    for m,r in [(1,0),(2,1),(4,2)]:
        agg(lambda p: p["protocol"]==proto and p["form"]=="corr" and p["k"]==2 and p["g"]==1.0 and p["m"]==m and p["r"]==r and p["seed"]==0, f"MR {proto} m={m} r={r}")
# defect check: orig vs corr smax at gamma>=2
open("aggregate.txt","w").write("\n".join(out)+"\n"); print("\n".join(out))
