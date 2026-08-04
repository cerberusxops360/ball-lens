# What each script verifies

- lib.py: distance functions (Manhattan, Chebyshev, triangular; triangular validated against BFS), interval counting with padding-doubling convergence, exact ordering-fraction computation.
- ground.py: replicates 45 independently-produced datapoints exactly; verifies the king closed form to D=400 (2D) and D=60 (3D); triangular axis (D+1)^2 to D=400; extrapolation-based dimension recovery on 9 configurations; exact ordering fractions.
- battery1.py: coordinate-decoupling proof-check (interval = exact box on king); Richardson extrapolation pinning triangular constants to 5/4 and 31/25; additivity at D=200; nested-interval containment test (fails, quantifying pair-relativity).
- battery2.py: pair-relativity escape fractions; 3D Poisson random-substrate dimension and isotropy; 2D Poisson ordering fraction (0.432, scale-stable, distinct from Myrheim-Meyer r(2)=0.5).
- rgg.py / rgg3thick.py: Poisson random geometric substrate isotropy in ensemble mean, 2D and 3D.
- move2.py: the conservation identity dN/dtau = A/kappa on lattices (exact) and Poisson substrates (kappa isotropic in ensemble mean on the homogeneous class; single-realization concentration is a hypothesis, not a theorem; inhomogeneity probe included).
- interface_forms.py (v2, stdlib only): the exact shell and cap closed forms of EXACT-INTERFACE-FORMS.md Theorems 1 to 3 (4D+5 / 12D+5; 2D+3 / 3(2D+1); 2D+3 / 4D+3) at every tested D, plus the whole-boundary computational proposition (18D+8, 12D+8, 8D+6 for 8 <= D <= 48). Exit code 0 only if every check passes.
- winding_identifiability.py (v2, requires numpy): five sections, each stating its search class. A: complete exhaustive enumeration of all faithful (per-level-injective) embeddings on the 30-substrate grid, expecting exactly the signature pair {w, -w} (per-instance proof by finite exhaustion). B: explicit relaxed-class witnesses on the 18 heavy-dilution substrates, re-verified edge by edge, with per-level collision counts (always positive). C: complete enumeration of step-bounded bijections confirming the fold counts 12, 16, 24 at N = 6, 8, 12 (under the f(0) = 0 normalization); the paper's construction extends the family to every N >= 3. D: N-recoverability remark (max level occupancy equals N, 30/30). E: faithful counterexamples, complete enumeration of five substrates at and below the grid floor confirming NON-rigidity with the stated signature counts (the refutation of the uniform conjecture, paper section 7). Exit code 0 only if every check passes.

Continuum check for the triangular rationals (requires shapely): hexagon-lens areas 1.000000, 1.250000, 1.240000.

Claim-by-claim map: MANIFEST.json in this directory pairs every claim in every paper with the check that verifies it and states each claim's strength (proof, computational, witness, or open).

Reference outputs: EXPECTED-OUTPUT-interface_forms.txt and EXPECTED-OUTPUT-winding_identifiability.txt in this directory are verbatim captures of clean runs on the author's machine; diff your run against them. Both end in ALL PASS.
