# Exact Interface Counts and Conversion Factors for Cone-Order Developments

Author: Adam Bishop (ORCID 0009-0000-4569-3726)
Date: 2026-08-03 | Status: proven where marked Theorem; every numerical
claim machine-verified (verification/interface_forms.py).
Companion to papers/BALL-LENS-LEMMA.md, whose setting and Ball-Lens Lemma
are assumed.

## 1. Setting and objects

Connected graph G with metric d; reference vertex x; a geodesic ray with
u_D the ray vertex at d(x, u_D) = D. By the Ball-Lens Lemma the interval
R_D = I(x, u_D) = B(x, D) intersect B(u_D, D) is monotone in D along the
ray (triangle inequality on the lens balls). Define:

- the SHELL Delta_D = R_{D+1} minus R_D;
- the CAP COUNT A_cap(D) = number of edges from R_D into Delta_D;
- the CONVERSION kappa_cap(D) = A_cap(D) / |Delta_D|, the mean in-degree
  of shell vertices from the developed region;
- the WHOLE-BOUNDARY COUNT A_full(D) = number of edges from R_D to its
  complement.

The identity |Delta_D| = A_cap / kappa_cap is definitional; the content
of this note is that on standard lattice families the three quantities
have exact closed forms at every D, and that on statistically isotropic
random substrates the conversion is direction-independent in ensemble
mean by symmetry alone.

## 2. Exact shell and cap counts on lattices

### Theorem 1 (king lattice, axis pair)

On the king lattice (Z^2 with L-infinity metric), for the axis
development, R_D = [0, D] x [-D, D] (the box structure of the king
interval), and for every D:

  |Delta_D| = 4D + 5,   A_cap(D) = 12D + 5,
  kappa_cap(D) = (12D + 5) / (4D + 5), with limit 3.

Proof. The shell consists of the new column x = D+1 (height 2D+3) and
the two new rows y = plus or minus (D+1) (length D+1 each), totalling
4D + 5. Count in-edges by disjoint vertex class:

| Shell class | Count | In-degree | Contribution |
|---|---|---|---|
| column x = D+1, abs(y) <= D-1 | 2D - 1 | 3 | 6D - 3 |
| column x = D+1, y = +/-D | 2 | 2 | 4 |
| column corners, y = +/-(D+1) | 2 | 1 | 2 |
| rows y = +/-(D+1), 1 <= x <= D-1 | 2(D - 1) | 3 | 6D - 6 |
| row ends, x = 0 | 2 | 2 | 4 |
| row ends, x = D | 2 | 2 | 4 |

The classes partition the shell (counts sum to 4D + 5); the in-degrees
are read off the king adjacency against the box R_D (column vertices see
(D, y-1), (D, y), (D, y+1) where inside; row vertices see the old
boundary row); contributions sum to A_cap = 12D + 5. QED.

### Theorem 2 (king lattice, diagonal pair)

For the diagonal development, R_D = [0, D]^2, and for every D:

  |Delta_D| = 2D + 3,   A_cap(D) = 3(2D + 1),
  kappa_cap(D) = 3(2D + 1) / (2D + 3), with limit 3.

Proof. The shell is the new column x = D+1 (y in [0, D+1]) and the new
row y = D+1 (x in [0, D]): 2D + 3 vertices. By disjoint class:

| Shell class | Count | In-degree | Contribution |
|---|---|---|---|
| column, 1 <= y <= D-1 | D - 1 | 3 | 3D - 3 |
| column ends (D+1, 0) and (D+1, D) | 2 | 2 | 4 |
| corner (D+1, D+1) | 1 | 1 | 1 |
| row, 1 <= x <= D-1 | D - 1 | 3 | 3D - 3 |
| row ends (0, D+1) and (D, D+1) | 2 | 2 | 4 |

Counts sum to 2D + 3; contributions sum to A_cap = 6D + 3 = 3(2D + 1).
QED.

### Theorem 3 (triangular lattice, axis pair)

On the triangular lattice in the standard integer representation
(neighbor offsets (1,0), (-1,0), (0,1), (0,-1), (1,1), (-1,-1)), the
axis interval is the parallelogram
R_D = {(a, b) : 0 <= a <= D, a - D <= b <= a}, with |R_D| = (D+1)^2
exactly. Equivalently, R_D = [0, D]^2 in the oblique coordinates
(a, a - b), under which the offset set is invariant; the proof below
works in those coordinates. For every D:

  |Delta_D| = 2D + 3,   A_cap(D) = 4D + 3,
  kappa_cap(D) = (4D + 3) / (2D + 3), with limit 2.

Proof. Work in the oblique coordinates, where R_D = [0, D]^2. The shell
has 2D + 3 vertices, the same count as in Theorem 2 but with different
geometry: the new column plus the LOWER boundary of the parallelogram,
whose vertices are (a, a - D - 1) in the original coordinates. A column
vertex (D+1, y) has backward offsets into the box only through (D, y)
and (D, y-1); a lower-boundary vertex reaches only its two backward
neighbors on the old boundary. By disjoint class (oblique labels):

| Shell class | Count | In-degree | Contribution |
|---|---|---|---|
| column, y = 0 | 1 | 1 | 1 |
| column, 1 <= y <= D | D | 2 | 2D |
| column, y = D+1 | 1 | 1 | 1 |
| lower boundary, x = 0 | 1 | 1 | 1 |
| lower boundary, 1 <= x <= D | D | 2 | 2D |

Counts sum to 2D + 3; contributions sum to A_cap = 4D + 3. QED.

