# 47I · Can one fringe exclude small entangled groups?

30 December 2026 UTC · [Source 0ce5222](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0ce522246cfda6790bbd7a8295e79f0ea650798b) · [Plan](../RESEARCH_PLAN.md)

## Claim to try

Keep the source and unitary marking of [47G](onenote-proof.md), relax joint Gaussianity and bound entanglement depth by $k$ as in [47H](depth-proof.md). Each mode is displaced by the same positive amount. Can the calibrated contrast at **one** setting stay positive as $N/k$ grows with local noise and displacement fixed? Compare a second-moment calibration with an exact thermal marginal hypothesis. Look for matching counterexamples to any stronger scaling using shared rare states. Do not assume independent copies of the noise.

## Sources and overlap

* [Řeháček et al., Eq. (2.31)](https://arxiv.org/pdf/0712.0230#page=4), [PRA](https://doi.org/10.1103/PhysRevA.77.032110), give a unitary uncertainty bound for phase and angular momentum. The elementary commutator inequality is prior work. [Nishiyama Theorem 1 and Remark 1](https://arxiv.org/pdf/2010.13548#page=3), preprint checked, give a related general bound on classical distribution overlap. Neither single-variable inequality is an originality claim.
* [Gneiting and Hornberger](https://doi.org/10.1103/PhysRevLett.106.210501) use modular observables in spatial interference. [Conditional displacement witnesses](https://doi.org/10.1103/PhysRevLett.133.050201) use characteristic-function samples. [Multipartite criteria from uncertainties](https://doi.org/10.1103/PhysRevA.92.052316), [higher cumulants](https://arxiv.org/abs/2512.17681), [decoherence and redundancy](https://doi.org/10.1088/1367-2630/14/8/083010) and the [47H screen](depth-protocol.md) address related questions.
* [Finite Fock-space quadrature spectra](https://doi.org/10.1088/1751-8113/45/39/395303) motivate care about the distinction between projecting a square and squaring a projection. The remaining test combines variable group mixtures, finite translations and tails of calibrated local states. Preprints, papers and excerpts checked, no priority conclusion.

## Prespecified comparisons

Derive a uniform finite displacement bound and test its order against a mixture sharing a rare broad wave packet. For exact thermal states test whether the optimum can retain an exponential in array size as in a Gaussian product. Use independent Fock calculations at increasing cutoffs or direct quadrature integration plus numerical optimization with $10^{-6}$ checks. Preserve all failed bounds and controls. For a 64-mode example of 47G use a single phase at the dark port to test depth at most eight under only local position noise calibration. Set a conservative displacement to noise power ratio at least .98, total probability bias at most .002 for each model and both errors at most .01. Include a lower-cost control for smaller groups.

## Queries

~~~text
1 quantum entanglement depth witnesses displacement characteristic function continuous variables modular variable separable states phase space visibility single Weyl quadrature variance bound
2 site:arxiv.org bosonic oscillator displacement expectation uncertainty relation unitary position variance commutator Massar Spindel characteristic function overlap position translation upper bound
3 site:arxiv.org characteristic function entanglement detection k-producible multipartite displacement phase space homodyne position translation expectation uncertainty
4 site:arxiv.org modular variable continuous variable entanglement criterion phase space displacement variance interference visibility separable spatial fringes slit correlations
5 site:arxiv.org separable states Weyl operators upper bound characteristic function position variance unitary uncertainty relation combined variance product translation quantum state
6 site:arxiv.org interference visibility path distinguishability multiple observers redundancy environment entanglement correlated dephasing record bounds non Gaussian
7 site:arxiv.org many-body overlap decay product states many observers path detector fidelity redundancy quantum Darwinism imperfect correlations entanglement depth
8 site:arxiv.org uncertainty relation 'angular momentum' angle phase uncertainty Holevo variance unitary Carruthers Nieto minimum intelligent Mathieu states circular variance
9 site:arxiv.org circle diffraction phase angle angular momentum variance Holevo uncertainty optimal characteristic function Mathieu bound unitary translation
10 site:arxiv.org continuous variable entanglement criteria modular variables periodic position and momentum multipartite uncertainty fringes visibility Gneiting Hornberger
11 site:arxiv.org characteristic function entanglement witness displacement Bochner non Gaussian multipartite separability homodyne energy constrained bosonic
12 site:arxiv.org position distribution variance bounds Bhattacharyya coefficient fidelity translation mean variance divergence Nishiyama Hellinger distance
13 site:arxiv.org truncated Fock space minimum quadrature eigenvalue squeezed position Hermite roots finite photon subspace variance oscillator Laguerre bound
14 site:arxiv.org Hermite Laguerre least zero oscillator cut off number basis squeezed states min variance extremal finite Fock space
15 site:arxiv.org thermal marginals correlated mixtures high energy tails separable states optimal characteristic function non Gaussian optical energy constraints random displacement stretched exponential overlap quantum Chernoff
16 site:arxiv.org non Gaussian correlations entanglement witnessing distributed displacement variance finite moments separable environment mixtures Bosonic many modes 2026
~~~
