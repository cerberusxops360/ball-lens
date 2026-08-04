# ball-lens

**Exact results on cone-order intervals, counting geometry, and dimension recovery on discrete substrates.**

Author: **Adam Bishop** (ORCID: 0009-0000-4569-3726)
Current: **v2.0.0-rc1**, a release candidate under external review · First public release: v1.0.0, 2026-08-01
Text: CC BY 4.0 · Code: MIT · See CITATION.cff

> GitHub still shows v1.0.0 as the latest release because v2.0.0-rc1 is
> deliberately flagged as a pre-release: it has not yet been through
> independent human review. Results 6 and 7 below, both new papers, the
> published cold review, and REVIEWERS.md are all in v2.0.0-rc1. Read
> that one.

This repository stakes the first proven results of an ongoing research program investigating which physical structures emerge from minimal primitives (a set with a graph metric and a counting measure). **Scope discipline: everything in `papers/` is proven mathematics, independently machine-verified by the scripts in `verification/`. The broader physical program is ongoing and is NOT claimed here.** Internal claim numbers (C-xxx) reference the program's research ledger; the corresponding artifacts will be published as they reach release quality.

## The results staked in this release

1. **Ball-Lens Lemma.** For the pair-relative order a < b iff phi(b) - phi(a) >= d(a,b), with phi(q) = d(x,q) - d(q,y), the order interval between x and y equals exactly the intersection of the two metric balls B(x, D) and B(y, D), D = d(x,y), on any connected graph. Two-line proof; every subsequent result is a corollary.
2. **Universal dimension recovery.** Interval cardinality scales as the lens volume; on any substrate with ball growth c R^n, the log-log slope of interval count against separation converges to n in every direction. Dimension recovery by order-plus-counting is inherited from metric dimension.
3. **Exact lattice closed forms.** King-move (Chebyshev) substrates: N(D) = (D+1)^a (2D+1)^t exactly, with the exact finite-size local-slope correction. Triangular substrates: directional constants are exact rationals (1, 5/4, 31/25), equal to hexagon-lens areas.
4. **Persistent anisotropy theorem.** The counting prefactor is the substrate ball's shape and does not wash out with scale on deterministic lattices; on Poisson random geometric substrates it is isotropic (measured, 2D and 3D).
5. **A derived discrete conservation law.** d(count)/d(tau) = A(S) / kappa(S), with A the interface crossing count and kappa the mean interface in-degree; measured constant and isotropic in ensemble mean on the homogeneous random class, and now EXACT on lattices: see result 6.
6. **Exact interface counts and conversion factors** (v2, `papers/EXACT-INTERFACE-FORMS.md`). Shell and cap counts in closed form at every D on king and triangular substrates (caps 12D+5, 3(2D+1), 4D+3; conversions to 3, 3, 2), with a symmetry proof that the conversion is direction-independent in ensemble mean on rigid-motion-invariant random substrates (single-realization concentration is a stated hypothesis, not a theorem), and an elementary corollary to Kim's classification: the volume element collapses the infinite-dimensional 1+1 causal group to Poincare(1,1).
7. **An identifiability threshold for winding on diluted causal cylinders** (v2, revised, `papers/WINDING-IDENTIFIABILITY.md`). Over arbitrary edge-constraint-satisfying assignments, winding is provably NOT determined (explicit witnesses on all 18 heavy-dilution grid substrates). Over faithful per-level-injective embeddings it is determined up to one global sign on every certified substrate of the 30-substrate grid (universal theorems on two subclasses plus complete exhaustive certificates), and provably NOT determined on the diluted class generally: this program refuted its own uniform conjecture the day after release, with machine-verified faithful counterexamples at and below the grid's dilution floor, including a 30-vertex hand-checkable exhibit. In every non-rigid instance the reflection symmetry survives and the failure is structured (a candidate order parameter m counts winding classes modulo reflection). The correction is recorded in the paper; the conditional problem (a hypothesis H restoring uniqueness; onset and proliferation of m) is the boxed OPEN PROBLEM.

## How this work is governed

The research program behind these results keeps append-only records: stakes
filed before work runs, tests that can be declared void, adversarial review
before release. Those records are published as a companion repository,
[program-record](https://github.com/cerberusxops360/program-record), so the
method can be checked rather than taken on trust. It includes a test of this
program's own that was declared void after executing flawlessly, and the
review that found an error in one of the theorems published here.

## Reviewers: start at REVIEWERS.md

It lists the claims most worth attacking, the known weak joints, how to
report a counterexample, and the standing commitment that negative
results are welcomed and remain in the record. For what changed in this
release, see RELEASE-NOTES-v2.0.0-rc1.md; the pre-release cold review
that gated it is published verbatim in COLD-REVIEW-DEBRIEF.md.

## What this release is and is not

This release presents self-contained mathematical results arising from
the program: exact interval and interface-count formulas, and a sharp
identifiability boundary for winding on finite causal cylinders. It does
not establish a physical theory. Proofs, exhaustive certificates,
explicit counterexamples, and open problems are included for independent
review, with every claim's strength stated in
`verification/MANIFEST.json`.

## Verify everything yourself

```
pip install numpy scipy shapely
python verification/ground.py                    # replication + closed forms + dimension recovery
python verification/battery1.py                  # decoupling proof-check, exact rationals, additivity
python verification/battery2.py                  # pair-relativity, 3D random substrates, ordering fractions
python verification/move2.py                     # conservation law measurements
python verification/interface_forms.py           # exact shell/cap/boundary forms (v2)
python verification/winding_identifiability.py   # certificates, witnesses, folds (v2)
```

`results/GROUND-TRUTH-LOG.md` records the full measurement session, including one falsified expectation of the author's own (nested-interval containment fails, quantifiably, because the order is pair-relative) — kept in the record deliberately.

## Method statement

This program operates under a locked research charter whose standards include: no concept admitted as fundamental if it can emerge from something simpler; every derivation must attempt to invalidate itself; adversarial predictions are staked before results exist; and defective tests are voided rather than reinterpreted. Contradictions are treated as discoveries.

## Serialized copies and provenance

Git guarantees every clone of this repository is byte-identical; that is the integrity model, and the release tags plus the OpenTimestamps proof in `provenance/` (a Bitcoin-anchored timestamp of the release commit hash) constitute the public priority record, verifiable with `ots verify` against any Bitcoin node, independent of GitHub or the author.

For distribution as a document, a serialized PDF of the proofs note is available: each download carries a unique serial (visible in the footer, embedded in the metadata) recorded in the program's provenance ledger.

- Download: <https://tb-serial.spring-term-f73b.workers.dev/d/ball-lens>
- Verify a copy's serial: `https://tb-serial.spring-term-f73b.workers.dev/verify/<serial>`

The repository is the canonical source; serialized PDFs are typeset copies of `papers/BALL-LENS-LEMMA.md` for citation and sharing.

## Priority and attribution

These results, their proofs, and the verification code are the original work of Adam Bishop. This repository and its release tags constitute the public timestamp. A DOI-minted archival release (Zenodo) accompanies the first tag. Prior-art notes: the classical Alexandrov interval of Minkowski causal order is a two-cone intersection, and interval-based dimension estimators exist in causal set theory (Myrheim; Meyer); the results here concern a different construction (a pair-relative order from a graph-metric potential on arbitrary discrete substrates), whose interval is shown to be a metric-ball lens exactly, with exact lattice forms. Measured ordering fractions of this construction are shown to be DISTINCT from the causal-set estimator's values, including on Poisson substrates; no causal-set correspondence is claimed.
