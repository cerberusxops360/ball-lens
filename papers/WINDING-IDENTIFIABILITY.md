# Identifiability of Winding on Diluted Causal Cylinders

Author: Adam Bishop (ORCID 0009-0000-4569-3726)
Date: 2026-08-03, revised 2026-08-04 (the uniform conjecture is resolved
negative; correction record in section 7) | Status: proven where marked
Theorem; all searches
state their explored class; every numerical claim machine-verified
(verification/winding_identifiability.py, a complete exhaustive
certifier).

## 1. The question

Take a directed graph generated as a diluted causal cylinder: vertices
at sites (i, t), i in Z_N (angular), t in {0, ..., T} (depth); directed
edges from (i, t) to (j, t+1) with j - i in {-1, 0, +1} mod N, each kept
independently with probability p; restrict to the component of a
basepoint. Forget the labels. Given only the abstract directed edge
list E, is the integer winding of cycles around the cylinder determined?

**The input data, stated exactly.** The reconstruction input is the
directed edge list E together with the DECLARED circumference N; the
depth grading is derived from E (it is determined by the edge relation
up to a global shift, since every edge advances depth by exactly one),
and the cylinder class and faithfulness requirement below are part of
the class declaration, not data. N is not treated as inferred. Remark:
on every substrate of the studied grid N is in fact recoverable from E
as the maximum depth-level occupancy (verified 30/30 by the script),
but the theorems below are stated with N declared, which is the weaker
and safer position.

Precisely: an N-EMBEDDING of E is a map a from vertices to Z_N whose
per-edge increments a(head) - a(tail) lie in {-1, 0, +1} mod N. Each
embedding induces a winding homomorphism w_a on the cycle space (the
integer lift sum of increments around a cycle, divided by N). Call an
embedding NONDEGENERATE if w_a is not identically zero, and FAITHFUL if
it is injective on each depth level (the generative model places at
most one vertex per site). The faithful nondegenerate embeddings are
the legitimate class C_legit.

The answer is a threshold structure (an earlier version of this note
called it a sharp boundary; the correction record in section 7 explains
the change):

  Over arbitrary constraint-satisfying assignments, winding is NOT
  determined: explicit witnesses exist at heavy dilution.
  Over the faithful class, winding is determined up to one global sign on
  every certified substrate of the studied grid, and is NOT determined on
  the diluted class generally. Faithfulness raises the dilution threshold
  at which determinacy fails; it does not restore determinacy. Explicit
  faithful counterexamples exist at and below the grid's dilution floor
  (section 7).

We write u(E; C_legit) for the common winding functional of the
faithful nondegenerate embeddings where it is well-defined. The
notation is deliberate: bare u(E) would assert a claim this note
refutes.

**The hierarchy of what is proved, unmistakably:**

1. A UNIVERSAL theorem on substrates satisfying a length criterion
   (H-sys; section 3), injectivity not needed.
2. A UNIVERSAL theorem on full (undiluted) cylinders, N >= 5
   (section 4).
3. EXHAUSTIVE PER-INSTANCE PROOF on every remaining substrate of the
   studied grid, via complete finite enumeration (section 5).
4. The UNIFORM diluted-class conjecture is FALSE: faithful
   counterexamples exist at and below the grid floor, machine-verified
   (section 7). What remains open is the conditional problem: a checkable
   hypothesis H restoring uniqueness, and the onset and proliferation
   questions for the quotient count m defined there.

## 2. Negative direction: the relaxed class does not determine winding

Search class for this section: ALL assignments satisfying the edge
constraints, with no injectivity requirement. Method: complete integer
feasibility per target, not sampling.

### Construction (hole-character witnesses)

Fix the labeled embedding a1 with increments delta1. A target shift of
the winding homomorphism by an integer character m supported away from
short cycles is realized by delta2 = delta1 + rho + d(phi), where rho is
an integer cochain prescribing cycle sums N m on a spanning-tree basis
and phi is an integer vertex potential. The requirement that delta2 take
values in {-1, 0, +1} is a system of difference constraints on phi,
decidable by shortest-path feasibility (Bellman-Ford; a negative cycle
certifies infeasibility, a feasible potential constructs the witness).

### Result

On all 18 studied heavy-dilution substrates (N = 8, T = 24, p from 0.80
down to 0.65, the same generative seeds as the public verification
grid), witnesses EXIST: assignments satisfying every edge constraint,
preserving the angular winding at +1 (hence nondegenerate), and
shifting the winding of some cycle class by a nonzero integer. Every
witness is re-verified edge by edge by the script. Consequence: the
edge-constraint system alone provably does not pin the winding
functional at heavy dilution.

### The witnesses are not faithful

Every witness constructed above collides distinct same-level vertices
onto one angular site (7 to 112 collisions per substrate). This is not
an accident of the method; it is the theorem of the next sections that
it cannot be avoided.

## 3. Positive direction, instrument one: a length criterion

### Theorem 1 (length route)

