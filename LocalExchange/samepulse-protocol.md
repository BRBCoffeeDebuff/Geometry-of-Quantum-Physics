# 89U · Does passing the sum projection force two independent mixed photons close to a common pulse?

2 January 2027 UTC · [Source 92b18fed](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/92b18fedefbc28c458423ca3156e1673fff3877f) · [Plan](../RESEARCH_PLAN.md)

## Scope after the prior screen

Keep $d$ consecutive lines and independently verified flat one-photon spectra. Test the product $\rho\otimes\sigma$ with the normalized coherent projection $P$ of [89T](pairarrival.md), conditional on any one common time translation. States may be mixed and different. Ask for a dimension-independent finite link between the rejection probability and average infidelity to one common affine pulse. No shared environment carrying unmodelled correlations. Also ask for the sharp limiting coefficient among pure inputs and among all independent inputs.

* Exact accepted products are already [Bhat, Theorems 1–3](https://arxiv.org/pdf/quant-ph/0409032#page=3). See the [89T screen](pairarrival-protocol.md) for local readout and optical assumptions. A pure input forms a rank-one matrix. Passing projects it onto matrices constant on each anti-diagonal. [Knirsch, Petz and Plonka, Linear Algebra Appl. (2021), Thm. 3.1](https://arxiv.org/pdf/2004.11099#page=7), [DOI](https://doi.org/10.1016/j.laa.2021.07.004), optimize the nearest rank-one Hankel approximation. The gap here is an inverse estimate from the unstructured Hankel projection loss to a common unit-modulus ratio, including nonidentical density matrices.
* [Nicola, Riccardi and Tilli, Duke Math. J., Thm. 4.1](https://arxiv.org/pdf/2412.10940#page=10), [DOI](https://doi.org/10.1215/00127094-2025-0070), and the later [elementary treatment, Thm. 2.2](https://arxiv.org/pdf/2512.04245#page=4) bound distance to symmetric coherent states from a convex functional deficit. Their spin orbit has binomial weights, different from this finite flat orbit. See also the [2026 homogeneous polynomial treatment](https://arxiv.org/abs/2603.14568). [Melentijević, public v4, Thm. 5](https://arxiv.org/pdf/2508.01939#page=4) treats a related Hardy-space stability problem. The infinite Hardy convolution at total $s$ has weight $1/(s+1)$. In the finite pair projector the weight turns around after $s=d-1$.
* [89K](resplit.md) gives the inverse and eigenvalues of the scalar conditional-mean operator for a uniform split. [89S](brightlimit.md) is available for a **single** repeated scalar phase family. Search covered extensions, nearby quantum tests, time-frequency optics, extremal analytic functions, and rank-one Hankel approximation. Public texts and indexed publication records, without exhaustive access. No priority claim.

## Predeclared bounds and controls

Set $r=1-\max_\theta\langle t_\theta|(\rho+\sigma)/2|t_\theta\rangle$ for the flat shifted template and $\epsilon=1-\operatorname{Tr}(P\rho\otimes\sigma)$. Try to prove $r\le1.03\epsilon$ at $\epsilon\le10^{-4}$, and $r\le0.78\epsilon$ there if both inputs are pure. Test candidate limiting slopes 1 and $3/4$ respectively. Try to disprove by disabling diagonals, assuming independent random delays, forgetting the common fit slope, injecting purity loss into the hardest direction or using correlated copies. Keep a control with the unweighted frequency converter instead of the normalized projection. A single large phase error is allowed.

Check with directly formed density matrices and a separate purifying-vector calculation. Compare an independent angular search with an analytic grid allowance and verify the conditional-average eigenvalues. Absolute tolerance $10^{-9}$ for probabilities and normalized identities. Use dimensions 3, 4, 8 and 17, reserve 2 and 41. Sample generic and nearly aligned spectra, opposite slopes, quadratic chirps, linear rotations into an unobserved degree of freedom, and a nonperturbative failure case. Seed 89021. Refine angular resolution separately from the amplitude of perturbations. No statistical interpretation of the grids.

Prospective primary upper-limit exercise, independent triggers and a calibrated rejection flag on all attempts. Use 100,000 triggers, lower detection efficiency 0.80, bound 0.00001 absolute on residual probability errors after accounting for bad inputs and missed flags. Give a one-sided 0.005 bound after zero flags. State what can be inferred without trusting a product or a stable source, and the cost of measuring the needed projector. Other cases are mathematical controls.

## Search log

~~~text
site:arxiv.org near extremizers weighted convolution reciprocal number representations sum two copies discrete Carleman inequality Cauchy product polynomials stability geometric progressions
site:arxiv.org sharp stability Carleman inequality Hardy Bergman space quantitative reproducing kernels extremizers coherent states SU(1,1)
site:arxiv.org generalized Wehrl inequality stability coherent states discrete SU(1,1) Hardy phase Bergman Carleman mixed states quantitative extremisers
site:arxiv.org quantitative stability generalized Wehrl inequality Husimi transform coherent states SU(2) symmetric two copy projectors product pure states mixed
site:arxiv.org "Carleman" "stability" Hardy space discrete convolution norm extremizers reproducing kernels Burbea finite dimension Hardy-Littlewood Bergman
site:arxiv.org "Hankel" "stability" rank one near product vectors geometric sequences exponential sums closest Hankel matrix projection estimate
site:arxiv.org "nearest rank-one Hankel matrix" exponential geometric sequences projection Cadzow algorithm stability constants
site:arxiv.org rank one Hankel matrices quantum information entangled product states Bhat subspace quantitative distance product states overlap
site:arxiv.org entanglement verification geometric distance from maximal completely entangled subspaces overlap symmetric coherent rational normal curve separability modulus monomial product Haar
site:arxiv.org quantum coherent state testing Gaussian states stabilizer coherent test two copies product test sharp gap approximation projection subspace classification spin coherent optimal polynomial relation
site:arxiv.org one-photon mixed density operator sum frequency generation projection purity Hilbert Schmidt overlap conditional phases two independent copies spectral matching
site:arxiv.org "projection" "Carleman" inequality "Hardy" stability inverse Cauchy product norms coefficient convolution finite polynomials near extremizers
site:arxiv.org stability Gowers U2 Hilbert valued functions matrix-valued inverse stability approximate characters intervals Young inequality vector valued phase
site:arxiv.org estimating fidelity pure state product from symmetric projection two different states swap test purity maximal eigenvalue
site:arxiv.org "sum frequency" spectral purity entangled photons time-frequency modes optimum product wavefunctions overlap Schmidt coefficient efficiency separable distinguishability
site:arxiv.org nonasymptotic stability exponential curves Hankel low rank matrices rank 1 geometric sequences approximate conditions Pexider equation interval Freiman homogenity
"quantitative" "Wehrl" stability SU(2) coherent states pure mixed norms Frank Nicola Tilli arxiv inequality
site:arxiv.org "stability" Wehrl SU(N) mixed coherent states inequality quantitative 2025 generalized Lieb
site:arxiv.org "sharp stability" "Wehrl" symmetric product Carlen coherent states Husimi generalized Wehrl SU(N) sharp inequalities 2026
site:arxiv.org "stability" Hardy "Bergman" coherent states weighted Bergman reproducing kernel Hardy Kulikov quantitative stability contractive inequalities 2025
site:arxiv.org geometric "Hardy space" Carleman "extremal" stability Kulikov contractive inequalities unit disk stability Burbea 2026
"Hankel matrix" "rank-one" best approximation exponential vector geometric sequences error bound Frobenius norm Cadzow poles
"rank one" "Hankel matrices" stability approximation Frobenius projection nearest geometric exponential finite stability Cadzow arxiv
site:arxiv.org "geometric sequence" "Hankel" "rank-one" projections Cadzow nearest singular vectors optimization single complex exponential
site:arxiv.org "optimal" "rank-1 Hankel" projection exponential singular values matrices Frobenius norm
site:arxiv.org two copies coherent states spectral gap coherent Wehrl quantum tomography optimal verification spin SU(2) unitarily invariant
site:arxiv.org approximate "exponential" functional equation restricted interval L2 almost multiplication curves approximate Pexider quantitative stability
site:arxiv.org "Carleman's inequality" Hardy Bergman stability exponents Poincare extremal analytic inequalities 2026
site:arxiv.org "quantitative stability" "Hardy spaces" contractive embeddings Bergman Frank Lieb Weiss Wehrl coefficient
site:arxiv.org lower bound Hilbert Schmidt distance product state invariant under sum frequency projection separable bound rank one Hankel optimal stability 2026
site:arxiv.org "Carleman inequality" "reproducing kernels" "Kulikov" quantitative Hardy spaces 2026 Melentijevic
site:arxiv.org angle between structured matrices Hankel rank-one singular values near singularity uniform bound transversality Cadzow discrete Hankel
"Optimal Rank-1 Hankel Approximation of Matrices" journal published DOI
"The Wehrl-type entropy conjecture" symmetric SU(N) equality stability publication DOI 2025 Nicola
site:arxiv.org "Bhat" "product vectors" entangled subspace mixed states closest product approximation norm quantitative moment curve 2025
site:arxiv.org "coherent states" "two-copy" testing projection on symmetric tensor coherent projective variety orbit optical stability phase 2026
site:arxiv.org "product state test" "geometric measure" angular pure matrix state projected symmetric 2025 Harrow Montanaro near-extremizer bounds
site:arxiv.org Hardy Carleman stability polynomials coefficient space inequality product geometric sequences truncated Hardy norm Cauchy multiplicative Hankel rank approximation 2025
~~~
