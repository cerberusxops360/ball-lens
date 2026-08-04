#!/usr/bin/env python3
"""Verification for papers/WINDING-IDENTIFIABILITY.md (requires numpy).

Four independent checks, each stating its search class:
  A. FAITHFUL-CLASS CERTIFICATES (complete): exhaustive enumeration of
     all per-level-injective valid embeddings on the 30-substrate grid;
     expects exactly the pair {w, -w} on every substrate.
  B. RELAXED-CLASS WITNESSES (existence): constructs, on each of the 18
     heavy-dilution substrates, an assignment satisfying every edge
     constraint, preserving angular winding +1, and shifting some cycle
     winding by a nonzero integer; re-verifies edge by edge; reports the
     per-level collision count (always positive: witnesses are never
     faithful).
  C. FOLDS (complete): enumerates step-bounded bijections of Z_N and
     confirms degree-0 folds exist with the stated exact counts.
  D. N-RECOVERABILITY REMARK: max depth-level occupancy equals N on all
     30 grid substrates.
Exit code 0 iff every check passes.
"""
import random, sys, time
from collections import defaultdict, deque
import numpy as np

# ---------- substrate ----------

def build_cylinder(N, T, p_keep, rng):
    def vid(i, t): return (i % N) * (T + 1) + t
    edges = []
    for t in range(T):
        for i in range(N):
            for di in (0, 1, -1):
                if rng.random() <= p_keep:
                    edges.append((vid(i, t), vid(i + di, t + 1)))
    comp = {vid(0, 0)}
    und = defaultdict(list)
    for (u, v) in edges:
        und[u].append(v); und[v].append(u)
    q = deque([vid(0, 0)])
    while q:
        x = q.popleft()
        for y in und[x]:
            if y not in comp:
                comp.add(y); q.append(y)
    edges = [e for e in edges if e[0] in comp and e[1] in comp]
    return comp, edges

def decode(v, N, T): return v // (T + 1), v % (T + 1)

def labeled_disp(u, v, N, T):
    iu, _ = decode(u, N, T); iv, _ = decode(v, N, T)
    di = (iv - iu) % N
    return di - N if di > N // 2 else di

def und_adj(edges):
    adj = defaultdict(list)
    for k, (u, v) in enumerate(edges):
        adj[u].append((v, k, +1)); adj[v].append((u, k, -1))
    return adj

def spanning_tree_fundamentals(comp, edges):
    adj = und_adj(edges)
    root = min(comp)
    par = {root: None}
    q = deque([root]); tree = set()
    while q:
        x = q.popleft()
        for (y, k, sg) in adj[x]:
            if y not in par:
                par[y] = (x, k, sg); tree.add(k); q.append(y)
    def p2r(v):
        ev = {}
        while par[v] is not None:
            (p, k, sg) = par[v]
            ev[k] = ev.get(k, 0) + sg
            v = p
        return ev
    funds, nontree = [], []
    for k, (u, v) in enumerate(edges):
        if k in tree: continue
        ev = {k: 1}
        for kk, ss in p2r(u).items(): ev[kk] = ev.get(kk, 0) + ss
        for kk, ss in p2r(v).items(): ev[kk] = ev.get(kk, 0) - ss
        funds.append({a: b for a, b in ev.items() if b != 0})
        nontree.append(k)
    return funds, nontree

