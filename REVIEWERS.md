# For Reviewers

This repository wants to be attacked. This file tells you where to aim,
what the author already knows is weakest, how to reproduce everything,
and what happens to negative results (they stay in the record, credited).

## The claims most worth attacking

In descending order of value to the program if you break them:

1. **The identifiability boundary** (papers/WINDING-IDENTIFIABILITY.md).
   The claim: winding is determined up to global sign over faithful
   per-level-injective embeddings on every substrate of the studied
   grid, and provably NOT determined over arbitrary constraint-satisfying
   assignments. The strongest attack: exhibit a faithful nondegenerate
   embedding of any grid substrate whose winding functional is not the
   labeled one or its reflection. The enumeration claims to be complete,
   so any such example refutes Theorem 3's implementation, not just a
   corollary.
2. **Completeness of the exhaustive certifier** (Theorem 3 there). Read
   verification/winding_identifiability.py, function certify. If the
   backtracking skips any branch a faithful embedding could occupy, the
   30/30 certificates are void. This is the packet's single most
   load-bearing piece of code.
3. **The cap-count closed forms** (papers/EXACT-INTERFACE-FORMS.md,
   Theorems 1 to 3). The proofs are vertex-class tables; check that the
   classes are disjoint, exhaustive, and correctly counted. A single
   off-by-one breaks a theorem the program uses downstream.
4. **The Ball-Lens Lemma** (papers/BALL-LENS-LEMMA.md). Two lines.
   Everything else in this repository is downstream of it. If the two
   lines are wrong, everything is.
5. **The dihedral rigidity proof** (WINDING-IDENTIFIABILITY, Theorem 2)
   at its boundary: N = 5. The triple-onto-triple argument is claimed
   for N >= 5; check the intersection step there specifically.
6. **The fold counts** (section 6 there): 12, 16, 24 at N = 6, 8, 12,
   under the f(0) = 0 normalization, by claimed complete enumeration.
   Cheap to check independently.

A precedent for what a successful attack looks like: the pre-release
cold review (COLD-REVIEW-DEBRIEF.md, published verbatim) caught a
geometric misdescription in Theorem 3 of the interface paper by direct
computation. That is the standard this repository invites.

If you want to attack the process rather than the mathematics, the
program's governance records are public at
https://github.com/cerberusxops360/program-record, including a test of
the author's own that was declared void after running flawlessly. Its
AUDIT.md asks the same favour this file does, aimed at the method.

## Known weak joints (the author's own list)

- **Whole-boundary formulas** (EXACT-INTERFACE-FORMS, computational
  proposition): verified only for 8 <= D <= 48; no symbolic proof is
  included. A derivation or a counterexample beyond the range would both
  be accepted gratefully.
- **Ensemble versus realization** (Theorem 4 there): isotropy is proved
  in expectation only. Single-realization concentration is an open
  hypothesis supported by measurement. Do not let any summary of this
  repository say "the conversion is direction-independent" without the
  ensemble qualifier; if you catch such a statement anywhere in these
  materials, report it as a defect.
- **The 1+1 volume-collapse corollary** (section 4 there): elementary
  given Kim's classification, and the author has not located it stated
  explicitly. If you know a prior statement, the correct outcome is a
  citation, and reports to that effect are welcome.
- **The uniform diluted-class theorem is OPEN** (the boxed problem,
  WINDING-IDENTIFIABILITY section 7). The grid result is per-instance
  exhaustion, deliberately not claimed as universal. Solving the open
  problem in either direction is the single most valuable contribution
  an outside mathematician can make here.
- **Worst-case complexity of the certifier** is exponential; it is fast
  on the studied grid. Substrates that defeat it in practice would be
  interesting in themselves.

## Reproduce everything

```
pip install numpy scipy shapely
python verification/ground.py                    # lemma, closed forms, dimension recovery
python verification/battery1.py                  # decoupling, exact rationals, additivity
python verification/battery2.py                  # pair-relativity, 3D random, ordering fractions
python verification/move2.py                     # conservation-law measurements
python verification/interface_forms.py           # cap/shell/boundary exact forms
python verification/winding_identifiability.py   # certificates, witnesses, folds, N-check
```

Every substrate is regenerated deterministically from integer seeds
stated in the scripts and in verification/MANIFEST.json, which maps
every claim in every paper to the check that verifies it and states
each claim's strength (proof, computational, witness, or open). The
last two scripts exit 0 only if every check passes.

## How to report a counterexample

Open an issue on this repository (or contact the author directly) with:

1. the claim attacked, by MANIFEST.json id;
2. the explicit object: for substrate claims, the (N, T, p, seed) tuple
   or an explicit edge list; for embedding claims, the assignment
   itself; for proof defects, the exact line and the gap;
3. a script or command sequence that exhibits the failure from a clean
   checkout, if computational.

Reports that survive verification will be recorded in this repository
with attribution, whether or not they are fatal to the claim attacked.

## Standing commitment

Negative results are welcomed and will remain in the record. This
program's own history is the precedent: its ledgers retain a voided
test, falsified expectations of the author's, dead ends with named
failure mechanisms, counterexamples to its own conjectures (the fold
bijections), and corrections to its own evidence claims. A refutation
you supply will be treated the same way: verified, recorded, credited,
and left standing. The objective is not to be right; it is to find out.
