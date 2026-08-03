#!/usr/bin/env python3
"""Verification for papers/EXACT-INTERFACE-FORMS.md (stdlib only).

Checks, by brute-force construction of intervals as ball intersections:
  Theorems 1-3: shell sizes and cap counts match the exact closed forms
    at every D in the tested range (proven statements; this is the
    machine check of the arithmetic).
  Computational proposition: whole-boundary counts match 18D+8, 12D+8,
    8D+6 for 8 <= D <= 48 (stated at computational strength).
Exit code 0 iff every check passes; prints a line per check.
"""
from collections import deque
from itertools import product
import sys

KING = [o for o in product((-1, 0, 1), repeat=2) if o != (0, 0)]
TRI = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]

def bfs(src, cells, offs):
    d = {src: 0}
    q = deque([src])
    while q:
        a = q.popleft()
        for dx, dy in offs:
            b = (a[0] + dx, a[1] + dy)
            if b in cells and b not in d:
                d[b] = d[a] + 1
                q.append(b)
    return d

def interval(D, offs, step):
    u = (step[0] * D, step[1] * D)
    P = D + 4
    lo_i, hi_i = min(0, u[0]) - P, max(0, u[0]) + P
    lo_j, hi_j = min(0, u[1]) - P, max(0, u[1]) + P
    cells = {(i, j) for i in range(lo_i, hi_i + 1)
             for j in range(lo_j, hi_j + 1)}
    dx = bfs((0, 0), cells, offs)
    du = bfs(u, cells, offs)
    assert dx[u] == D
    return {c for c in cells if dx.get(c, 10**9) <= D
            and du.get(c, 10**9) <= D}

CASES = [
    ("king axis", KING, (1, 0),
     lambda D: 4 * D + 5, lambda D: 12 * D + 5, lambda D: 18 * D + 8),
    ("king diagonal", KING, (1, 1),
     lambda D: 2 * D + 3, lambda D: 3 * (2 * D + 1), lambda D: 12 * D + 8),
    ("triangular axis", TRI, (1, 0),
     lambda D: 2 * D + 3, lambda D: 4 * D + 3, lambda D: 8 * D + 6),
]

def main():
    ok = True
    for name, offs, step, f_shell, f_cap, f_full in CASES:
        for D in range(8, 49):
            R = interval(D, offs, step)
            R2 = interval(D + 1, offs, step)
            assert R <= R2, "monotonicity violated"
            shell = R2 - R
            a_cap = sum(1 for v in shell for dx, dy in offs
                        if (v[0] + dx, v[1] + dy) in R)
            a_full = sum(1 for v in R for dx, dy in offs
                         if (v[0] + dx, v[1] + dy) not in R)
            checks = [
                ("shell", len(shell), f_shell(D)),
                ("cap", a_cap, f_cap(D)),
                ("full", a_full, f_full(D)),
            ]
            for label, got, want in checks:
                good = got == want
                ok = ok and good
                print(f"{name:>16} D={D:>2} {label:>5}: got {got:>5} "
                      f"want {want:>5} {'PASS' if good else 'FAIL'}")
    print("ALL PASS" if ok else "FAILURES PRESENT")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
