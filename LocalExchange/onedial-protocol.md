# 72I · Can fixed noise and one threshold dial replace a joint sign apparatus?

1 January 2027 UTC · [Source fd564230](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fd564230c3e821f756a3300466537765e7780d31) · [Plan](../RESEARCH_PLAN.md)

## Claim and closest work

Use two real orthogonal packet smears in [72H](twosigns.md), one at a time in arbitrary real unit linear combinations. Observe the upper tail with fixed independent additive Gaussian noise of standard deviation one. Use thresholds within a bounded interval. Test the vacuum bracket form for products of the compressed effects in pairs. Ask if this is equivalent to the full weighted criterion. Attempt a finite witness for the lognormal example and separately examine poor conditioning.

* [Cybenko, Theorem 1 and Lemma 1](https://papers.baulab.info/papers/Cybenko-1989.pdf#page=4), MCSS 2, 303–314 (1989), uses annihilating measures to prove approximation by sigmoids on compact cubes. [Hornik, Neural Networks 6, 1069, abstract](https://doi.org/10.1016/S0893-6080(09)80018-X), covers restricted weight and bias sets for compact support. Here the amplitudes have no assumed bound, the input direction has unit norm and the threshold can have only a finite accumulation point. We only need weak limits tested one argument at a time.
* [Kiukas and Schultz, Theorem 1](https://arxiv.org/pdf/1308.2083#page=5), [J. Phys. A 46, 485303](https://doi.org/10.1088/1751-8113/46/48/485303), uses dense Fourier directions to test informational completeness for Gaussian observables. Our packet pair commutes and this is classical deconvolution inside the full field representation. We ask which products survive projection on a polynomial orbit.
* [Fewster, Jubb and Ruep, Theorems 5.1–2](https://arxiv.org/pdf/2203.09529#page=18), [Ann. Henri Poincaré](https://doi.org/10.1007/s00023-022-01239-0), develop asymptotic measurement schemes for a specified field theory. [72H](twosigns-protocol.md) reviews sign detectors, [72G](compressedcos-protocol.md) induced observables and product failure. Our test assumes a definite response on the larger Gaussian space. It does not establish that a relativistic probe implements it.
* Searches included alternative approaches through the heat semigroup, restricted neural network approximation, noisy tomography and stability of analytic continuation. Checked the quoted portions and available abstracts. Coverage of forward citations and publications behind paywalls is incomplete. The reconstruction ingredients are prior work.

## Registered comparison

In the mean-one lognormal example with log variance four let D subtract the first packet's and second packet's two-sided tail effects, each with thresholds ±1 and noise width one. This uses four single-bit choices. Test the vacuum bracket identity on $1,v,v^2$ for $D^2$ with the normalization in 72G. Derive the signed even packet coefficients and compare with direct integration. Vary quadrature nodes, degree and occupation cutoff independently. Require agreement to $10^{-8}$ at refinement. Seek a certified nonzero difference including an infinite packet tail bound. Retain a numerical finding if analytic error control is insufficient. Identical fields and finite positive support are null controls. Include a noisy small-amplitude counterexample to stable uniform reconstruction of the sign statistic.

A finite operational check uses a known pair of classical quadrature inputs (+1,+1) versus (+1,−1) and the second channel at threshold zero. Compare independent additive unit Gaussian noise with the binary record and retain all trials. A quantum comparison uses commuting packet coordinates with the same **total** quadrature variance after independent input spread and noise, or explicitly convolves the input spread. With 500 and 2,000 trials per arm and seed 72009 require fractions within five standard errors plus one count. For 2,000 trials per arm reject equal rates for difference above .30. Require both risks below .001 allowing .03 bias per arm. Calibrate sign, offsets, scale, noise and losses independently. This checks a response function only. It does not directly implement products of compressed operators.

## Search log

~~~text
Gaussian smoothing observable causality locality positive widths analytic continuation zero noise weak commutant quantum field
analytic semigroup heat equation holomorphic bounded functions L infinity complex time Gaussian kernel sector contraction analyticity
homodyne quadrature sign unsharp measurement Gaussian noise equivalence sharp observable tomography analytic continuation variance
quantum field theory asymptotic measurement sharp observables Gaussian smearing Fewster Jubb ideal measurements causal induced observable
bounded width noise family finite gain range analyticity continuation no signalling measurement causality products Wightman field moment determinacy
ill posed analyticity continuation stable extrapolation Chebyshev Gaussian noise measurement observable high frequency finite resolution
finite measurement energy sign binning Gaussian noise vacuum homodyne Fock photon number regularized sign operator
later works asymptotic measurement schemes quantum field theory Fewster Verch smeared field Gaussian width probe causal measurement 2026
single hidden layer neural network bounded activation sigmoid density Cybenko 1989 Hahn Banach linear combinations Gaussians discriminating ridge functions Lp measures
quantum homodyne tomography quadrature binned noisy thresholds informational completeness Gaussian convolution position observable Cramer Wold
noisy 1 bit compressed sensing random thresholds Radon transform binary tomography quantum continuous variables quadrature measurements informationally complete
Wiener Tauberian operator quantum field approximate sign Gaussian smearing measurements weak commutant moment problem tests
quadrature tomography limited angle uniqueness distributions gaussian noise local observables Cramer Wold compact support angular settings arxiv
Kaplansky density theorem weak bounded operators products closure separate weak continuous matrix elements Gaussian convolution injective finite measures
single layer density sigmoidal approximation neural networks restricted weights thresholds unit vectors Gaussian translates fixed width Lp noncompact measure
universal approximation bounded weights restricted bias arbitrarily small weights nonpolynomial analytic activation ridge functions Gaussian
"informationally complete sets of Gaussian measurements" quadrature tomography later Kiukas Schultz 2024 2025 one bit sampling neural networks
unsharp Gaussian positive operator probability window homodyne Fock diagonal offdiagonal matrix elements threshold quadrature Hermite function error function locality
binary quadrature detection homodyne difference of two rotated local modes binned Gaussian threshold probabilities Fock response moments
one bit tomography fixed noise sharp sign synthesis bounded coefficients ill posed limitation Gaussian blur fixed width limited data
~~~
