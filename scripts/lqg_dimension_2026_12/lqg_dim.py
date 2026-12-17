"""Whole-plane mated-CRT map: ball growth from typical points (LQG dimension test).

Pre-registration: docs/experiments/LQG_DIMENSION_TEST_2026_12_16.md

Construction (Gwynne-Miller-Sheffield arXiv:1705.11161, eqs. 1.1-1.3):
  (L, R) two-sided Brownian motion, Var = |t|, Corr = -cos(pi gamma^2 / 4).
  Cell i = [i-1, i]. Cells i < j adjacent via L iff
      max(mL_i, mL_j) <= min_{i<k<j} mL_k     (mL_k = min of L on cell k),
  same for R; graph = union.
Cell minima: m substeps per cell; each substep's minimum is drawn exactly from the
Brownian-bridge minimum law per coordinate, given the substep endpoints.

Exactness: a cell can have an edge leaving the window only if it is a running-minimum
record (of L or R) seen from one end of the window (GMS eq. 1.3). Balls from a root are
exact for r < r_c = graph distance from the root to the nearest such cell.
"""
import math
import numpy as np
from numba import njit


def rho_of(gamma):
    return -math.cos(math.pi * gamma * gamma / 4.0)


def cell_minima(n, m, rho, rng, chunk_cells=1 << 17):
    """Return (mL, mR), each float64 of length n: minima of L and R on each unit cell."""
    dt = 1.0 / m
    sdt = math.sqrt(dt)
    s2 = math.sqrt(max(0.0, 1.0 - rho * rho))
    mL = np.empty(n)
    mR = np.empty(n)
    carryL = 0.0
    carryR = 0.0
    for start in range(0, n, chunk_cells):
        c = min(chunk_cells, n - start)
        k = c * m
        z = rng.standard_normal((2, k))
        dL = sdt * z[0]
        dR = sdt * (rho * z[0] + s2 * z[1])
        bL = carryL + np.cumsum(dL)
        bR = carryR + np.cumsum(dR)
        aL = np.empty(k); aL[0] = carryL; aL[1:] = bL[:-1]
        aR = np.empty(k); aR[0] = carryR; aR[1:] = bR[:-1]
        u = rng.random((2, k))
        # bridge minimum: y = ((a+b) - sqrt((a-b)^2 - 2 dt ln U)) / 2
        yL = 0.5 * ((aL + bL) - np.sqrt((aL - bL) ** 2 - 2.0 * dt * np.log(u[0])))
        yR = 0.5 * ((aR + bR) - np.sqrt((aR - bR) ** 2 - 2.0 * dt * np.log(u[1])))
        mL[start:start + c] = yL.reshape(c, m).min(axis=1)
        mR[start:start + c] = yR.reshape(c, m).min(axis=1)
        carryL = bL[-1]
        carryR = bR[-1]
    return mL, mR


@njit(cache=True)
def stack_edges(mins, out_i, out_j, offset):
    """Append all visible pairs (i<j, max(m_i,m_j) <= min between) to out arrays.
    Returns new offset. At most 2n-1 pairs."""
    n = mins.shape[0]
    stack = np.empty(n, dtype=np.int64)
    top = 0
    e = offset
    for j in range(n):
        mj = mins[j]
        while top > 0 and mins[stack[top - 1]] > mj:
            out_i[e] = stack[top - 1]; out_j[e] = j; e += 1
            top -= 1
        if top > 0:
            out_i[e] = stack[top - 1]; out_j[e] = j; e += 1
        stack[top] = j
        top += 1
    return e


@njit(cache=True)
def build_csr(n, ei, ej, ne):
    deg = np.zeros(n + 1, dtype=np.int64)
    for k in range(ne):
        deg[ei[k] + 1] += 1
        deg[ej[k] + 1] += 1
    for v in range(n):
        deg[v + 1] += deg[v]
    indptr = deg.copy()
    fill = deg[:-1].copy()
    idx = np.empty(2 * ne, dtype=np.int32)
    for k in range(ne):
        a = ei[k]; b = ej[k]
        idx[fill[a]] = b; fill[a] += 1
        idx[fill[b]] = a; fill[b] += 1
    return indptr, idx


