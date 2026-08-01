# What each script verifies
- lib.py: distance functions (Manhattan, Chebyshev, triangular; triangular validated against BFS), interval counting with padding-doubling convergence, exact ordering-fraction computation.
- ground.py: replicates 45 independently-produced datapoints exactly; verifies the king closed form to D=400 (2D) and D=60 (3D); triangular axis (D+1)^2 to D=400; extrapolation-based dimension recovery on 9 configurations; exact ordering fractions.
- battery1.py: coordinate-decoupling proof-check (interval = exact box on king); Richardson extrapolation pinning triangular constants to 5/4 and 31/25; additivity at D=200; nested-interval containment test (fails, quantifying pair-relativity).
- battery2.py: pair-relativity escape fractions; 3D Poisson random-substrate dimension and isotropy; 2D Poisson ordering fraction (0.432, scale-stable, distinct from Myrheim-Meyer r(2)=0.5).
- rgg.py / rgg3thick.py: Poisson random geometric substrate isotropy, 2D and 3D.
- move2.py: the conservation law dN/dtau = A/kappa on lattices (exact) and Poisson substrates (kappa isotropic on the homogeneous class; inhomogeneity probe included).
Continuum check for the triangular rationals (requires shapely): hexagon-lens areas 1.000000, 1.250000, 1.240000.
