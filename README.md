# ball-lens

**Exact results on cone-order intervals, counting geometry, and dimension recovery on discrete substrates.**

Author: **Adam Bishop** (ORCID: 0009-0000-4569-3726) · First public release: 2026-08-01
Text: CC BY 4.0 · Code: MIT · See CITATION.cff

This repository stakes the first proven results of an ongoing research program investigating which physical structures emerge from minimal primitives (a set with a graph metric and a counting measure). **Scope discipline: everything in `papers/` is proven mathematics, independently machine-verified by the scripts in `verification/`. The broader physical program is ongoing and is NOT claimed here.** Internal claim numbers (C-xxx) reference the program's research ledger; the corresponding artifacts will be published as they reach release quality.

## The results staked in this release

1. **Ball-Lens Lemma.** For the pair-relative order a < b iff phi(b) - phi(a) >= d(a,b), with phi(q) = d(x,q) - d(q,y), the order interval between x and y equals exactly the intersection of the two metric balls B(x, D) and B(y, D), D = d(x,y), on any connected graph. Two-line proof; every subsequent result is a corollary.
2. **Universal dimension recovery.** Interval cardinality scales as the lens volume; on any substrate with ball growth c R^n, the log-log slope of interval count against separation converges to n in every direction. Dimension recovery by order-plus-counting is inherited from metric dimension.
3. **Exact lattice closed forms.** King-move (Chebyshev) substrates: N(D) = (D+1)^a (2D+1)^t exactly, with the exact finite-size local-slope correction. Triangular substrates: directional constants are exact rationals (1, 5/4, 31/25), equal to hexagon-lens areas.
4. **Persistent anisotropy theorem.** The counting prefactor is the substrate ball's shape and does not wash out with scale on deterministic lattices; on Poisson random geometric substrates it is isotropic (measured, 2D and 3D).
5. **A derived discrete conservation law.** d(count)/d(tau) = A(S) / kappa(S), with A the interface crossing count and kappa the mean interface in-degree; measured constant and isotropic on the homogeneous random class.

## Verify everything yourself

```
pip install numpy scipy shapely
python verification/ground.py      # replication + closed forms + dimension recovery
python verification/battery1.py    # decoupling proof-check, exact rationals, additivity
python verification/battery2.py    # pair-relativity, 3D random substrates, ordering fractions
python verification/move2.py       # conservation law measurements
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
