# 72O · Do two laboratories need infinitely many sharp readings to fix the shared gain?

1 January 2027 UTC · [Source dee582cc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dee582cc05f512bcd7e9a1893ae05214ef431528) · [Plan](../RESEARCH_PLAN.md)

## Minimal proposed step and prior work

Keep [72N](tworegions.md) with one separating vacuum for the joint algebra. Replace the normal product premise by a trivial intersection of the commuting local algebras. Compare the real spaces obtained by applying each region's self-adjoint operators to the vacuum and closing in vector norm. Does a common vector imply common bounded observables? If so, try two routes to the shared gain vector. Use only second and fourth **readout moments**, including samples of different sizes across regions. Separately use a single nonzero field bracket per region with local noisy meters calibrated on the vacuum vector. Test the need for higher moments or sharp extensions. Identify which conditions involve actual frequencies and which require vector control. Seek a rare-tail counterexample to agreement only at matched sample sizes.

* [Werner, Eq. (1) and following](https://arxiv.org/pdf/quant-ph/9910077#page=1), arXiv note, treats EPR doubles in commuting algebras. [Ozawa, Thm. 3.1](https://arxiv.org/pdf/quant-ph/0501081#page=7), [Ann. Phys.](https://doi.org/10.1016/j.aop.2005.08.007), gives equality of all bounded functions on a vector for perfectly correlated observables. Here no individual observable realizing the limiting vector is given. First establish equality in a pair of real closures.
* [Standard subspaces, Sec. 3.2](https://arxiv.org/pdf/1909.12809#page=8), [CMP](https://doi.org/10.1007/s00220-020-03755-8), reviews the real subspace and symplectic complement construction. See [72C](largerscale-protocol.md) for domains and [71A](onemeter.md) for earlier unsharp probe calibration. We will give the needed approximation argument rather than assume proximity in a graph norm.
* [Beigi, Thm. 5 and common data discussion](https://arxiv.org/pdf/1210.1689#page=9), [JMP](https://doi.org/10.1063/1.4818985), and [Gaussian maximal correlation, Appendix A](https://arxiv.org/pdf/2303.07155), [PRA](https://doi.org/10.1103/PhysRevA.108.062419), concern correlations under local processing. The distinction here is convergence to a **fixed vector** versus near-perfect correlation for observables that keep changing.
* Searches included affiliated operators, measured commutators, realizability of local fields, central extensions, uniform integrability, quadratic variation and EPR correlations. Selected theorem locations and abstracts reviewed. No exhaustive forward citation access. The closure result may be a standard corollary of real subspace theory. No priority claim.

## Registered controls

Test two normalized commuting laboratories on the mean-one two-scale example of [72N](tworegions.md). For reported quadratures with independent additive noise variance .04 consider the average square minus .04. Predict means, variances and cross moments from second and fourth powers alone. Use both common and independent v, and batch lengths n versus 2n with n at 1, 8 and 32. Use seed 72015. Compare explicit sampling with exact moments, an independently integrated one-packet Gaussian and one deliberately broken model. Retain a count of every trial. At n=32 only and 20,000 independent batches reject independent gains for a centered cross moment above .40. Allow .05 absolute bias. Derive a conservative risk bound under the fully specified finite Gaussian alternatives, targeting both errors below .001. A 2,000-batch check is illustrative. Use five theoretical standard errors plus $10^{-5}$ for sample diagnostics. Independently calibrate normalization, cross-talk, temporal jitter, losses, blank subtraction and large-value clipping. A finite correlation is not a test of a universal factor axiom.

For the field bracket compare the truncated commutator on the vacuum to explicit matrices of two oscillator quadratures in two gain sectors. Check signs, zero pairing, calibration noise, cutoff dependence and vacua with different second moments of the gain. Seek $10^{-9}$ accuracy in the refined finite computation. Keep the difference between ordinary stochastic detector noise and vector-valued calibration. If only moments imply the scalar condition under extra uniformity, mark it explicitly.

## Search log

~~~text
vacuum uniqueness ergodicity central decomposition quantum field theory independent laboratories split shared random scale fourth moments Wick polynomials Gaussian covariance variance estimator de Finetti exchangeable
quantum field theory Gaussian mixture central decomposition fourth moments smeared fields scale Wick truncated moments local vacuum reconstruction Reeh Schlieder
sample variance realized volatility stable convergence conditionally Gaussian mixture common variance mean square finite fourth moments uniform integrability empirical charge split
estimating common variance from initial segment infinitely many observables faithful product state absolute continuity split property quantum probability law of large numbers normal
finite moment quantum field local POVM calibration operator vector convergence truncation unbounded measurements two remote statistical independence form domain
uniform integrability weak convergence equal second moments spike counterexample vanishing probability mass escaping moments high tails quantum measurements
partial sum squared correlated Gaussian variables general covariance quadratic form effective rank trace A squared variance formula Isserlis 1918
causal local measurements approximate squares field Gaussian positive operator valued quadrature variance measurement quantum field theory intrinsic noise Fewster 2025 2026
intersection standard real subspaces von Neumann algebras tensor product split property Reeh Schlieder closure self-adjoint vectors intersection trivial
maximal correlation coefficient quantum states faithful observables L2 unbounded quantum maximal correlation split product state shared randomness perfect correlations Beigi
maximal correlation faithful commuting operator algebras correlation bound real subspaces type III split property unbounded observable intersection algebraic quantum field
unbounded affiliated operators same vacuum vector separating selfadjoint standard subspace Tomita approximation real subspaces closure Hermitian affiliation Borchers
quantum maximal correlation Gaussian states infinite dimensional 2024 common data extraction Beigi Etesami unbounded observables dichotomy
perfect correlations quantum probability Ozawa unbounded observables state joint probability normal algebra spectral projections equality
Cauchy sequence bounded Hermitian operators vacuum vectors closed real subspace affiliated symmetric operator von Neumann algebra standard form Tomita theorem
A characterization of quantum maximal correlation coefficient by common data shared random variables finite moments equivalence singular measures Gacs Korner
relative entropy Hilbert spaces normal faithful common almost surely same functions tensor product measurable independence common part zero maximal correlation Hilbert space Witsenhausen
AQFT H(M) H(N) "intersection" standard subspaces "commuting" closure real subspace cyclic separating vacuum nets duality von Neumann
"intersection" "real subspaces" "commuting" von Neumann algebras hermitian vector Tomita relative commutant trivial modular localized subspace
"intersection" standard subspaces "affiliated" commuting von Neumann algebra common vector selfadjoint Tomita Longo H intertwiners
von Neumann algebras closure in L2 faithful state intersection commuting pair bounded functional calculus common observables
EPR doubles general von Neumann algebra common operator correlation Werner 1999 unbounded singular states uniqueness partners centralizer
canonical commutator center generalised free field locality two smeared observables overlap nontrivial center common self-adjoint affiliated operators observer field quantum vacuum factor
local measurement first moment POVM weak canonical commutator compressed moment operators truncation product noise relation unbounded Ozawa Werner Busch error calibration
Wightman locally smeared unbounded fields bounded spectral truncations products converge local commutators first moments Naimark dilation force canonical commutation relations
canonical commutation relations reducible quantization fields central operator normalization local commutator generalized free fields spacelike independent algebras
approximate commutation relations vacuum matrix elements first moment operators of POVMs domain weak products unbounded quantities
quantum field theory split property central commutator calibration unsharp probes causality universal action Planck scale
Tomita theorem real subspace closure self-adjoint notation K_M symplectic complement K_M prime = K_M' real standard subspaces cyclic separating vector reference formula
von Neumann algebra real standard subspace symplectic complement closure selfadjoint K M Longo theorem dual subspaces real Hilbert
unbounded symmetric affiliated operators on separating vector in real closure observables commutant Haag duality standard subspaces Hermitian Tomita net theorem
imperfect first moment POVM square integrability domain standard dilation vector variance first moment Naimark theorem operator integrals quantum Kiukas
~~~
