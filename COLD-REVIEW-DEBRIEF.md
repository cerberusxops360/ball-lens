# Cold-Review Debrief (published verbatim)

Before v2.0.0-rc1 was assembled, the two new papers and both
verification scripts were handed to an isolated verification session
with no access to the authoring context, under a written contract
instructing it to attack rather than confirm and to report whatever it
found. The debrief below is that session's output, published verbatim
and unedited, including its own working remarks. The corrections it
required are applied in this release and recorded in
RELEASE-NOTES-v2.0.0-rc1.md; the original finding text stays here.

---
All D from 1 to 48 pass. Now I have all the data needed. Here is the full debrief.

---

# BL-V2 COLD VERIFICATION DEBRIEF

## 1. Executive Verdict

**RELEASE-READY-WITH-CORRECTIONS**

One correction required:

- **EXACT-INTERFACE-FORMS.md, Theorem 3:** The claim "R_D = [0, D]^2" is false in the stated coordinate system. The actual interval is the parallelogram {(a,b) : 0 ≤ a ≤ D, a−D ≤ b ≤ a}. All formulas (|Δ_D| = 2D+3, A_cap = 4D+3, κ_cap = (4D+3)/(2D+3)) are correct and verified both analytically against the true geometry and computationally by the script. The vertex-class table gives correct counts and in-degrees for the actual geometry. The fix is a one-line replacement of the interval description and minor rewording of the shell-class labels (see Mismatch #1 below).

No theorem, formula, or conclusion in either paper is invalidated. No blocking defect found.

---

## 2. Claim-by-Claim Verification Table

### BALL-LENS-LEMMA.md (background dependency)

| Claim ID | Kind | Verdict | Notes |
|---|---|---|---|
| ball-lens-lemma | theorem | **VERIFIED** | Two-line substitution proof checked: both directions are clean equivalences. phi(x)=−D, phi(y)=D; x < q ⇔ d(q,y) ≤ D; q < y ⇔ d(x,q) ≤ D. Sound. |

### EXACT-INTERFACE-FORMS.md

| Claim ID | Kind | Verdict | Notes |
|---|---|---|---|
| cap-king-axis | theorem | **VERIFIED** | Proof line-by-line: R_D = [0,D]×[−D,D] correct for king L∞ metric. Shell partition: counts sum to 4D+5, contributions sum to 12D+5. Every vertex class checked (6 classes, all in-degrees verified against king adjacency). Script confirms at D ∈ {8,16,24,32,40,48}. |
| cap-king-diagonal | theorem | **VERIFIED** | R_D = [0,D]² correct. Shell: 5 vertex classes, counts sum to 2D+3, contributions to 6D+3 = 3(2D+1). All in-degrees verified. Script confirms. |
| cap-triangular-axis | theorem | **VERIFIED (with geometric correction)** | Formulas correct: |Δ_D| = 2D+3, A_cap = 4D+3. The geometric claim R_D = [0,D]² is wrong in the stated coordinates (actual: parallelogram). The vertex-class table gives correct counts and in-degrees for the true geometry. Proofs of the formulas are sound when read against the correct interval shape. Script confirms. See Mismatch #1. |
| whole-boundary-forms | computational proposition | **VERIFIED-COMPUTATIONAL** | Script confirms at D ∈ {8,16,...,48}. Independently verified at ALL D from 1 to 48 by this session — all pass. Paper correctly labels these as "computational strength only." |
| ensemble-isotropy | theorem | **VERIFIED** | Proof is a standard equivariance + Palm-rotation argument. Equivariance lemma is immediate (construction uses only pairwise distances). Theorem 4 follows by rotating the two-point Palm measure. Single-realization concentration correctly disclaimed. |
| 1p1-volume-collapse | corollary | **VERIFIED** | Proof from Kim's classification: volume preservation forces f affine (slope k) and g affine (slope 1/k) via the rectangle identity. Product maps (ku+s, v/k+t) = boosts + translations. Adjoining swap/reflections gives Poincaré(1,1). No differentiability assumed beyond the classification. Priority hedge appropriate. |

### WINDING-IDENTIFIABILITY.md

| Claim ID | Kind | Verdict | Notes |
|---|---|---|---|
| relaxed-nonidentifiability | theorem-with-witnesses | **VERIFIED** | 18/18 heavy-dilution substrates: witnesses constructed, all edge-verified (edges_ok=True), all shift winding by nonzero integer, all have positive collision counts (7–113). Bellman-Ford construction sound. |
| length-criterion | theorem | **VERIFIED** | Proof: |w(γ)| ≤ len(γ)/N from increment bound. Short generators ⇒ w = 0. Sub-2N winding cycle ⇒ |w| ≤ 1; nondegeneracy forces |w| = 1. Linearity finishes. No injectivity needed. Sound. |
| full-cylinder-dihedral | theorem | **VERIFIED** | Proof: per-level comparison bijections λ_t; full cylinder edges force λ_{t+1}(triple) = 1-ball; for N ≥ 5 adjacent triple intersection has exactly 2 elements, forcing adjacency preservation ⇒ dihedral; induction over levels gives one global element. N = 4 vacuity and N = 3 counterexample both genuine. |
| faithful-certificates | exhaustive certificates | **VERIFIED** | 30/30 substrates: complete enumeration returns exactly 2 signatures (generative winding and its reflection). Node counts 238–356,044, matching paper. Search-tree completeness proof (Theorem 3) verified: BFS ordering, constraint pruning is sound (only removes impossible extensions), root-fixing quotients rotations. |
| folds | counterexample family | **VERIFIED** | Degree-0 fold at N=8 checked by hand: 0,2,4,6,7,5,3,1; steps {+2,+2,+2,+1,−2,−2,−2,−1}; total 0. Script complete enumeration: N=6: 12, N=8: 16, N=12: 24 degree-0 folds. Degree counts symmetric {−1: m, 0: k, 1: m}. |
| n-recoverability-remark | computational remark | **VERIFIED-COMPUTATIONAL** | Max depth-level occupancy = N on all 30 substrates. Paper correctly uses declared N in theorems (safer position). |
| uniform-diluted-rigidity | open problem | **N/A** | Correctly boxed as OPEN. No claim made. Known boundaries clearly stated. |

---

## 3. Reproduction Record

### Script SHA-256 Hashes
```
interface_forms.py:        7c3deee05429afb2f3a31b0234f2892fed92683de20f435630bc1c19d1916db2
winding_identifiability.py: 06a2085c32f43b56455027a7ec0045e5076de1a4ddd043bd087f6791e8d2c02a
```

### interface_forms.py
- **Exit code:** 0 (both runs)
- **Nondeterminism:** None. Bit-identical output across two runs.
- **Summary:** 54 checks (3 lattice cases × 6 D-values × 3 quantities), all PASS.
- Full stdout: 54 PASS lines, final line "ALL PASS" (reproduced identically on both runs).

### winding_identifiability.py
- **Exit code:** 0 (both runs)
- **Nondeterminism:** None. Bit-identical output across two runs (substrates are seeded via `random.Random(seed)`; deterministic).
- **Summary:**
  - Section A: 30/30 RIGID (sigs=2, nodes 238–356,044)
  - Section D: 30/30 max occupancy = N
  - Section B: 18/18 witnesses found (edges_ok=True, |shift| 1–19, collisions 7–113)
  - Section C: 3/3 fold counts match (degree distributions {−1: m, 0: k, 1: m})
  - Final line "ALL PASS"

---

## 4. Prose-Implementation Mismatches

### Mismatch #1 (Theorem 3 interval geometry) — **requires correction**

**Paper says:** "the axis interval is R_D = [0, D]^2 with |R_D| = (D+1)^2 exactly"

**Actual:** R_D = {(a,b) : 0 ≤ a ≤ D, a−D ≤ b ≤ a}, a parallelogram. Verified computationally at D ∈ {2, 3, 4, 8, 16}: R_D ≠ [0,D]^2 at every tested D. The cardinality (D+1)^2 is correct. The shell structure and all formulas are correct for the true geometry.

The error arises because the triangular lattice's metric ball is a hexagon centered at the origin, and the lens of two hexagons at axis offset (1,0) is a parallelogram (vertices (0,−D), (D,0), (D,D), (0,0) in the continuum, scaled), not a square.

Note: the offset set {(1,0),(−1,0),(0,1),(0,−1),(1,1),(−1,−1)} is invariant under (a,b) → (a, a−b), and in those oblique coordinates R_D IS [0,D]^2. The proof's reasoning about in-degrees works in either coordinate system. So the paper's proof is correct in the oblique coordinates but doesn't flag the coordinate change.

**Suggested fix:** Replace "the axis interval is R_D = [0, D]^2" with "the axis interval is R_D = {(a,b) : 0 ≤ a ≤ D, a−D ≤ b ≤ a}, a parallelogram of (D+1)^2 lattice points (equivalently [0,D]^2 in the oblique coordinates (a, a−b))." Relabel "row" classes in the vertex table as "lower-boundary" classes with vertices (a, a−D−1).

### Mismatch #2 (D-range for whole-boundary)

**Paper says:** "Verified exactly for 8 ≤ D ≤ 48"

**Script checks:** D ∈ {8, 16, 24, 32, 40, 48} (six values, step 8).

The paper's phrasing implies all 41 integers from 8 to 48. The script checks only 6. I independently verified all D from 1 to 48 and all pass, so the claim is correct — but the script as shipped does not cover the claimed range.

**Suggested fix:** Either change the paper to "at D ∈ {8, 16, 24, 32, 40, 48}" or change the script to `range(8, 49)`.

### Mismatch #3 (MANIFEST.json paths)

**MANIFEST says:** `verification/interface_forms.py`, `verification/winding_identifiability.py`

**Actual bundle paths:** `interface_forms.py`, `winding_identifiability.py` (root level).

Cosmetic inconsistency; scripts run fine.

**Suggested fix:** Align paths in MANIFEST.json with the bundle layout.

### Mismatch #4 ("Shell as in Theorem 2")

**Paper says** (Theorem 3 proof): "Shell as in Theorem 2: 2D + 3 vertices."

The shell COUNT is the same (2D+3), but the shell GEOMETRY differs: Theorem 2's shell is column + top row, Theorem 3's shell (in true coordinates) is column + lower boundary. A reader comparing the two geometries would be confused.

**Suggested fix:** Change to "The shell has 2D + 3 vertices (same count as Theorem 2, different geometry):" or just state the count directly without the cross-reference.

---

## 5. Hidden-Assumption List

1. **Theorem 4 (ensemble isotropy):** The proof uses two-point Palm conditioning, which requires the point process to be **simple** (no coincident points) and **locally finite** (finite points per bounded region). These are standard for geometric random graph models and hold for the Poisson process mentioned as the "standard example," but are not stated as hypotheses. **Impact:** None for intended applications; the theorem survives under the standard regularity conditions.

2. **Theorem 3 (certificate completeness) of the winding paper:** The proof assumes the component is connected (needed for BFS to reach all vertices). This IS stated in the setting ("restrict to the component of a basepoint"), so it is not truly hidden — just worth flagging that the completeness proof depends on it. **Impact:** None; the setting handles it.

No other hidden assumptions detected. All proofs use only stated hypotheses and standard facts.

---

## 6. Exhaustiveness Audit

### Faithful-class enumeration (winding_identifiability.py, section A) — COMPLETE

The DFS explores every angular position for each vertex in BFS order, pruned only by:
- Edge-constraint balls (intersection of 1-balls around already-assigned neighbors) — sound: any faithful embedding satisfies these constraints.
- Per-level injectivity bitmask — sound: faithfulness requires injectivity.
- Root fixed at position 0 — sound: quotients the free rotation action.

Every faithful embedding survives all pruning tests at every prefix (by induction on the assignment sequence), so the search visits it. The search is complete. **Verified.**

### Fold enumeration (winding_identifiability.py, section C) — COMPLETE

The recursion explores all step-bounded bijections from position 0, branching over all steps in {−2,−1,+1,+2} that don't revisit used positions (bitmask). At length N, checks closing step back to 0. This visits every step-bounded bijection exactly once (starting position fixed at 0 by bijectivity — any bijection maps 0 to some position, and the enumeration fixes f(0) = 0 but then rotational equivalence classes each have exactly one representative with f(0) = 0). Wait — actually the search fixes the FIRST VISITED position at 0, which is f(0) = 0. The total count reported includes all bijections with f(0) = 0. Since step-bounded bijections of Z_N are not generally rotationally symmetric, this counts exactly the bijections starting at 0 (one representative per orbit under the shift f → f + c is obtained by dividing by N, but the search doesn't do that — it counts all bijections with f(0) = 0). The paper's claimed counts 12, 16, 24 are the counts with f(0) = 0 fixed. **Verified as complete given f(0) = 0.**

