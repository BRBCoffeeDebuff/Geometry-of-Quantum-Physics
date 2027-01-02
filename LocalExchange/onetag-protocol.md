# 74C · How reliably do finite turns measure the action reaching the first port?

1 January 2027 UTC · [Source 498768af](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/498768afe46476858120e31329516f8358a36d51) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Keep [74B](onecontrast.md), the calibrated mean, a **fixed** independent source law and a nonnegative action in each port. Estimate the first port's mean, not its threshold count. First use the full complex contrast at opposite signs. Try to match all those data exactly with two sources having different weights. Then allow one extra real contrast tagging only the first port at the same coupling. Determine the rate at which each uncertainty shrinks with population deficit. Seek the sharp linear factor for the single-port estimate and compare the simple Lipschitz estimate. Allow arbitrary high amounts with finite mean.

* [Chau, Fig. 1 and Eqs. (5)–(7)](https://arxiv.org/pdf/1003.0726#page=2), [PRA](https://doi.org/10.1103/PhysRevA.81.062133), supplies the contact used in 74B. [Ramsey reconstruction, §III](https://arxiv.org/pdf/1603.03896#page=4), [Phys. Rev. B](https://doi.org/10.1103/PhysRevB.93.115140), uses multiple phase strengths for estimates of derivatives and moments. The comparison here uses a support constraint expressed by the contact deficit and a change of which port is tagged.
* [Azaïs, de Castro and Gamboa, Definition 2.2](https://arxiv.org/pdf/1301.5873#page=4) on quadratic isolation and [Fernandez-Granda, Theorem 1.2](https://arxiv.org/pdf/1302.3921#page=2) on amplitude and support stability are neighboring results on sparse measures. Preprint texts consulted. They use a family of test functions, separation or an optimization on a different domain. Here no true discrete support, reconstruction algorithm or spectral ceiling is postulated.
* Searched Fourier estimation, positive measures, moment bounds, characteristic functions and subsequent metrology. Selected texts and indexed results only. No priority claim.

## Registered tests

Use mean .75, ordinary 70/30 and a mirrored family of nearly unit totals on opposite ports with matched data. Vary the displacement down to .0001. Check a full-turn alias pair, strong splitting, extreme gain and a source that changes between settings. Test a global upper bound by searching over two nonnegative amounts with independent numerical optimization, mesh refinement and a finite measure linear program. Include the distinct high-amount and near-contact limits. Numeric tolerance $10^{-9}$ for identities, $10^{-6}$ for optimization. Seed 74003.

Primary comparison at displacement .05 with independent groups of 32,768 launches per real setting and a descriptive run at 512 per setting. Use simultaneous confidence .999 by Hoeffding with absolute bias allowance .001 per rate and .001 in the mean, conditional on those calibrated errors. Predeclare rejection of an equal first-port mean of .375 if outside the resulting interval. Compare directly measuring the deposits, expected resolution and practical cost. Include blanks, simulation checks to five standard errors plus .0001. A wider interval does not imply actual variation of a source.

## Search log

~~~text
"characteristic function" "mean" bias distribution estimation robust two frequencies finite sine samples derivative without moments moment inequality positive absolute moment
"characteristic function" linear combination sine frequencies estimate first moment tails 2026 robust finite support estimation via trigonometric interpolation
"super-resolution" "positive" stable recovery finite Fourier measurements derivative certificate quadratic decay supports sparse spikes amplitudes Candès Fernandez Granda
site:arxiv.org support localization noisy Fourier measurements trigonometric polynomial values derivative second order stability estimates amplitude clusters spikes positive measures
site:arxiv.org spectroscopy characteristic function mean displacement sparse probability mass matching trigonometric Hermite interpolation first absolute moment quantum energy distributions
"generalized moment problem" prescribed characteristic function expected absolute value bounds mean trigonometric dual noncompact frequencies extremal moment estimators
"Chau" "absolute deviation" quantum speed limit stability saturation fidelity cosine support estimator first moment energy levels magnitude phase
site:arxiv.org Ramsey interferometry moments estimator two frequencies bias tail probability first derivative energy characteristic function full counting statistics
site:arxiv.org Fernandez-Granda support detection super-resolution noisy case quantitative amplitude spike stability quadratic neighborhoods nondegenerate certificate
site:arxiv.org Azaïs de Castro Gamboa noisy Fourier support localization super resolution quadratic isolation condition amplitudes
site:arxiv.org non negative sparse measures off the grid dual certificates spikes recovery positive support trigonometric Fourier moments vanishing derivative
site:arxiv.org "characteristic function" "full counting statistics" moment extraction unbiased cumulants Ramsey qubit 1603.03896 finite shifts estimates
"energy" binary phase characteristic function first moment phase estimation additive mean finite frequencies quantum expectation ancillary metrology tail bounds 2026
"sparse" "characteristic function" "first moment" estimators truncated mean bias nonparametric robust Fourier integrals interpolation nonnegative absolute moments
bounds on Fourier moments of probability distributions two characteristic samples extremal expected absolute value absolute moment trigonometric moment problem LP bounds 2026
site:arxiv.org "phase" spatially resolved photon number metrology average energy single photon probability sum two outputs phase shift difference Ramsey interferometric
~~~
