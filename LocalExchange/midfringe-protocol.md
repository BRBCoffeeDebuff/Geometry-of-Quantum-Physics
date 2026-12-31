# 68K · Can one half-area loop replace an entire scan of visibility?

31 December 2026 UTC · [Source f0caeb3c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f0caeb3c602cc06d91011942bdfc80d23860ef2c) · [Plan](../RESEARCH_PLAN.md)

## Separate the known minimum from the new question

Retain [68J](manyclocks.md) including the closed absolutely continuous unitary family, normalized trace, fixed equal-area parametrization, fractional mean turn and independent upper bound on the integrated variance of generator rates. At fixed fractional mean and budget ask for the **maximum possible half-area trace modulus**. Include unequal multiplicities, phase crossings, varying eigenvectors and relabelings. No claim of priority.

* [Hörnedal and Sönnerborn, (40)–(42)](https://arxiv.org/pdf/2305.12156#page=8), [Physica Scripta](https://doi.org/10.1088/1402-4896/acf8a2), give the length cost of a closed ray carrying a geometric phase. Apply to the ray of the matrix with normalized Hilbert–Schmidt product. Cauchy–Schwarz immediately gives the minimum variance cost. [Sönnerborn, §III](https://arxiv.org/pdf/2412.12013#page=2), [PRA 111, 052430](https://doi.org/10.1103/PhysRevA.111.052430), addresses the length needed to realize a gate by subspace transport. These set endpoints or phase. They do not by themselves specify an intermediate trace under a nonminimal budget.
* [Parusiński and Rainer, Prop. 3.3](https://arxiv.org/pdf/2603.23056), arXiv preprint, reviews Hoffman and Wielandt (1953) on optimal eigenvalue matching. [Rainer §6](https://arxiv.org/pdf/1111.4475#page=18), [Trans. AMS](https://doi.org/10.1090/S0002-9947-2013-05854-0), treats regularity of normal-matrix spectra. Use local Hermitian phase charts and matching. [68J screen](manyclocks-protocol.md) covers the SU(d) trace boundary, experiments and strong controls. Searches also covered stability refinements, Fourier proofs, magnetic interpolation, later gate bounds and midpoint survival. Retrieved texts and indexing only.

## Before running

Split each unwrapped turn at the midpoint. Charge variation on the two halves and departure from adjacent integer endpoints separately. Try pairing opposite parities to bound the normalized trace, and check whether two constant rates on each half attain the bound. Attack with far integers, arbitrary positive weights for diagonal examples, moving bases, zero winding, common scalar motion, wrong sweep scheduling and a shifted measurement. If a full optimum fails, restrict to the interval tested in 68J. Keep the same $d\ge.49$, $K\le.30$, .015 total bias and false and miss below .001 against an aligned unit fringe. Derive a single signed quadrature threshold before random sampling with Hoeffding. Aim for at least a hundredfold reduction in validation readings excluding calibration. One primary test only. Compare with the 65-point rule and standard coherent interferometry on exactly the same setup.

Check matrix propagation by exponentials, a separate finite increment rate estimate with mesh refinement, and at least 10,000 random endpoint and midpoint configurations. Require $10^{-9}$ for direct identities, five standard errors on grouped simulations, seed 68011. Report failed extensions and the cost of verifying the premise.

## Search log

~~~text
site:arxiv.org closed horizontal curve fixed geometric phase stability excess length near isoperimetric inequality Fubini Study quantum speed limit pure states
site:arxiv.org "geometric phase" "tight" Hörnedal Sönnerborn shortest loop generating geometric phase isoholonomic
site:arxiv.org geometric phase stability near equality quantum speed limit two level systems Mandelstam Tamm near optimal survival probability time intermediate
site:arxiv.org non abelian Wilson loop energy bound traces midpoint holonomy Yang Mills S2 balanced splitting Yang Mills connections on sphere exact holonomy
site:arxiv.org magnetic laplacian circle flux spectral gap Sobolev pointwise interpolation inequality Carlson twisted Fourier half integer Schrodinger
site:arxiv.org quantitative stability horizontal isoperimetric inequality Hopf spheres sub-Riemannian geodesic bottleneck equatorial visibility Fourier loop geometric phase
site:arxiv.org "Yang-Mills" "holonomy" based loop sphere energy bound critical points stability curvature
site:arxiv.org Berry phase "quantum speed limit" phase difference return fidelity lower bound intermediate time phase operator variance geometric phases 2026
site:arxiv.org "geometric phase" near minimal isoholonomic inequality Fourier analysis variance Aharonov Anandan stability geometric phase constraints gate Sönnerborn
site:arxiv.org antipodal half period minimal "geometric phase" shortest curves Bloch sphere stability midpoint survival quantum speed limit
site:arxiv.org "almost" "Mandelstam-Tamm" survival probability near saturation two level stability optimal speed quantum states Fleming bound
site:arxiv.org "Wilson" "eigenphases" bound norm speed Hoffman Wielandt logarithm absolutely continuous unitary path eigenvalues derivative selection theorem
site:arxiv.org sharp stability equality lower bound discrete variance integer valued variable mean fractional part variance minimal adjacent support
site:arxiv.org "isoholonomic inequality" 2026 time tight quantum gates implementation Fourier series
site:arxiv.org absolutely continuous selection eigenvalues normal operators one parameter normal matrices locally Lipschitz Rainer eigenvalues curves
site:arxiv.org phase visibility optimal overlap fixed energy unitary paths eigenphase winding gate trace minimal time phase half way isoholonomic speed stability
site:arxiv.org "Wilson loop" "energy" "trace" inequality curvature  holonomy "sphere" gauge theory Yang Mills minimal action midpoint 2025 2026
site:arxiv.org optimal "geometric phase" intermediate visibility bound overlap closed unitary trace parity winding quantum speed limit fixed mean variance
Hoffman Wielandt variation spectrum normal matrices 1953 theorem DOI eigenvalues
site:arxiv.org "fractional topological" visibility halfway "qudits" visibility SU(d) trajectory maximum entangled curve winding phase near minimum cost trace |overlap|
~~~