### Relaxed-class witnesses (section B) — EXISTENCE ONLY

The script constructs one witness per substrate via Bellman-Ford feasibility. This is correctly labeled as existence, not exhaustive. **The papers never silently upgrade this to a completeness claim.** The only universality derived from section 2 is "witnesses exist" (the relaxed class doesn't pin winding), which follows from a single witness. The claim that all witnesses have collisions is separately justified by the exhaustive faithful-class search (section A): if a collision-free witness existed, it would be a faithful embedding with different winding, contradicting the section A result. **Sound.**

---

## 7. Overreading Attack

### Paper 1: EXACT-INTERFACE-FORMS

**Strongest overreading:** "The cap conversion kappa_cap converges to a universal constant (3 on king, 2 on triangular) independent of direction."

**Attack:** Theorems 1 and 2 show kappa_cap → 3 for BOTH king axis and king diagonal, which might suggest direction-independence. But Theorem 3 gives kappa_cap → 2 on the triangular lattice (axis only). A hasty reader might think kappa_cap → 3 universally on king.

**Does the paper fence it?** YES. Both limits (3 for king, 2 for triangular) are clearly stated per theorem. The paper explicitly notes that "On deterministic lattices the conversion is genuinely direction-dependent" in the ensemble-isotropy remark. The fact that king axis and king diagonal share the limit 3 is not generalized; the triangular axis has limit 2.

**Counterexample attempt:** On the triangular lattice diagonal direction (not treated in the paper), kappa_cap would have a different limit from 2, confirming direction-dependence. But the paper doesn't claim anything about untreated directions. ✓

**Second overreading:** "Single-realization isotropy of kappa_cap is proven on random substrates."

**Fence:** Explicit disclaimer: "concentration of single-realization values on the ensemble mean is a separate hypothesis, supported by measurement... and not proved here." ✓

### Paper 2: WINDING-IDENTIFIABILITY

**Strongest overreading:** "Winding is determined up to sign on every diluted cylinder with N ≥ 5 and the faithful class."

**Attack:** The paper proves this only on the 30-instance studied grid. The uniform theorem is explicitly OPEN (Section 7). A counterexample family could exist at (say) N = 8, T = 100, p = 0.50 (much heavier dilution than studied).

**Does the paper fence it?** YES, aggressively. The hierarchy in Section 1 distinguishes universal theorems (Theorems 1 and 2) from per-instance certificates (Theorem 3). Section 7 boxes the open problem and states "The grid result is not claimed as universal." ✓

**Counterexample attempt at N = 3:** The doubling map a → 2a mod 3 gives increments {0, −1, +1} (since 2 ≡ −1 mod 3), so it's a valid embedding. Its winding is −1 (reflection of +1). This is just the sign flip, not a genuine counterexample. In fact at N = 3 every bijection of Z_3 is dihedral (D_3 = S_3), so the conclusion holds trivially even though Theorem 2's proof requires N ≥ 5.

**Counterexample attempt at N = 4:** Verified that every adjacency-preserving bijection of Z_4 is dihedral (Aut(C_4) = D_4), so the conclusion holds at N = 4 too, even though Theorem 2's proof is vacuous there. The paper's N ≥ 5 bound is sufficient but not tight for the conclusion (it IS tight for the proof method).

**Counterexample via folds at odd N:** I constructed a degree-0 fold at N = 5: the permutation 0,2,4,3,1 with steps +2,+2,−1,−2,−1 summing to 0. This shows folds exist at odd N ≥ 5, not just even N ≥ 6 as the paper's example suggests. However, the paper's claim about folds is "degree-0 FOLDS exist at every even N at least 6" — it doesn't claim folds DON'T exist at odd N. And folds are presented as an obstruction to a particular proof strategy, not as counterexamples to the main theorem. The fold at N = 5 doesn't threaten any theorem. ✓

---

## 8. Anomaly Log (Verbatim)

1. **Triangular interval shape anomaly.** While verifying Theorem 3 of EXACT-INTERFACE-FORMS, I computed the triangular lattice axis interval by BFS at D = 2, 3, 4, 8, 16. In every case, R_D ≠ [0,D]^2 and R_D = {(a,b) : 0 ≤ a ≤ D, a−D ≤ b ≤ a}. Verbatim output at D = 4:
   ```
   D= 4, |R|=  25, |square|=  25, |para|=  25
   R == [0,D]^2: False
   R == parallelogram: True
   In R not square: [(0, -4), (0, -3), (0, -2), (0, -1), (1, -3), ...]
   In square not R: [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), ...]
   ```
   The cardinality matches — the parallelogram and the square have the same number of points — but the sets differ. This is the basis for Mismatch #1 and the correction in the executive verdict.

2. **D-range discrepancy.** The interface_forms.py script's loop `for D in range(8, 49, 8)` generates {8, 16, 24, 32, 40, 48}, not all integers from 8 to 48. I ran the whole-boundary formulas at all D from 1 to 48; all pass. Verbatim: "king axis: all D=1..48 checked, all match / king diag: all D=1..48 checked, all match / tri axis: all D=1..48 checked, all match / DONE".

3. **Fold at N = 5 (outside the paper's stated range).** The permutation (0, 2, 4, 3, 1) of Z_5 is step-bounded (|steps| ∈ {1, 2}) with degree 0. The paper's constructive example covers "every even N at least 6" and does not address odd N. This does not conflict with any stated claim.

4. **No other anomalies.** Both scripts ran cleanly with no warnings, no floating-point issues, no uncaught exceptions, and no resource exhaustion. Python environment: standard CPython with numpy. All substrate generation is deterministic via `random.Random(seed)`.

---

*End of debrief. Whatever was found is the finding.*
