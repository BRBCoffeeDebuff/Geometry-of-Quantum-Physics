# 82K · Is ordinary addition enough to force a common step?

1 January 2027 UTC · [Source dbb06e08](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dbb06e08ed0d5637d449a130c063fe14de3da38e) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Keep the nonnegative amounts, two independent readings, zero lower support edge, doubled intensity by convolution and common bounded meter error in [82J](noisysum.md). Remove all additional blur. Does $\rho(A*A,B*B)=\rho(A,B)^2$ already force silence or one Poisson step at least twice the entire individual error width?

* [Liese and Vajda, Theorem 4.2 A and D](https://library.utia.cas.cz/separaty/2009/SI/vajda-fdivergences%20sufficiency%20deficiency%20and%20testing%20of%20hypotheses.pdf#page=22), 2009 book chapter, converts overlap equality into sufficiency. [Charalambides, introduction Eq. (1.1)](https://arxiv.org/pdf/1203.5370#page=1), [published](https://doi.org/10.1007/s00010-012-0173-7), gives the familiar exponential solution for the ordinary Cauchy–Pexider equation before treating submanifolds. The likelihood is defined here on a possibly disconnected union of intervals. A nonzero exponential slope would give the same information in the sum even with continuously varying likelihood.
* The complex zero of a bounded nondegenerate law is classical. See [Benhamou, Guez and Paris, Lemma 2.3](https://arxiv.org/pdf/1810.01768#page=4), preprint version, and [discussion with earlier sources](https://mathoverflow.net/questions/361604/reference-request-the-transform-of-a-bounded-random-variable-has-a-zero-in-the/361662). Compare subsequent [quantitative Marcinkiewicz work](https://arxiv.org/abs/2107.08469). We need to decide whether a zero can coexist with a tilt relating a noisy distribution to its noisy convolution square.
* [82J](noisysum.md) proves the result with an extra positive interval of independent noise. Its support comparison still applies. [82H](hiddencount.md) shows that a perfectly exact meter admits unequal sizes. The same [previous quadrature](noisysum-data.csv) already includes an exploratory sum-only column for uniform errors. Those cases are prior evidence and will be used as regressions only.

Reviewed work on the functional equation and its references, decompositions of measures, natural exponential families under convolution, deconvolution, entire characteristic functions, photon counting and noisy sum statistics. Access varied by publication. No priority inference from this search.

## Registered checks

Separate an isolated origin from accumulating support. Try propagating zeros of the noise transform along a sequence of real exponential tilts, without assuming input moments. Check Gaussian tails separately. Test whether positive underlying drift with Gaussian noise can pass even though no atoms at zero occur. Explicitly drop the doubled-intensity assumption.

Use a new bounded error law with triangular density on $[0,w]$ built as two independent uniforms of width $w/2$. Check a unit step, a second size of 1.5 and a non-Poisson input with a uniform continuous component extending to zero. Test the boundary width 0.5 and hold out larger widths. Independently compare mixture quadrature on a refined grid with direct integration or convolution at selected points. Target $10^{-6}$ agreement in overlap. Check Gaussian standard deviation 0.8 with a dim Poisson rate one, unit step, and deterministic offset of either zero or $0.8^2\log 2$ per intensity unit. Include the unit step at zero error analytically.

For one finite control compare the fraction of summed dim reports above two units under the two Gaussian offsets. Use a midpoint threshold, absolute bias at most 0.005 in either predicted probability, one-sided size 1% and 99% power. Hold bright readings for a separate check. No post hoc test selection from the other variants.

## Search log

~~~text
noisy Poisson sufficient statistic sum bounded measurement noise "exponential tilt" convolution law characterization compound Poisson
Esscher tilting of sums decomposability additive measurement noise "characterization" shift Poisson natural exponential families
"sufficient statistic" "Pexider" exponential family measurable restricted domain sum exponential equation almost everywhere
local Cauchy Pexider functions restricted domain interval almost everywhere equation measurable de Bruijn Jurkat arxiv
compactly supported probability characteristic function zero free complex entire degenerate Hadamard factorization Marcinkiewicz theorem characteristic function zeros
Laplace transforms zeros compactly supported measures Esscher tilts additive noise convolution characterization
"convolution" "exponential tilting" Poisson doubled intensity infinitely divisible reproducing natural exponential families
zero-free characteristic function entire exp type gaussian Marcinkiewicz quantitative arxiv 2021
"sufficient statistic" sum "Poisson" natural exponential family iid two observations fisher product sample size fixed measurable interval convolution
"Hellinger" bounded additive errors information loss likelihood ratio exponential tilting sums Poisson detectors
"uniform deconvolution" exponential tilt family identifiability convolution Poisson support analytic zeros
"Cauchy-Pexider" "open" measurable sets almost everywhere affine Charalambides equation extension lemma 2.1
probability compact support characteristic functions complex zeros Lukacs theorem Fourier entire hadamard proof variance lemma
exponential tilting convolution "semistable" Esscher Poisson closure dilation shift compound discrete characterization
"sufficient statistic" additive Gaussian noise Poisson mean intensity "sum" photodetection signal independent gains
power series distributions reproduction convolution exponential families two parameter points Poisson ratio
"zeros" indecomposability compact support bounded random variables characteristic function Marcinkiewicz theorem theorem Hadamard factorization arxiv
2024 2025 "Quantitative Marcinkiewicz" DOI spin systems point processes theorem zero free
likelihood ratio convolution "additive" classifying distributions Esscher transform single exponential tilt stable under convolution Poisson
"f-divergences" sum of two noisy readings equality characterization exponential family data processing statistic bounded noise
"three remarkable properties of the normal distribution" zero entire lemma normal theorem arxiv analytic
"Hadamard" factorization zero-free entire characteristic function "bounded" Lukacs 7.2.3
references followup Cauchy Pexider equation measurable almost everywhere restricted domains exponential functions Charalambides 2024 2025
"noise" "deconvolution" "exponential tilting" data sufficiency likelihood additive gaussian photon-counting brightness doubling
"exponential families" "convolution" "Esscher" reproductive property Poisson numerical dispersion Tweedie additive likelihood ratio geometric
bright dim photon counting sufficient statistic sum exponential tilt joint convolution exact equality Hellinger Gaussian additive noise 2026
~~~