@njit(cache=True)
def boundary_mask(mL, mR):
    """True for cells that could have an edge leaving the window: running-minimum
    records of L or R from the right end (<= all later cells) or the left end."""
    n = mL.shape[0]
    b = np.zeros(n, dtype=np.bool_)
    for mins in (mL, mR):
        cur = np.inf
        for i in range(n - 1, -1, -1):          # record from the right
            if mins[i] <= cur:
                b[i] = True
                cur = mins[i]
        cur = np.inf
        for i in range(n):                      # record from the left
            if mins[i] <= cur:
                b[i] = True
                cur = mins[i]
    return b


@njit(cache=True)
def ball_profile(indptr, idx, bmask, root, rcap, dist, queue):
    """BFS from root. Returns (V, r_c): V[r] = |B_r| for r < r_c (exact radii),
    r_c = distance to the nearest boundary cell (or rcap if not reached by rcap).
    dist must be filled with -1 on entry; it is reset before returning."""
    V = np.zeros(rcap + 1, dtype=np.int64)
    head = 0
    tail = 0
    queue[tail] = root; tail += 1
    dist[root] = 0
    rc = rcap
    if bmask[root]:
        rc = 0
    count = 0
    cur_r = 0
    while head < tail:
        v = queue[head]; head += 1
        dv = dist[v]
        if dv >= rc:
            break
        if dv > cur_r:
            V[cur_r] = count
            cur_r = dv
        count += 1
        for p in range(indptr[v], indptr[v + 1]):
            w = idx[p]
            if dist[w] < 0:
                dist[w] = dv + 1
                if bmask[w] and dv + 1 < rc:
                    rc = dv + 1
                queue[tail] = w; tail += 1
    if cur_r < rc:
        V[cur_r] = count
    for k in range(tail):
        dist[queue[k]] = -1
    return V[:rc], rc


def build_window(n, m, gamma, rng):
    mL, mR = cell_minima(n, m, rho_of(gamma), rng)
    return build_from_minima(mL, mR)


def build_from_minima(mL, mR):
    n = mL.shape[0]
    ne_max = 4 * n
    ei = np.empty(ne_max, dtype=np.int64)
    ej = np.empty(ne_max, dtype=np.int64)
    e = stack_edges(mL, ei, ej, 0)
    e = stack_edges(mR, ei, ej, e)
    indptr, idx = build_csr(n, ei, ej, e)
    bmask = boundary_mask(mL, mR)
    return indptr, idx, bmask, (mL, mR)