Suppose the integral cycle lattice of the component is generated by
cycles of length < N together with one cycle gamma* of length < 2N
(an order+count-checkable, label-free condition). Then every
nondegenerate N-embedding induces the same winding homomorphism up to
global sign: w = 0 on every short generator, w = plus or minus 1 on
gamma*. Injectivity is not needed under this hypothesis.

Proof. For any valid embedding and any cycle, |w(gamma)| <=
len(gamma)/N, since per-edge increments have absolute value at most 1
and the increment sum around gamma is N w(gamma). Short generators
therefore carry w = 0. If w(gamma*) were also 0, w would vanish on a
generating set, contradicting nondegeneracy; the length bound forces
|w(gamma*)| <= 1. Linearity finishes. QED.

On the studied grid this hypothesis holds precisely on the light
dilution substrates (p at least 0.90: twelve substrates, where the
short-cycle span has corank exactly one) and fails on all eighteen
heavy-dilution substrates, whose homology includes classes only
representable by cycles of length at least N. The failure is structural:
those long classes are exactly the carriers of the section 2 witnesses.

## 4. Positive direction, instrument two: dihedral rigidity of the full cylinder

### Theorem 2 (undiluted case)

For the full cylinder (all 3N edges per level pair) with N >= 5, any
two faithful embeddings differ by a single dihedral element of Z_N (one
rotation or one reflection applied at every level). Hence winding is
determined up to one global sign.

Proof. Let lambda_t be the per-level comparison bijections of Z_N. For
every i the edges i to {i-1, i, i+1} exist, so validity places
lambda_{t+1}(triple_i) inside the radius-1 ball around lambda_t(i), and
bijectivity forces equality of 3-element sets: lambda_{t+1}(triple_i) =
B(lambda_t(i), 1) for all i. Thus lambda_{t+1} maps every consecutive
triple onto a consecutive triple; for N >= 5, intersecting images of
adjacent triples shows consecutive pairs map to consecutive pairs, so
lambda_{t+1} preserves circle adjacency and is dihedral. The displayed
identity then gives lambda_t = lambda_{t+1}, and induction over levels
yields one global dihedral element. QED.

At N = 4 every 3-subset of Z_4 is a triple and the argument is vacuous;
at N = 3 the doubling map a to 2a realizes a genuine counterexample
(increments 2 = -1 mod 3). Both small-N boundaries are real, not
artifacts.

## 5. Positive direction, instrument three: exhaustive certificates

### Theorem 3 (certificate completeness)

Order the vertices by an undirected breadth-first search from the
component root; assign angular positions in that order, each vertex's
domain being the intersection of radius-1 balls around its already
assigned in- and out-neighbors, minus positions used at its level;
explore every branch; quotient rotations by fixing the root. This
enumeration visits every faithful embedding exactly once per rotation
class. Consequently, a completed enumeration whose signature set (the
winding homomorphism evaluated on a fundamental-cycle basis) is a
plus-minus pair is a PROOF that winding is determined up to sign on
that substrate, and simultaneously computes u(E; C_legit).

Proof. Induction on the assignment sequence: a faithful embedding
restricts, at every prefix, to a partial assignment that survives every
pruning test, so the search reaches it; no branch is skipped; fixing
the root selects one representative per rotation orbit. QED.

### Result (the studied grid)

On all 30 substrates of the public grid (N in {6, 8, 12} at p = 1.0;
N = 8 at p = 0.90 down to 0.65, five seeds at the heavy end), the
enumeration completes (search trees 238 to 356,044 nodes, at most 1.3
seconds each) and returns exactly two signatures on every substrate:
the generative winding functional and its reflection. At p = 1.0 the
solution count is exactly 2, the dihedral pair, matching Theorem 2 to
the integer. Winding is therefore determined up to sign, at proof
strength, on every substrate of the grid, including all eighteen where
the relaxed class provably fails.

Scope of this sampling, stated so the certificates are not read as more
than they are: the grid's heaviest rung used seeds 1 to 5 at p = 0.65,
where the non-rigid rate is now measured at roughly one in forty (forty
seeds, post-release sweep). The expected number of counterexamples in the
published sample was therefore about 0.13, and the grid was overwhelmingly
likely to appear uniformly rigid whether or not the class is. Every
certificate above is complete and stands; the class-level conclusion the
sample suggested is corrected in section 7.

## 6. A counterexample family en route: folds

Call a bijection f of Z_N step-bounded if every consecutive circle-step
f(j+1) - f(j) has absolute value at most 2. One might conjecture that
step-bounded bijections have winding degree plus or minus 1. This is
FALSE: degree-0 FOLDS exist at every N at least 3. The construction
climbs the even residues and then descends the odd ones: 0, 2, 4, 6, 7,
5, 3, 1 for N = 8; the odd case works the same way, 0, 2, 4, 3, 1 for
N = 5 (steps +2, +2, -1, -2, -1, summing to zero). The odd-N instance
was exhibited by the pre-release cold verification session; an earlier
draft claimed the family only for even N at least 6. Exact counts by
complete enumeration, under the normalization f(0) = 0: 12, 16, 24 at
N = 6, 8, 12. Folds
are the obstruction that defeats single-level arguments for the diluted
case: they carry internal steps of size 2, which true edges (step bound
1 against neighboring levels) exclude, so their exclusion is genuinely
a cross-level phenomenon.

