"""Correctness checks for lqg_dim.py (no test or calibration gamma is used)."""
import math
import numpy as np
from collections import deque
import lqg_dim as q


def brute_pairs(mins):
    n = len(mins); out = set()
    for i in range(n):
        for j in range(i + 1, n):
            between = mins[i + 1:j]
            if max(mins[i], mins[j]) <= (between.min() if len(between) else np.inf):
                out.add((i, j))
    return out


def test_stack_edges():
    rng = np.random.default_rng(1)
    for _ in range(50):
        mins = rng.standard_normal(rng.integers(2, 120))
        ei = np.empty(4 * len(mins), np.int64); ej = np.empty_like(ei)
        e = q.stack_edges(mins, ei, ej, 0)
        got = set(zip(ei[:e].tolist(), ej[:e].tolist()))
        assert got == brute_pairs(mins), "stack edges differ from brute force"
        assert len(got) == e, "duplicate pair from stack"
        assert all((i, i + 1) in got for i in range(len(mins) - 1))
    print("stack_edges: OK (50 random sequences vs brute force)")


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def test_cell_min_law():
    # BM from 0 over unit time: P(min <= -y) = 2*Phi(-y). Each cell's min, measured
    # relative to the cell's starting value, must follow this law for any m.
    # one cell started at 0, many repetitions, for several substep counts m
    for m in (1, 8, 32):
        rng = np.random.Generator(np.random.PCG64(11))
        reps = 100000
        vals = np.array([q.cell_minima(1, m, 0.3, rng)[0][0] for _ in range(reps)])
        for y in (0.25, 0.75, 1.5):
            emp = np.mean(vals <= -y)
            th = 2 * phi(-y)
            se = math.sqrt(th * (1 - th) / reps)
            assert abs(emp - th) < 4 * se, f"m={m} y={y}: {emp} vs {th}"
    print("cell minimum law: OK (m = 1, 8, 32 vs reflection principle)")


def full_bfs(indptr, idx, root):
    n = len(indptr) - 1
    d = -np.ones(n, np.int64); d[root] = 0
    dq = deque([root])
    while dq:
        v = dq.popleft()
        for p in range(indptr[v], indptr[v + 1]):
            w = idx[p]
            if d[w] < 0:
                d[w] = d[v] + 1; dq.append(w)
    return d


def test_exactness():
    for gamma in (0.1, 1.8):           # neither is a test or calibration value
        rng = np.random.Generator(np.random.PCG64(3))
        N = 1 << 15
        mL, mR = q.cell_minima(N, 8, q.rho_of(gamma), rng)
        ip_big, ix_big, _ = q.build_from_minima(mL, mR)[:3]
        lo, hi = N // 4, 3 * N // 4
        ip, ix, bm = q.build_from_minima(mL[lo:hi].copy(), mR[lo:hi].copy())[:3]
        n = hi - lo
        dist = -np.ones(n, np.int64); queue = np.empty(n, np.int64)
        checked = 0
        for r0 in q.roots_for(n, 8):
            V, rc = q.ball_profile(ip, ix, bm, r0, 1 << 16, dist, queue)
            d = full_bfs(ip_big, ix_big, r0 + lo)
            for r in range(rc):
                assert V[r] == np.sum((d >= 0) & (d <= r)), f"gamma={gamma} root={r0} r={r}"
                checked += 1
        print(f"exactness gamma={gamma}: OK ({checked} radii matched the 2x larger window)")


def test_cyclic_and_bridge():
    rng = np.random.default_rng(2)
    for _ in range(40):
        n = int(rng.integers(3, 60)); x = rng.standard_normal(n)
        br = set()
        for i in range(n):
            for j in range(i + 1, n):
                M = max(x[i], x[j]); a1 = x[i + 1:j]; a2 = np.concatenate([x[j + 1:], x[:i]])
                if (len(a1) == 0 or a1.min() >= M) or (len(a2) == 0 or a2.min() >= M):
                    br.add((i, j))
        ei = np.empty(4 * n + 4, np.int32); ej = np.empty_like(ei)
        e = q.cyclic_edges(x, ei, ej, 0)
        got = {(min(a, b), max(a, b)) for a, b in zip(ei[:e].tolist(), ej[:e].tolist())}
        assert got == br, "cyclic visibility differs from brute force"
    print("cyclic visibility: OK (40 random cycles vs brute force)")
    # bridge cell minima: one cell of a unit bridge from 0 to 0 -> P(min <= -y) = exp(-2 y^2)
    for m in (1, 8):
        vals = np.array([q.cell_minima_bridge(1, m, 0.3, seed=s)[0][0] for s in range(40000)])
        for y in (0.25, 0.5, 1.0):
            emp = np.mean(vals <= -y); th = math.exp(-2 * y * y)
            se = math.sqrt(th * (1 - th) / len(vals))
            assert abs(emp - th) < 4 * se, f"bridge m={m} y={y}: {emp} vs {th}"
    print("bridge minimum law: OK (m = 1, 8 vs exp(-2y^2))")


if __name__ == "__main__":
    test_stack_edges()
    test_cell_min_law()
    test_exactness()
    test_cyclic_and_bridge()
