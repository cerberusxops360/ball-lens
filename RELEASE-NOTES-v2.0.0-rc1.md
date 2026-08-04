# Release Notes: v2.0.0-rc1

Author: Adam Bishop (ORCID 0009-0000-4569-3726) | Date: 2026-08-03
Status: release candidate. Final v2.0.0 follows an external review window.

## New papers

- papers/EXACT-INTERFACE-FORMS.md: exact shell and cap closed forms on
  king and triangular lattices (Theorems 1 to 3, vertex-class proofs);
  whole-boundary forms as a computational proposition; ensemble-mean
  isotropy of the cap conversion on rigid-motion-invariant random
  substrates (Theorem 4); the 1+1 volume-collapse corollary to Kim's
  causal-automorphism classification.
- papers/WINDING-IDENTIFIABILITY.md: the identifiability boundary for
  winding on diluted causal cylinders. Not determined over relaxed
  constraint-satisfying assignments (explicit witnesses at heavy
  dilution); determined up to global sign over the faithful class, by
  two universal theorems plus complete per-instance enumeration on the
  30-substrate grid. Boxed open problem: a uniform diluted-class
  theorem.

## Corrected issues

- Theorem 3 interval geometry: an earlier draft described the
  triangular-axis interval as [0, D]^2 in the original coordinates; it
  is the parallelogram {(a, b) : 0 <= a <= D, a - D <= b <= a},
  equivalently [0, D]^2 in the oblique coordinates (a, a - b). Every
  count and formula was unaffected. Correction record kept in the paper.
- verification/interface_forms.py now checks every integer D in 8..48
  (previously six values at step 8), matching the paper's stated range.
- The fold family (WINDING-IDENTIFIABILITY section 6) is stated for
  every N >= 3, not only even N >= 6; counts 12, 16, 24 are stated
  under the f(0) = 0 normalization.
- One confusing cross-reference ("shell as in Theorem 2") now notes the
  count is shared but the geometry differs.

## Cold-review summary

Before this candidate was assembled, the papers and scripts were handed
to an isolated verification session with no access to the authoring
context and instructions to attack rather than confirm. Verdict:
RELEASE-READY-WITH-CORRECTIONS. Every theorem verified line by line;
both scripts reproduced bit-identically across two runs with exit 0;
the overreading attack found every risky claim fenced; one geometric
misdescription found and now corrected (above). The full debrief is
published verbatim in COLD-REVIEW-DEBRIEF.md.

## Post-rc1 correction (2026-08-04)

The day after this candidate was tagged, this program refuted its own
boxed open problem: uniform faithful-class winding rigidity is FALSE, with
machine-verified counterexamples at and below the studied grid's dilution
floor, including a 30-vertex hand-checkable exhibit. All thirty published
certificates stand; what failed was the class-level framing, which read a
five-seed sample as evidence about the class (expected counterexample
count in that sample at the measured rate: ~0.13). The paper is revised
with the counterexample family, a candidate order parameter for the loss
of rigidity, a sharper conditional open problem, and a correction record.
verification/winding_identifiability.py gains section E, which reproduces
the counterexamples from stated seeds.

## Known open problems

- Uniform diluted winding rigidity: RESOLVED NEGATIVE post-rc1 by this
  program (see the correction above). Now open in conditional form: a
  checkable hypothesis H restoring uniqueness, plus the onset and
  proliferation questions for the orbit count m (WINDING-IDENTIFIABILITY
  section 7).
- Symbolic proofs of the whole-boundary forms 18D+8, 12D+8, 8D+6
  (verified computationally for 8 <= D <= 48 only).
- Single-realization concentration of the cap conversion on random
  substrates (isotropy is proved in ensemble mean only).
- Characterization of the Poisson 2D ordering-fraction invariant 0.432.

## What changed from v1

v1 (first public release) contained the Ball-Lens Lemma, the exact
lattice closed forms for interval counts, universal dimension recovery,
and the derived conservation law, with the verification battery. v2
adds the two papers above, a claim-by-claim machine-readable manifest
(verification/MANIFEST.json) pairing every claim with its check and
strength label, two new verification scripts with captured reference
outputs, REVIEWERS.md, the published cold-review debrief, and a light
terminology pass on the v1 paper. No v1 result is retracted or
weakened.

## What reviewers should attack

See REVIEWERS.md for the full target list, reproduction commands, and
reporting protocol. In brief: the completeness of the exhaustive
certifier (the single most load-bearing piece of code), the
identifiability boundary itself, the vertex-class tables, the dihedral
rigidity proof at its N = 5 boundary, and the two-line Ball-Lens Lemma
that everything else stands on. Negative results are welcomed and stay
in the record, credited.