def roots_for(n, k=8):
    """k roots evenly spaced over the central half of the window."""
    return [int(n // 4 + (i + 0.5) * (n // 2) / k) for i in range(k)]


def window_profiles(n, m, gamma, seed, k_roots=8, rcap=1 << 20):
    rng = np.random.Generator(np.random.PCG64(seed))
    indptr, idx, bmask, _ = build_window(n, m, gamma, rng)
    dist = -np.ones(n, dtype=np.int64)
    queue = np.empty(n, dtype=np.int64)
    out = []
    for r0 in roots_for(n, k_roots):
        V, rc = ball_profile(indptr, idx, bmask, r0, rcap, dist, queue)
        out.append((V, rc))
    return out


# ---------------------------------------------------------------------------
# Closed-surface variant (added after the timing pilot, before any freeze):
# a correlated 2D Brownian *bridge* on a cycle of n cells, with cyclic visibility
# for each coordinate. No boundary, so every ball is exact.

def cell_minima_bridge(n, m, rho, seed, chunk_cells=1 << 17):
    """Cell minima of a correlated 2D Brownian bridge of duration n (returns to 0).
    Two passes over the same random stream: pass 1 gets the endpoint B_n, pass 2
    applies the exact linear correction t/n * B_n to every substep endpoint. The
    bridge-minimum law on each substep does not depend on drift, so it stays exact."""
    dt = 1.0 / m
    sdt = math.sqrt(dt)
    s2 = math.sqrt(max(0.0, 1.0 - rho * rho))

    def chunks():
        rng = np.random.Generator(np.random.PCG64(seed))
        for start in range(0, n, chunk_cells):
            c = min(chunk_cells, n - start)
            z = rng.standard_normal((2, c * m))
            u = rng.random((2, c * m))
            yield start, c, z, u

    endL = 0.0; endR = 0.0
    for _, _, z, _ in chunks():
        endL += sdt * z[0].sum()
        endR += sdt * (rho * z[0].sum() + s2 * z[1].sum())
    mL = np.empty(n); mR = np.empty(n)
    carryL = 0.0; carryR = 0.0; t0 = 0.0
    for start, c, z, u in chunks():
        k = c * m
        bL = carryL + np.cumsum(sdt * z[0])
        bR = carryR + np.cumsum(sdt * (rho * z[0] + s2 * z[1]))
        t_end = t0 + dt * np.arange(1, k + 1)
        BL = bL - (t_end / n) * endL          # bridge values at substep ends
        BR = bR - (t_end / n) * endR
        aL = np.empty(k); aR = np.empty(k)
        aL[0] = carryL - (t0 / n) * endL; aL[1:] = BL[:-1]
        aR[0] = carryR - (t0 / n) * endR; aR[1:] = BR[:-1]
        yL = 0.5 * ((aL + BL) - np.sqrt((aL - BL) ** 2 - 2.0 * dt * np.log(u[0])))
        yR = 0.5 * ((aR + BR) - np.sqrt((aR - BR) ** 2 - 2.0 * dt * np.log(u[1])))
        mL[start:start + c] = yL.reshape(c, m).min(axis=1)
        mR[start:start + c] = yR.reshape(c, m).min(axis=1)
        carryL = bL[-1]; carryR = bR[-1]; t0 = t_end[-1]
    return mL, mR


def cyclic_edges(mins, ei, ej, offset):
    """Visible pairs on a cycle: rotate to start at the global minimum, append that
    minimum again at the end (index n == 0), run the linear stack, map back."""
    n = mins.shape[0]
    s = int(np.argmin(mins))
    rot = np.concatenate([mins[s:], mins[:s], mins[s:s + 1]])
    e = stack_edges(rot, ei, ej, offset)
    for arr in (ei, ej):
        seg = arr[offset:e]
        seg %= n                     # index n -> 0
        seg += s
        seg %= n
    # drop self-pairs created by the wrap (0, n) and keep i != j
    keep = ei[offset:e] != ej[offset:e]
    k = int(keep.sum())
    ei[offset:offset + k] = ei[offset:e][keep]
    ej[offset:offset + k] = ej[offset:e][keep]
    return offset + k


def build_closed(mL, mR):
    n = mL.shape[0]
    ei = np.empty(4 * n + 4, dtype=np.int32)   # n < 2**31
    ej = np.empty(4 * n + 4, dtype=np.int32)
    e = cyclic_edges(mL, ei, ej, 0)
    e = cyclic_edges(mR, ei, ej, e)
    return build_csr(n, ei, ej, e)


@njit(cache=True)
def full_ball_profile(indptr, idx, root, dist, queue):
    """Exact ball volumes V[r] = |B_r(root)| for r = 0 .. eccentricity."""
    head = 0; tail = 0
    queue[tail] = root; tail += 1
    dist[root] = 0
    maxd = 0
    while head < tail:
        v = queue[head]; head += 1
        dv = dist[v]
        if dv > maxd:
            maxd = dv
        for p in range(indptr[v], indptr[v + 1]):
            w = idx[p]
            if dist[w] < 0:
                dist[w] = dv + 1
                queue[tail] = w; tail += 1
    V = np.zeros(maxd + 1, dtype=np.int64)
    for k in range(tail):
        V[dist[queue[k]]] += 1
    for r in range(1, maxd + 1):
        V[r] += V[r - 1]
    for k in range(tail):
        dist[queue[k]] = -1
    return V
