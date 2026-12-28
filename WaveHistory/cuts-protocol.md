# 27B · Can a general cost choose the motion?

28 December 2026 UTC · [Source 29745af](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/29745af5324cd9e99f3c84a231ccd2946e75adc1) · [Quadratic case](join-proof.md)

## Prior work

Investigate a smooth local history cost on a connected space of complete states. Fix only the starting point. If all reversible free-output maps compose as measured, must the optimal paths already follow the locally preferred velocity? What if agreement is only approximate, checked at selected phases, or observed only on rays?

* [Sorrentino, lecture notes, p. 5, Mañé's Lagrangians](https://arxiv.org/pdf/1011.0590#page=5) give the established construction embedding an arbitrary vector field in an Euler–Lagrange flow by squaring the velocity residual. [Liberzon, textbook §2.3.5, free-end condition](https://liberzon.csl.illinois.edu/teaching/cvoc/node32.html) gives zero terminal momentum. [Särkkä and García-Fernández, Theorem 4](https://arxiv.org/pdf/2212.11744#page=5) gives optimal subdivision. These supply the local ingredients. Our starting information is the observed free-output maps, without access to their intermediate minimizers.
* For one interface the cost of the second section acts like a potential tilting the first cost. [Staudt et al., arXiv version, Corollary 2](https://arxiv.org/pdf/2201.08316#page=18) gives uniqueness up to constants of transport potentials in connected smooth settings. Indeed with identity optimal coupling and smooth cost on a compact manifold, two potentials with the same diagonal contact can already be compared this way. Seek a direct bound using **approximate** composition, a calibrated curvature and no ensemble. [Hirsch, Differential Topology, chapter on degrees of maps, §1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/hirschdx.pdf#page=69) gives homotopy invariance of degree.
* [Horstmeyer and Atay, journal article](https://doi.org/10.1016/j.difgeo.2016.06.001), [Propositions 1–2, Eq. 7](https://arxiv.org/pdf/1607.01237#page=6), characterize projection of an already given flow. [Grabowska and Urbański, arXiv version, §3 Eq. 20](https://arxiv.org/pdf/1708.09769#page=6) treat continuous symmetries in Routh reduction. We must distinguish a genuine symmetry from simply failing to observe a variable.
* Checked related work and citations on free terminals, weak KAM, inverse control, proximal mappings, identification of potentials, reduction and dynamical consistency. Some references were available as preprints or excerpts only. No priority inference for combinations of these standard facts.

## Test before calculation

1. Use exact output composition on every subinterval with general smooth strictly velocity-convex costs. Test a finite-interface estimate on a compact state space. Remove injectivity, all-cut access and common phase invariance separately. Keep the comparison with ordinary coherent, reversible phase transport explicit.
2. On a phase circle take unit-length sections, a first segment with unit squared-velocity stiffness and a second with free value equal up to a constant to $0.35(1-\cos(kx))/k^2$. Construct a regular nonnegative history cost for this example. Use $k=1,4,8$, compare numerical minimization and stationarity to $10^{-7}$ radians, and refine phase grids of $32,128,512$ points. Keep the four cardinal probes as the intended sparse check. Test a held-out phase $\pi/16$ and a zero-penalty control. Include a hidden common phase case. Record power at a fixed, calibrated relative quadrature. No new empirical observations.
3. For the $k=4$ example compare the fixed held-out output with unchanged transport, using 20,000 independent unit-bounded readings, seed 270100, 99% coverage and 0.001 absolute calibrated bias per rate. One primary comparison to a known 50% reference with calibration included. State the required angular accuracy and narrow rejection. Preserve the distinction between a bound over the whole circle and evidence at isolated probes.

## Searches

Web and scholarly queries on 28 December 2026 UTC.

~~~text
m2365  inverse calculus variations first order flow minimizes free terminal endpoint all finite horizons positive Lagrangian least squares necessary
m2366  time consistent optimal control varying optimization horizon same trajectories all horizons no terminal cost greedy myopic optimality sufficient necessary autonomous Bellman
m2367  finite horizon control horizon independent optimal feedback identically optimal all horizons free endpoint running cost dynamic programming converse
m2368  "optimal for all horizons" control cost terminal transversality principle time consistency all terminal times
m2369  "a priori" "free" final endpoint Lagrangian action Lax Oleinik minimizing characteristics zero section invariant Hamiltonian constant Tonelli
m2370  Hamilton-Jacobi constant value zero section invariant exact Lagrangian tangent flow minimizing trajectories first order vector field action geometric mechanics Mañé Lagrangian
m2371  Mañé Lagrangian vector field Tonelli squared distance generated flow zero section minimizers Mather sets exact graph velocities
m2372  "zero section" "Hamiltonian" invariant Lagrangian graph constant Hamiltonian flow weak KAM Hamilton Jacobi theorem converse
m2373  "free end" transversality principle of optimality terminal constraint absent natural boundary condition smooth calculus of variations endpoint momentum zero
m2374  minimizing curves projecting to flow semigroup maps free endpoint Lagrangian consistent time horizon optimal curves Ornstein Bellman inverse
m2375  projected flow autonomous lumpability vector field projectability quotient symmetry hidden global phase quantum Hamiltonian dynamics fibre
m2376  minimal action free endpoint cyclic coordinate Routh reduction projected flow global phase U(1) hidden momentum projected variational principle
m2377  "free terminal" calculus of variations consecutive sections cost independent endpoints optimal transport composition semigroup inverse
m2378  independent finite horizon value constant across states free boundary dynamic programming feedback horizon invariant "optimal" cost transport cost c transform
m2379  identity proximal operator constant function approximate proximal map near identity bounded oscillation weakly convex manifold transport
m2380  "proximal" "identity" implies "constant" function prox convex lower semicontinuous optimal map subgradient fixed points
m2381  inverse optimal control finite horizon optimal trajectory observed terminal map composition turnpike Hamilton Jacobi free energy constant scalar non-quadratic
m2382  Mane Lagrangian Sorrentino "vector field" nonnegative minimizers 1011.0590
m2383  Routh reduction cyclic variable invariant Lagrangians zero momentum mechanical connections theorem reduced Lagrangian arxiv
m2384  "exact lumpability" vector fields reduced dynamics Horstmeyer 2016 theorem
m2385  "minimizing" "Mañé Lagrangian" vector fields related projected dynamics weak KAM theory invariant graph
m2386  "proximal operator" "constant" "identity" nonconvex minimization subdifferential Hilbert determination stability error
m2387  "cost" optimal transport identity optimal plan potentials constant squared distance connected metric support uniqueness dual potential
m2388  "proximal map" manifold gradient inverse exponential squared distance bound on subgradient surjectivity proximal envelope compact Riemannian manifold
m2389  Riemannian optimal transport map exp gradient McCann polar factorization theorem compact Riemannian manifold distance squared previous proof unique potential
m2390  proximal operator small displacement bound on gradient lipschitz compact manifold identity V oscillation Hessian limit value functions
m2391  surjective map distance identity less than injectivity radius degree compact Riemannian manifold homotopic to identity surjective proof
m2392  "free endpoint" "total derivative" changing boundary terms Lagrangian Euler Lagrange boundary transversality
m2393  Riemannian manifold compact nonconvex proximal point map surjectivity inverse stability gradient displaced near identity optical Hamiltonian two stages
~~~
