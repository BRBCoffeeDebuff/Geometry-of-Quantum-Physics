# 37D · Can an ordinary-wave experiment put an error bar on an unknown-input prediction?

29 December 2026 UTC · [Source b21fc40](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b21fc409448b22b60406db1f6d95395109a9920e) · [Exact result and instability](calibrate.md)

## Claim to challenge

Fix a distribution of input offsets and subtract a calibrated linear image of each offset on output. The actual device need not implement that linear map. Ask which additional Gaussian spread in the detector setting permits a **positive averaging recipe** using only ordinary waves for the same input scan. Give the smallest covariance within the direct Gaussian convolution argument and a witness below it. Separately seek a stability modulus for the actual unsmoothed silent probability on one mode using only the scan regularity already proved. Keep pointwise probability errors distinct from integrated errors on a scan.

## Precedents

* [37C references](calibrate-protocol.md) include coherent process tomography, Wiener's approximation theorem and [2502.04454, Theorems 2 and 3](https://arxiv.org/pdf/2502.04454#page=5) on out-of-distribution channel bounds. The latter uses trace distance on quantum outputs, extending from a bounded set of coherent inputs. Here compare a particular compensated experiment with a recipe on ordinary probe settings. Use the same measured input scan. Treat its estimation separately.
* [Sabapathy, 1412.5342, Theorem 1](https://arxiv.org/pdf/1412.5342#page=3) characterizes Gaussian channels mapping inputs to ordinary wave mixtures. [Blackwell redundancy for Gaussian sources, 2610.07360, Theorem 2](https://arxiv.org/pdf/2610.07360#page=5) reduces a different comparison of Gaussian experiments to Gaussian kernels. Positive convolution by residual covariance and the Schur complement are standard. Check the actual joint law of the hidden displacement and the chosen detector setting here. No quantum representation of the whole device is given.
* [Weedbrook et al., Eq. 12](https://arxiv.org/pdf/1110.3234#page=5) gives the Weyl characteristic function. The prior [36M](silent-proof.md) supplies a single-mode positive state for the measured scan. [Butucea, Guţă and Artiles, Proposition 1 and Theorem 1](https://arxiv.org/pdf/math/0504058#page=15) treat Gaussian noise and Fourier truncation in homodyne estimation of Wigner densities. [Pensky, 1411.1660, §2](https://arxiv.org/abs/1411.1660) studies estimation of linear functionals in deconvolution. Credit the regularization method to prior work. Deterministic bounds on measured response differences are distinct from minimax sampling risk. Search included Gaussian comparisons, optical process learning, regularized inverses and probe calibrations. Some references are preprint versions and abstract access only. Priority unresolved.

## Frozen tests

1. Use measured coordinates and denote Gaussian covariance by one half its width matrix. Let a compensated input offset have width $s I$ with $s=2$. Test whether subtracting the unit blank width in the joint covariance gives the exact threshold for a universal positive recipe. Compare a high-frequency bounded scalar contrast below it with a valid squeezed optical device. Hold out $s=1.25,4$ and a non-axis-aligned control. Test both matrix inequality and a scalar restriction.
2. Primary experiment. Single excitation, common transmission .5, gain two, ideal compensation, extra reference noise at the candidate threshold. Compare the output with a matched ordinary-wave recipe and with a deliberately broken recipe in which the two commanded settings have the correct marginal distributions but are independently shuffled. Use independent calibration, midpoint, .001 absolute bias per prediction and .01 directional risk for the matched versus shuffled configurations. Do not fit any parameters. Other settings including unsmoothed readout are diagnostics. Retain the cost in reference energy and launch count. Require $10^{-8}$ probability agreement through independent integration after grid refinement.
3. For the sharp quiet readout compare two devices whose ordinary-wave scan discrepancies are bounded in integrated absolute value. Try a characteristic-function bound using the single-mode scan envelope. Evaluate its usefulness at discrepancies .01, $10^{-4}$ and $10^{-8}$, with different gains, and compare a small physical output mismatch. Include an explicit limit of inference from finite calibration radius. State which assumptions are unmeasured.

## Search ledger

~~~text
n9087  Gaussian channels coherent probe generalization exact minimax stability coherent outputs arbitrary state phase space high frequencies heterodyne Gaussian smoothing near prediction unknown states
n9088  quantum tomography homodyne deconvolution Husimi Q analytic characteristic bound Gaussian supersmooth minimax inverse problem Gaussian convolution analytic rates
n9089  bosonic processor additive noise Gaussian broad displacement integration error bounds coherent states channel indistinguishability nonclassical noisy ancilla displacement interpolation
n9090  Blackwell order multivariate Gaussian shift experiment convolution linear inverse estimator finite variance information comparison gaussian kernels sufficiency garbling
n9091  deconvolution of linear functionals Gaussian errors root n optimal rates analytic target supersmooth smooth observation Fourier minimax
n9092  stability backwards heat equation gaussian convolution interpolation Holder supremum norm logarithmic convexity a priori regularity data Gaussian smoothing semigroup
n9093  site:arxiv.org coherent process tomography sample complexity uniform coherent state bounded displacement tomography nonclassical energy beyond stability bosonic channels out of distribution characteristic functions
n9094  site:arxiv.org gaussian deconvolution statistical inverse estimation linear functionals minimax supersmooth exponential weight errors parametric rate gaussian kernel
n9095  site:arxiv.org backward heat equation stability interpolation log convex norm heat semigroup Holder recovery Gaussian noise deconvolution frequency cut off
n9096  site:arxiv.org Gaussian shift comparison experiments normal translation channels Blackwell order covariance inequality Gaussian additive noise measurement simulability
n9097  site:arxiv.org quantum heterodyne tomography Wigner function Fourier deconvolution Gaussian loss sup norm coherent state pattern functions certified continuous variables
n9098  site:arxiv.org ordering additive classical noise gaussian bosonic channel positive nonclassicality breaking quantum covariance Husimi coherent states phase conjugate measure prepare criterion
n9099  site:arxiv.org gaussian covariance matrix comparison Blackwell partial information decomposition linear multivariate Gaussian channels degradability degradation order
n9100  site:arxiv.org restriction linear functionals supersmooth minimax deconvolution density normal errors gaussian Pensky
n9101  site:arxiv.org multivariate Gaussian covariant observables postprocessing comparison noisy joint measurement heterodyne Husimi Fourier transform bounded regularity
~~~