Correction record: an earlier draft described R_D as [0, D]^2 in the
original coordinates; the pre-release cold verification session caught
the misdescription by direct computation (the cardinality, the table,
and every formula were unaffected). Kept here per this repository's
standing practice of leaving corrections in the record.

### Proposition (computational): whole-boundary counts

Verified exactly at every integer D with 8 <= D <= 48 by brute-force
enumeration (verification/interface_forms.py checks the full range),
independently re-verified at every D from 1 to 48 by the pre-release
cold verification session, and consistent with measurements at larger D
in the companion release; symbolic proof not included in this note:

  king axis: A_full(D) = 18D + 8, conversion to 9/2;
  king diagonal: A_full(D) = 12D + 8, conversion to 6;
  triangular axis: A_full(D) = 8D + 6, conversion to 4.

The proven statements of this note are the cap forms of Theorems 1 to 3;
the whole-boundary formulas are stated at computational strength only.

### Remark (finite-size structure)

The conversion factors approach their limits with explicit rational
finite-size corrections, in exact parallel to the interval-count local
slope of the companion note: measured convergents reported earlier
(2.956, 2.947, 1.973) lie on the exact curves (12D+5)/(4D+5),
3(2D+1)/(2D+3), (4D+3)/(2D+3).

## 3. Ensemble isotropy of the conversion on random substrates

### Setting

A simple, locally finite random point process P on R^n whose law is
invariant under all rigid motions, with the graph built from P by a
rule depending only on pairwise Euclidean distances (geometric graph at
fixed radius). The homogeneous Poisson process is the standard example
and satisfies both regularity conditions. Imported mathematics:
stationarity and isotropy of point processes; the Slivnyak-Mecke
characterization of Palm conditioning.

### Lemma (equivariance)

For any rigid motion T, the induced map on graphs commutes with every
stage of the construction: metric, balls, lenses, developments, shells,
caps, in-degrees. Hence any functional of the development of (x, y) in P
equals the same functional of the development of (Tx, Ty) in TP.

### Theorem 4 (direction-independence in ensemble mean)

Under the setting above, with two-point Palm conditioning at displacement
s u, the ensemble expectation of kappa_cap at each development step is
independent of the direction u.

Proof. Let Q be a rotation with Qu = u'. The two-point Palm law anchored
at (o, su) is carried by Q to the Palm law anchored at (o, su'); the
functional commutes with Q by the lemma; invariance of the law gives
equality of expectations. QED.

### Remark (what is and is not claimed)

The theorem is an ensemble statement. On a single realization a finite
cap can be anisotropic by chance; concentration of single-realization
values on the ensemble mean is a separate hypothesis, supported by
measurement (directional spreads within stated error in the companion
release) and not proved here. On deterministic lattices the conversion
is genuinely direction-dependent (Theorems 1 to 3 give distinct exact
curves per direction with distinct limits on the triangular lattice),
which is the same shape-versus-exponent split the companion note proves
for interval counts.

## 4. A rigidity dividend of the counting measure in 1+1 dimensions

For Minkowski space of dimension at least three, causal bijections are
generated by the Poincare group and dilations (Alexandrov;
Zeeman [1]). In dimension 1+1 this rigidity fails: the causal
automorphism group is infinite-dimensional, and its characterization is
a theorem of Kim [2]: in null coordinates (u, v), the causal
automorphisms are exactly the product maps (u, v) to (f(u), g(v)) with
f, g increasing homeomorphisms, together with the null-coordinate swap.
The following corollary observes that the volume (counting) datum alone
restores finite-dimensional rigidity there.

### Corollary (to Kim's classification): volume collapses the 1+1 causal group

The causal bijections of 1+1 Minkowski space that preserve the volume
element are exactly the Poincare(1,1) maps: translations, boosts, and
reflections.

Proof. By Kim's classification a causal automorphism is a product map
(u, v) to (f(u), g(v)) with f, g increasing, up to the null-coordinate
swap (and reflections when time orientation is not fixed). Volume
preservation means every null rectangle keeps its measure:
(f(b) - f(a))(g(d) - g(c)) = (b - a)(d - c) for all a < b, c < d. Fix
one pair (c, d): then f(b) - f(a) = k (b - a) for all a < b with
k = (d - c)/(g(d) - g(c)) constant, so f is affine with slope k; the
same identity forces g affine with slope 1/k. The volume-preserving
product maps are exactly (u, v) to (ku + s, v/k + t): boosts and
translations; adjoining the swap and reflections gives Poincare(1,1).
No differentiability is assumed beyond what the classification
provides. QED.

Status note, stated with restraint: the corollary is elementary given
the classification. The author has not located it stated explicitly and
records it here for completeness; no substantial novelty is claimed.
Dimension at least three needs causality alone, with volume then
removing dilations; dimension 1+1 needs the volume datum, which does
all the remaining work.

## References

[1] E. C. Zeeman, Causality implies the Lorentz group, Journal of
Mathematical Physics 5 (1964) 490-493. A. D. Alexandrov's cone-mapping
theorems (with V. V. Ovchinnikova, 1953; survey 1975) are the parallel
source for the dimension >= 3 rigidity.
[2] D.-H. Kim, Causal automorphisms of two-dimensional Minkowski
spacetime, Classical and Quantum Gravity 27 (2010) 075006; see also
arXiv:1304.2220 and arXiv:1105.2192 for equivalent characterizations.

## 5. Scope

Everything above is discrete and elementary geometry with two standard
imports (point-process Palm theory; the classical causal rigidity
theorems, cited as context only). No claim in this note depends on any
physical interpretation. Internal claim references for the research
program's ledger: the cap forms extend C-115/C-116 to interface counts;
Theorem 4 formalizes the isotropy previously recorded as measurement;
Theorem 5 stands alone.
