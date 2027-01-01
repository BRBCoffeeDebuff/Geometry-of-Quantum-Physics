# 71J · What ordinary field probe approaches the three-eighths limit?

1 January 2027 UTC · [Source b39bc56d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b39bc56d25151916a49f410a4886a86a6a026e8b) · [Plan](../RESEARCH_PLAN.md)

## Claim and screen

Seek a real magnetic probe supported at time zero in a ball, with fixed response to a uniform field. Try an ordinary spatial weight proportional to the length of a chord of a unit ball. Does this attain the leading coefficient of [71I](realangle.md)? Check if nonradial vector corrections lower the variance once the transverse projector is included.

[Dyda, Fractional Calculus and Applied Analysis 15 (2012)](https://doi.org/10.2478/s13540-012-0038-8), [Theorem 1](https://arxiv.org/pdf/1103.3387#page=1), gives the known fractional Laplacian of a ball power. The exponent $1/2$ makes the half Laplacian constant inside. Sign conventions differ. [Dyda, Kuznetsov and Kwaśnicki, Theorem 3](https://arxiv.org/pdf/1509.08529), preprint version, generalize to weighted polynomial modes. [Smeared Klein–Gordon operators](https://doi.org/10.1103/PhysRevD.81.125019) and [scalar smeared bidistributions](https://doi.org/10.1103/PhysRevD.110.025013) are related published calculations with different scalar fields, supports or objectives. See the abstracts of [1003.3354](https://arxiv.org/abs/1003.3354) and [2312.13343](https://arxiv.org/abs/2312.13343). Searched Maxwell averaging, optimal spherical supports, fractional torsion, and subsequent smearing work. Some texts only indexed. Treat the scalar torsion and Fourier identities as prior work. Screened question is the transverse minimum and approach to the real Maxwell angle, with no priority assertion.

## Before calculation

Use $a=c=1$, unit radius. Normalize the integral of the vector smear to a unit vector. Compare flat, square-root and cubic-taper radial profiles. Test equal-time ultraviolet convergence including the discontinuous flat control. Compare the optimal normalized covariance by real-space angular averages and Fourier integration at 2.5, 3, 6, 10 and held-out 20 radii, two resolution levels. Require absolute differences below $10^{-8}$ at refinement. Check analytic variance by independent Bessel integration with an endpoint tail identity. Test the upper angle bound and the limiting normalized coefficient. Do not extrapolate a translating fixed profile into a finite-separation optimum.

Analogue with the same uniform-field gain in each profile, unit-radius spectral normalization fixed independently. For independent Gaussian readings compare the probability of a magnitude below the predicted RMS of the square-root profile. In 3,000 cubic-taper or square-root attempts choose the latter from 1,680 hits. Require both exact risks below .001 with a .02 absolute allowance including missed readings and spectral bandwidth. Separate response and noise calibration from the holdout. Simulate two sample sizes against five standard errors, seed 71010. This tests relative noise, not the very small distant covariance.

## Search log

~~~text
"Fractional calculus for power functions" "Dyda" Theorem ball DOI explicit (-laplacian) 2012
site:arxiv.org "torsion function" "fractional Laplacian" ball energy minimization fixed integral half Laplacian Dyda tight inequality
"(-Delta)" "1/2" torsional rigidity fractional calculus ball probability normalized optimal spatial profile harmonic homogeneous Fourier
site:arxiv.org "smearing functions" spherical ball vacuum "massless" equal time fields conjugate compact supported Klein Gordon power profiles Martin-Martinez
"field strength" optimal spatial averaging electromagnetic field vacuum minimum variance smearing sphere "square root" Maxwell field QFT
"Closed-form expressions for smeared bi-distributions" massless scalar compact ball smearing asymptotic results 2025
"vacuum fluctuations" smeared magnetic field strength compact radius minimal smearing function correlations Bohr Rosenfeld measurement
site:arxiv.org "spatial smearing" electromagnetic field magnetic vacuum fluctuations smooth step response surface ball detector energy variance spatial averaging magnetic field
"Maxwell" uncertainty "Bohr-Rosenfeld" optimized vacuum spherical spatial smearing minimal variance electric measurement QFT
site:arxiv.org "fractional" "Laplace" "Dyda" "ball" Jacobi polynomial constant compact radial Fourier transform Bessel formula 2026
"fractional Laplacian" "divergence free" "torsion" ball maximum constant fractional Stokes problem Leray projector sphere Riesz energy Maxwell magnetostatics
site:arxiv.org "transverse projector" ball minimizing noise electromagnetic field vacuum smearing profile Wightman optimal bound variance gradient
site:arxiv.org "smeared" "field" "vacuum" "magnetic" local observables spherical smearing radial two point correlations equal time canonical 2026
"fractional torsion" square root ball uniform section 4 dimensional projection 3 dimensions smearing ball Riesz potential exact
site:arxiv.org "massless" "smeared field" compact spatial ball "Entanglement" Agullo Bleggi optimal smearing vacuum field moments kernels distant
~~~