## 7. The uniform conjecture is false: faithful counterexamples

An earlier version of this note posed uniform diluted winding rigidity as
an open problem in this section. It is resolved in the negative, by this
program, the day after release. The correction record at the end of this
section describes what changed and why.

**Resolution (unconditional case, negative).** There exist diluted causal
cylinder substrates on which faithful nondegenerate embeddings realize
winding homomorphisms beyond the labeled pair. The following family is
ground-truthed by complete enumeration with every extra embedding
independently validated (legal increments, per-level injectivity, full
assignment, no zero signature); verification/winding_identifiability.py
section E reproduces all five from their stated seeds.

| N | T | p | seed | vertices | b1 | distinct signatures |
|---|---|---|---|---|---|---|
| 8 | 24 | 0.65 | 6 | 200 | 179 | 4 |
| 8 | 24 | 0.60 | 6 | 200 | 144 | 4 |
| 8 | 24 | 0.55 | 4 | 193 | 108 | 4 |
| 8 | 24 | 0.55 | 6 | 200 | 118 | 4 |
| 5 | 6 | 0.45 | 9 | 30 | 13 | 8 |

Three remarks. The first substrate sits at the studied grid's own dilution
floor, one seed beyond the published sample. The last has 30 vertices and
42 edges and can be checked by hand. And the substrate (8, 24, 0.55, seed
4) carries a support-1 witness: its second orbit differs from the labeled
orbit in exactly one cycle coordinate.

**Structure of the failure.** In every instance examined (the five above
and roughly 275 further instances in a post-release sweep), the signature
set Sigma is closed under the global reflection and contains no zero
signature: the predicted Z2 symmetry survives intact, and every newly
admitted winding class occurs together with its reflection partner. The
quotient cardinality m = |Sigma / {+-1}| is a candidate order parameter
for the loss of rigidity: it equals 1 on every certified rigid substrate,
first rises to exactly 2 in the observed onset regime near the grid floor
at N = 8, and grows under stronger dilution, reaching 144 observed
reflection orbits at N = 5, T = 10, p = 0.45. The initial failure is
therefore minimal, a single additional reflection orbit, but the
minimality characterizes the onset regime, not the diluted class
generally. Onset also depends strongly on N: at N = 5, dilution 0.65 is
already majority non-rigid across seeds, while at N = 8 the measured rate
at 0.65 is roughly one in forty. Typical second orbits at N = 8 differ
from the labeled orbit on about twenty cycle coordinates; the recurrent
minimal-support witnesses at small N are diagnostic objects, not
representative ones.

**What remains open (boxed; contributions welcome):**

> **OPEN PROBLEM (conditional winding rigidity; onset and
> proliferation).**
>
> **Wanted:** a checkable structural hypothesis H, short of per-substrate
> exhaustion, such that H implies every pair of faithful nondegenerate
> embeddings induces the same winding homomorphism up to global sign. H
> must hold on the certified grid and fail on every substrate of the
> counterexample family above; the family is the test set.
>
> **Two subproblems, possibly with different answers:** ONSET, which
> structural feature permits m to move from 1 to 2; and PROLIFERATION,
> which substrate invariant controls the growth of m once non-rigidity
> exists.
>
> **Known constraints carried over:** any proof must use faithfulness
> essentially, since the relaxed class fails with explicit witnesses
> (section 2); and the mechanism must couple levels, since single-level
> step-bound arguments are defeated by the fold bijections of section 6.
> The minimal-support witnesses above are the natural objects from which
> to infer H.
>
> **Tools provided:** the complete certifier, witness constructor, and
> counterexample reproductions (verification/winding_identifiability.py)
> regenerate every instance from stated seeds.

**Correction record.** The first public version of this note (v2.0.0-rc1,
2026-08-03) framed the results of sections 2 and 5 as a sharp boundary:
relaxed class underdetermined, faithful class determined. That framing was
wrong in shape, and the error is an instance of this program's own named
failure mode: complete per-instance certificates over a five-seed sample
at the heaviest dilution were allowed to read as evidence about the class,
when the sample's expected counterexample count at the true rate was about
0.13. The counterexamples were found by this program on 2026-08-04 by
running the published certifier at and below the grid floor, and were
independently reproduced before this revision was published. All thirty
published certificates stand unchanged. The framing is corrected
throughout this version, and this record is kept per the repository's
standing practice of leaving corrections in the record.

## 8. Scope and provenance

All statements are elementary combinatorics and finite computation; the
verification script regenerates every substrate from its stated seed
and re-derives every claim, including the section 2 witnesses and the
30 exhaustive certificates. Search classes are stated everywhere
(relaxed versus faithful; complete versus existence-only), a discipline
this program adopted after observing how easily a sampled search over a
restricted move class can masquerade as evidence about a larger one. No
physical claim is made in this note; internal ledger references: the
identifiability boundary and u(E; C_legit) are the F-B2-6 record.
