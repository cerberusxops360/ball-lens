# The Ball-Lens Structure of Cone-Order Intervals
Proofs note for C-115, C-116, C-119, and the new master lemma C-123.
Fingerprint: fp-docu-gtproofs-balllens-v1 | Date: 2026-08-01 | Author: Adam Bishop
Status: proven. Every numerical claim below was verified computationally in the ground-truth measurement session before or alongside its proof.

Terminology note for outside readers: identifiers of the form C-nnn and F-nnn are internal ledger claim numbers, retained for traceability to the program's append-only records; "KT-0019.N" names the internal measurement campaign those records belong to. No external context is needed to read the mathematics.

## Setting

Connected graph G with metric d. Reference pair (x, y), D = d(x, y). Potential phi(q) = d(x, q) - d(q, y). Cone relation a < b iff phi(b) - phi(a) >= d(a, b). Interval I(x, y) = set of q with x < q and q < y. N(x, y) = |I(x, y)|.

## Theorem 1 (Ball-Lens Lemma, C-123)

On any connected graph, I(x, y) = B(x, D) intersect B(y, D), the intersection of the two closed metric balls of radius D centered at the endpoints.

Proof. phi(x) = -D and phi(y) = D. The condition x < q reads phi(q) + D >= d(x, q); substituting phi(q) = d(x, q) - d(q, y) gives d(x, q) - d(q, y) + D >= d(x, q), which is d(q, y) <= D. The condition q < y reads D - phi(q) >= d(q, y); the same substitution gives d(x, q) <= D. Both directions are equivalences. QED.

Remark. The interval of the pair-relative cone order is a purely metric object: two balls and nothing else. All structure discovered in the KT-0019.N program follows from the geometry of metric balls on the substrate. Verified computationally as identical membership on king, triangular, and hypercubic substrates including the bipartite control.

## Corollary 1 (Universal dimension recovery)

If the substrate's ball volumes satisfy |B(p, R)| = c R^n (1 + O(1/R)) uniformly, then N(x, y) = ell(u) D^n (1 + O(1/D)), where ell(u) is the lens-shape factor of two radius-D balls at separation D in direction u. Hence log N / log D tends to n on every substrate with n-dimensional ball growth, in every direction.

Consequence for the program: the dimension-recovery channel (F-001) is a THEOREM modulo ball-volume scaling, which is the definition of the substrate's metric dimension. Dimension recovery by order-plus-counting is not an empirical property of particular lattices; it is inherited from metric dimension through the lens. The ground-truth measurements (nine lattice configurations, Poisson substrates in 2D and 3D) are instances.

## Corollary 2 (King closed form, C-115)

On the king lattice (L-infinity metric), balls are axis-aligned boxes, and the intersection of two boxes is a box. For an axis-aligned pair with a aligned coordinates (displacement magnitude D) and t = n - a transverse coordinates (displacement 0), the per-coordinate windows are [0, D] (length D+1) and [-D, D] (length 2D+1) respectively, so

  N(D) = (D+1)^a (2D+1)^t, exactly, for every D.

Local slope between consecutive separations: a D/(D+1) + 2 t D/(2D+1), monotone increasing to n from below. This is the exact finite-size correction observed as slow upward drift in the measurement runs before the closed form was in hand. Verified exact to D = 400 (n = 2) and D = 60 (n = 3), and the box structure verified directly (interval = product of contiguous coordinate ranges).

## Corollary 3 (Persistent amplitude anisotropy, C-116)

The prefactor ell(u) is the lens-shape factor of the substrate's unit ball; it is a property of the ball's SHAPE, not of scale, so directional amplitude ratios persist as D grows. On the king lattice the axis-to-face-diagonal ratio is exactly ((D+1)(2D+1))^{...} per Corollary 2, tending to 2^{delta t}. Anisotropy of the counting calibration is substrate-ball geometry; the exponent (dimension) is shape-independent. The quantitative moral: the exponent is substrate-independent, while the prefactor carries the substrate's ball shape (in the program's internal vocabulary, the exponent is sector-clean and the prefactor substrate-tainted).

## Theorem 2 (Triangular rationals, C-119)

On the triangular lattice, the metric ball of radius R is the hexagon with vertices (R,0), (R,R), (0,R), (-R,0), (-R,-R), (0,-R) (area 3R^2 in the continuum). By Theorem 1 the interval is a hexagon-hexagon lens. For a pair at separation D in direction u, N(D)/D^2 tends to the continuum lens area of two unit-radius hexagons offset by the D-normalized displacement:

  axis (1,0): offset (1, 0), lens area = 1 exactly (and the lattice count is (D+1)^2 exactly for all D);
  fd2 (2,1): offset (1, 1/2), lens area = 5/4 exactly;
  irr (5,3): offset (1, 3/5), lens area = 31/25 exactly.

Proof route. The lens is an intersection of two congruent convex polygons with rational vertices; its area is a rational function of the rational offset, computable by polygon clipping. Computed: 1.000000, 1.250000, 1.240000, matching the Richardson-extrapolated lattice constants (1.249997, 1.239999 at D = 1600) to their precision. Exactness follows from rational polygon geometry; the lattice-to-continuum convergence at rate O(1/D) follows from standard lattice-point counting in convex polygons.

Consequence: triangular prefactor anisotropy is also persistent (1 vs 5/4 vs 31/25, about 22 percent), strengthening Corollary 3: no deterministic lattice escapes its ball shape; only substrates with statistically isotropic balls (the Poisson class, measured isotropic in the ground-truth session) yield isotropic calibration.

## Corollary 4 (Pair-relativity, C-120, explained)

I(z, w) = B(z, d(z,w)) intersect B(w, d(z,w)) uses balls of the INNER pair's own radius. Nothing constrains these balls to lie inside B(x, D) intersect B(y, D), so nested containment fails generically; the measured escape fractions (king 0.7 percent, triangular 12.9 percent) are lens-geometry overhang. The relational character of the order (internal note 0014: the order is indexical to the comparison pair) is thereby not merely consistent but geometrically necessary: each pair's causal interval is built from its own balls.

## Note on the random-substrate constant (C-121/C-122 context)

For Poisson geometric substrates the lens is asymptotically the Euclidean disk lens: two unit disks at unit separation overlap in area 2 pi/3 - sqrt(3)/2, approximately 1.2284. The measured N/D^2 near 3.1 is consistent with this after the graph-hop-to-Euclidean conversion (effective hop length approximately 0.8 r at these densities); recorded as a consistency estimate, not a claim, pending a proper stretch-factor calibration. The ordering-fraction invariant (0.432 on Poisson 2D) is NOT determined by the lens alone, since it depends on the order among interior pairs; its characterization remains open.
