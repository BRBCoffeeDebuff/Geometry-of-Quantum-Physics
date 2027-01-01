# 80F · Is sixty degrees a true minimum for a smooth memory, or just a limit?

1 January 2027 UTC · [Source db797426](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/db797426b1a082b26b3ff2068ceeb929ad3d2ef4) · [Plan](../RESEARCH_PLAN.md)

## Prior screen

For balanced settings in [80E](middlecap.md), minimize the time integral of the maximum angular speed over smooth area-preserving motions of one sphere, asking only for AA area one quarter. Test a fast periodic Hamiltonian shear tapered near the poles. Determine independently if equality in the middle cap argument is possible for smooth boundaries.

* [Ambrosio and Figalli, Theorems 5.2–5.3](https://arxiv.org/pdf/math/0701848#page=19), [journal](https://doi.org/10.1007/s00205-008-0189-2), address relaxation of incompressible motion under quadratic action. Their equality theorem for the distance in dimension at least three does not give a smooth recovery theorem for this maximum-speed question in dimension two.
* [Mitchell and Meiss, SIAM](https://doi.org/10.1137/16M1107139), [Eqs. (6)–(7)](https://arxiv.org/pdf/1701.05620), use sinusoidal shears in finite-time mixing maps. [Yao and Zlatoš, Theorems 1.2–1.4](https://arxiv.org/pdf/1407.4163#page=3) consider incompressible mixing with bounds on spatial derivatives in planar domains. Here the target is one hemisphere overlap, and high spatial derivatives are deliberately permitted.
* [Polterovich and Shelukhin, arXiv:2610.31940](https://arxiv.org/abs/2610.31940), abstract and §1, study equators on the sphere with Hofer's metric. That metric charges oscillation of the Hamiltonian. Our cost uses maximum velocity, involving its spatial derivative. Neither general mixing nor the equator distance immediately answers this cap event. Related causal and relaxed paths are screened in [80E](middlecap-protocol.md).
* Partial indexed literature and citation scan, including preprints and journal excerpts. No earlier exact constant located for this target and norm. The methods are standard and priority is unestablished.

## Test plan

Compare one deterministic smooth Hamiltonian sphere memory with the ideal independent balanced pair and the rigid 90 degree rotation. Require a proof covering the whole field including polar closure, signed rates, the second half motion, the cost of angular return flow and the two independent labels. An exact smooth counterexample at 60 degrees would disprove nonattainment. A gap uniform over all smooth controls would refute approximation. Preserve the failure case of one low harmonic or a finite-width strip without a compensating change of duration.

Check a smoothed alternating shear by quadrature and its area formula at two resolutions. Compute conservative global speed ceilings with a shrinking collar and increasing strip count. Independently integrate material trajectories under the Hamiltonian with the closing flow, using a tractable fixed smoothing case, and compare with the exact target. Check conservation, a reversed flow, and a deliberately omitted closing term. Use seed 80006. At least 150,000 sampled points for the midpoint geometry and a separate direct flow on a smaller mesh or random sample with step refinement. Require .006 agreement for sampled overlap, .00001 for converged quadrature and .0001 coordinate agreement on step refinement for direct interior checks. These are checks of a construction. Apply the existing 80E rejection rule only under its assumptions. No independent test of quantum physics is claimed.

## Search log

~~~text
site:arxiv.org smooth area preserving incompressible flows sphere passive scalar optimal transport binary mixing bounded velocity sharp sequence L infinity speed minimization circle Hamiltonian displacement caps z shear high frequency
site:arxiv.org approximation generalized incompressible flow by smooth incompressible flows Shnirelman two dimensions gap relaxed L infinity action minimal distance diffeomorphisms
site:arxiv.org incompressible flow generalized solution two dimensions minimizers cannot approximate by diffeomorphisms cost Shnirelman Brenier topology smooth
site:arxiv.org nonattainment least action smooth diffeomorphisms generalized flows planar Hamiltonian approximating microstructure relaxation two phase area-preserving map sharp bound
site:arxiv.org Hamiltonian "sphere" "equator" Hofer energy displacement equal area discs cost latitude curve intersections strips sharp area under bounded velocity
site:arxiv.org area-preserving shear flow passive scalar mixing optimal control lamination jets alternating stripes high frequency shear bounded velocity sharp speeds scalar binary
site:arxiv.org geometric mixing optimal stirring shear stripe initial vertical periodic velocity sine time nonattainment control speed constraints
site:arxiv.org "incompressible" "mixing" "velocity" piecewise horizontal strips shifts shear flow alternating jets lower bound signed flux maximal mixing sharp
site:arxiv.org Hofer distance equators Lagrangian length Lipschitz Hamiltonian L∞ velocity bounded speed metric area symmetric difference intersection circle
site:arxiv.org "L-infinity" diameter diffeomorphisms volume preserving right invariant metric speed L^infty torus sphere supremum length displacement nondegenerate
site:arxiv.org variational relaxation incompressible 2D Euler minimum time bounded speed velocity alternate microstructure mixing layers sharp rearrangement flows
site:arxiv.org "optimal mixing" passive scalar speed max bound "relaxation" minimal time incompressible flows Gebhard sharp 2026 follow-up
site:arxiv.org horizontal shear "mixing" two phases stirring strips optimal mixing rates optimal shear map cut-off stream function smooth incompressible advection
site:arxiv.org "geometric mixing" optimizing shear flow bounded velocity initial scalar step striped data universal mixers
site:arxiv.org "equators" "sphere" Lagrangian intersections flux hemisphere area equal displace diffeomorphism infinitely many Hofer norm 2026 Khanevsky
site:arxiv.org relaxation gap incompressible diffeomorphisms Euler generalized paths dimension two measure preserving flows approximation recent developments action Brenier Shnirelman
site:arxiv.org "bounded speed" "incompressible" deterministic recovery sequences generalized motion two colors pointwise speed mixing limits layer moving interface spherical geometry
site:arxiv.org "minimum time" squeezing spherical cap area exchange qubit threshold incompressible classical memory energy Hamiltonian coherent correlations finite speed sphere
site:arxiv.org smooth Hamiltonian displacement of equator by velocity amplitude lower bound maximum ray distance subsets sphere field oscillation angular segment
site:arxiv.org passive scalar perfect mixing finite time bounded velocity Yao Zlatoš cellular flow stream function truncation shear approximation disjoint slit
~~~