def labeled_w(funds, edges, N, T):
    out = []
    for f in funds:
        s1 = sum(s * labeled_disp(edges[k][0], edges[k][1], N, T)
                 for k, s in f.items())
        assert s1 % N == 0
        out.append(s1 // N)
    return tuple(out)

# ---------- A: faithful-class exhaustive certificate ----------

def certify(N, T, p, seed, node_budget=50_000_000):
    rng = random.Random(seed)
    comp, edges = build_cylinder(N, T, p, rng)
    in_of = defaultdict(list); out_of = defaultdict(list)
    for (u, v) in edges:
        in_of[v].append(u); out_of[u].append(v)
    adj = und_adj(edges)
    root = min(comp)
    seq = [root]; seen = {root}
    q = deque([root])
    while q:
        x = q.popleft()
        for (y, k, sg) in adj[x]:
            if y not in seen:
                seen.add(y); seq.append(y); q.append(y)
    lev = {v: decode(v, N, T)[1] for v in comp}
    funds, _ = spanning_tree_fundamentals(comp, edges)
    w1 = labeled_w(funds, edges, N, T)
    a2 = {}; used = defaultdict(int)
    sigs = set(); state = dict(nodes=0)
    def dfs(idx):
        if state["nodes"] > node_budget: raise TimeoutError
        if idx == len(seq):
            sig = []
            for f in funds:
                tot = 0
                for k, sg in f.items():
                    (u, v) = edges[k]
                    d = (a2[v] - a2[u]) % N
                    if d > N // 2: d -= N
                    tot += sg * d
                sig.append(tot // N)
            sigs.add(tuple(sig))
            return
        v = seq[idx]
        if v == root:
            dom = [0]
        else:
            dom = None
            for u in in_of[v]:
                if u in a2:
                    s = {(a2[u] - 1) % N, a2[u], (a2[u] + 1) % N}
                    dom = s if dom is None else (dom & s)
                    if not dom: return
            for w in out_of[v]:
                if w in a2:
                    s = {(a2[w] - 1) % N, a2[w], (a2[w] + 1) % N}
                    dom = s if dom is None else (dom & s)
                    if not dom: return
            dom = sorted(dom) if dom is not None else list(range(N))
        t = lev[v]
        for pos in dom:
            b = 1 << pos
            if used[t] & b: continue
            state["nodes"] += 1
            a2[v] = pos; used[t] |= b
            dfs(idx + 1)
            del a2[v]; used[t] &= ~b
    sys.setrecursionlimit(20000)
    dfs(0)
    other = [s for s in sigs
             if s != w1 and s != tuple(-x for x in w1)]
    return (not other) and (len(sigs) == 2), len(sigs), state["nodes"]

# ---------- B: relaxed-class witness ----------

def winding_cycle_cover(comp, edges, N, T, maxlen=None):
    """Shortest winding cycle via BFS in the angular Z-cover."""
    if maxlen is None: maxlen = 2 * N - 1
    adj = und_adj(edges)
    best = None
    for s in sorted(comp):
        start = (s, 0)
        prev = {start: (None, None, None, 0)}
        q = deque([start])
        while q:
            node = q.popleft()
            (pn, _, _, dcur) = prev[node]
            if dcur >= maxlen: continue
            (cur, lift) = node
            for (nb, k, sg) in adj[cur]:
                d = labeled_disp(edges[k][0], edges[k][1], N, T) * sg
                nl = lift + d
                if abs(nl) > 2 * N: continue
                nn = (nb, nl)
                if nn not in prev:
                    prev[nn] = (node, k, sg, dcur + 1)
                    if nb == s and abs(nl) == N:
                        L = dcur + 1
                        if best is None or L < best[0]:
                            ev = {}
                            x = nn
                            while prev[x][0] is not None:
                                (px, kk, ss, _) = prev[x]
                                ev[kk] = ev.get(kk, 0) + ss
                                x = px
                            best = (L, {a: b for a, b in ev.items() if b})
                    else:
                        q.append(nn)
        if best is not None and best[0] <= N:
            break
    return best[1]


def bf_feasible(comp, edges, lo, hi):
    verts = list(comp)
    arcs = []
    for k, (u, v) in enumerate(edges):
        arcs.append((u, v, hi[k]))
        arcs.append((v, u, -lo[k]))
    dist = {v: 0 for v in verts}
    for _ in range(len(verts)):
        changed = False
        for (a, b, w) in arcs:
            if dist[a] + w < dist[b]:
                dist[b] = dist[a] + w; changed = True
        if not changed: break
    else:
        for (a, b, w) in arcs:
            if dist[a] + w < dist[b]:
                return None
    return dist

def witness(N, T, p, seed):
    rng = random.Random(seed)
    comp, edges = build_cylinder(N, T, p, rng)
    E = len(edges)
    d1 = np.array([labeled_disp(u, v, N, T) for (u, v) in edges],
                  dtype=np.int64)
    funds, nontree = spanning_tree_fundamentals(comp, edges)
    R = len(funds)
    nti = {k: j for j, k in enumerate(nontree)}
    # short cycles (length <= 6) via undirected path pairs of lengths
    # 2 and 3, coordinates on nontree edges
    adj = und_adj(edges)
    rows = []
    for ell in (2, 3):
        groups = defaultdict(list)
        for a in comp:
            stack = [(a, (a,), ())]
            while stack:
                cur, path, ep = stack.pop()
                if len(ep) == ell:
                    if a < cur: groups[(a, cur)].append(ep)
                    continue
                for (nb, k, sg) in adj[cur]:
                    if nb not in path:
                        stack.append((nb, path + (nb,), ep + ((k, sg),)))
        for (_, plist) in groups.items():
            if len(plist) < 2: continue
            base = plist[0]
            bc = np.zeros(R, dtype=np.int64)
            for (k, s) in base:
                j = nti.get(k)
                if j is not None: bc[j] += s
            for other in plist[1:]:
                c = -bc.copy()
                for (k, s) in other:
                    j = nti.get(k)
                    if j is not None: c[j] += s
                if c.any(): rows.append(c)
    Ms = np.array(rows, dtype=np.int64) if rows else np.zeros((1, R),
                                                              dtype=np.int64)
    w1 = np.array(labeled_w(funds, edges, N, T), dtype=np.int64)
    # angular guard: coordinates of a shortest winding cycle, found by
    # BFS in the angular cover (labels legitimate here: witnesses are
    # exhibits, not reconstructions)
    gev = winding_cycle_cover(comp, edges, N, T)
    gcoord = np.zeros(R, dtype=np.int64)
    for k, s in gev.items():
        j = nti.get(k)
        if j is not None: gcoord[j] = s
    A = np.vstack([Ms.astype(float), gcoord.astype(float)[None, :]])
    U, sv, Vt = np.linalg.svd(A)
    null = Vt[(sv > 1e-8).sum():]
    cands = []
    col_used = np.any(Ms != 0, axis=0)
    for j in range(R):
        if not col_used[j] and gcoord[j] == 0:
            m = np.zeros(R, dtype=np.int64); m[j] = 1
            cands.append(m)
    for row in null[:10]:
        r = row / max(abs(row).max(), 1e-12)
        for mult in (1, 2, 3, 4, 6, 8, 12, 24):
            m = np.rint(r * mult).astype(np.int64)
            if m.any() and (Ms @ m == 0).all() and (gcoord @ m) == 0:
                g = np.gcd.reduce(np.abs(m[m != 0]))
                cands.append(m // g)
                break
    for m in cands:
        for sign in (1, -1):
            mm = m * sign
            rho = np.zeros(E, dtype=np.int64)
            for j, k in enumerate(nontree):
                rho[k] = N * mm[j]
            phi = bf_feasible(comp, edges, -1 - d1 - rho, 1 - d1 - rho)
            if phi is None: continue
            dphi = np.array([phi[v] - phi[u] for (u, v) in edges],
                            dtype=np.int64)
            d2 = d1 + rho + dphi
            if d2.min() < -1 or d2.max() > 1: continue
            w2 = []
            for f in funds:
                s2 = sum(s * d2[k] for k, s in f.items())
                assert s2 % N == 0
                w2.append(s2 // N)
            w2 = np.array(w2, dtype=np.int64)
            if not w2.any(): continue
            if (w2 == w1).all() or (w2 == -w1).all(): continue
            # integrate a2 and count per-level collisions
            root = min(comp)
            a2 = {root: decode(root, N, T)[0]}
            q = deque([root])
            while q:
                x = q.popleft()
                for (y, k, sg) in adj[x]:
                    if y not in a2:
                        a2[y] = (a2[x] + sg * d2[k]) % N
                        q.append(y)
            edges_ok = all((a2[v] - a2[u] - d2[k]) % N == 0
                           for k, (u, v) in enumerate(edges))
            bylevel = defaultdict(list)
            for v in comp:
                bylevel[decode(v, N, T)[1]].append(a2[v])
            coll = sum(len(l) - len(set(l)) for l in bylevel.values())
            return edges_ok, int(np.abs(w2 - w1).sum()), coll
    return None

# ---------- C: folds ----------

def fold_counts(N):
    degs = defaultdict(int)
    sys.setrecursionlimit(10000)
    def rec(j, cur, mask, tot):
        if j == N:
            for d in (-2, -1, 1, 2):
                if (cur + d) % N == 0 and (tot + d) % N == 0:
                    degs[(tot + d) // N] += 1
            return
        for d in (-2, -1, 1, 2):
            nr = (cur + d) % N
            if mask & (1 << nr): continue
            rec(j + 1, nr, mask | (1 << nr), tot + d)
    rec(1, 0, 1, 0)
    return dict(degs)

# ---------- main ----------

def main():
    ok = True
    grid = []
    for (n, t) in [(6, 18), (8, 24), (12, 36)]:
        for s in (1, 2, 3): grid.append((n, t, 1.0, s))
    for p in (0.90, 0.80):
        for s in (1, 2, 3): grid.append((8, 24, p, s))
    for p in (0.75, 0.70, 0.65):
        for s in (1, 2, 3, 4, 5): grid.append((8, 24, p, s))

    print("A. Faithful-class exhaustive certificates (complete search):")
    for (n, t, p, s) in grid:
        good, nsig, nodes = certify(n, t, p, s)
        ok = ok and good
        print(f"  N={n:>2} p={p:.2f} s={s}: "
              f"{'RIGID' if good else 'FAIL'} sigs={nsig} nodes={nodes}")

    print("D. N-recoverability (max level occupancy == N):")
    for (n, t, p, s) in grid:
        rng = random.Random(s)
        comp, _ = build_cylinder(n, t, p, rng)
        occ = defaultdict(int)
        for v in comp: occ[decode(v, n, t)[1]] += 1
        good = max(occ.values()) == n
        ok = ok and good
        print(f"  N={n:>2} p={p:.2f} s={s}: max occupancy "
              f"{max(occ.values())} {'PASS' if good else 'FAIL'}")

    print("B. Relaxed-class witnesses (existence; 18 heavy substrates):")
    heavy = [(8, 24, 0.80, s) for s in (1, 2, 3)] + \
            [(8, 24, p, s) for p in (0.75, 0.70, 0.65)
             for s in (1, 2, 3, 4, 5)]
    for (n, t, p, s) in heavy:
        r = witness(n, t, p, s)
        good = r is not None and r[0] and r[1] > 0 and r[2] > 0
        ok = ok and good
        if r:
            print(f"  N={n} p={p:.2f} s={s}: witness edges_ok={r[0]} "
                  f"|shift|={r[1]} collisions={r[2]} "
                  f"{'PASS' if good else 'FAIL'}")
        else:
            print(f"  N={n} p={p:.2f} s={s}: NO WITNESS FOUND (FAIL)")

    print("C. Folds (complete enumeration of step-bounded bijections):")
    want = {6: 12, 8: 16, 12: 24}
    for N in (6, 8, 12):
        degs = fold_counts(N)
        good = degs.get(0, 0) == want[N] and set(degs) == {-1, 0, 1}
        ok = ok and good
        print(f"  N={N}: degree counts {dict(sorted(degs.items()))} "
              f"{'PASS' if good else 'FAIL'}")

    # E. Faithful counterexamples: complete enumeration refutes the
    # uniform diluted-class conjecture (paper section 7). Each case must
    # be NON-rigid with exactly the stated number of distinct signatures.
    counterexamples = [
        (8, 24, 0.65, 6, 4),
        (8, 24, 0.60, 6, 4),
        (8, 24, 0.55, 4, 4),
        (8, 24, 0.55, 6, 4),
        (5, 6, 0.45, 9, 8),
    ]
    print("E. Faithful counterexamples (complete enumeration; refutes the")
    print("   uniform conjecture; see paper section 7):")
    for (n, t, p, s, expect) in counterexamples:
        rigid, nsig, nodes = certify(n, t, p, s)
        good = (not rigid) and nsig == expect
        ok = ok and good
        print(f"  N={n} T={t} p={p:.2f} s={s}: sigs={nsig} (expect {expect}) "
              f"{'NON-RIGID CONFIRMED' if good else 'FAIL'} nodes={nodes}")

    print("ALL PASS" if ok else "FAILURES PRESENT")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
