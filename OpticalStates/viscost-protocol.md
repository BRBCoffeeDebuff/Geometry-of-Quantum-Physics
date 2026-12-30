# 48W · Does keeping the clock also reduce the noise penalty?

30 December 2026 UTC · [Source 59b2474](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/59b2474ed19663929f07abdc1495178cac75613f) · [Plan](../RESEARCH_PLAN.md)

## Observable and metric

Keep [48V's balanced marker](visibility-proof.md), arbitrary internal labels, cap $D\ge2$, ideal total or odd/even count distributions after phase averaging, $M\ge3$. Suppose $w=\rho^2$ can be varied over $[1-\delta,1]$, $0<\delta<1$. At issue is the largest ratio of change in the incident single probability to the largest total variation change of any allowed histogram. Also ask about recovery of the ideal fully marked **count** histogram (before inversion of the half loss). Compare full time records. Independently calibrated loss can be included as fixed thinning. Determine sharp constants where possible and the power of $1/\delta$ as the interval shrinks. Distinguish arbitrarily small perturbations, finite separations and errors in the overlap itself.

## Prior art

* [Optimal prediction measures](https://arxiv.org/abs/2312.03091), §1, Theorem 3.2 and [design overview](https://arxiv.org/abs/1403.5113), Theorems 2–4, credit the Chebyshev extrapolation design to Hoel and Levine. [Quantum error mitigation, Eqs. (11)–(13)](https://doi.org/10.1103/PhysRevA.106.062436) compares statistical costs. The scalar polynomial and standard loss amplification from [48S](darkmode-proof.md) are prior.
* Remaining question is the physically realizable error amplification, including the two-group and full-time experiment where the polynomials obey extra constraints. Searches include optimal prediction, quantum extrapolation and inverse statistics. Preprints and selected citations only. No claim of priority.

## Tests

Verify the scalar amplification and sharpness on physical signed constructions, then test the timing-record exponent using independent finite matrices. Compare caps 4 and 8, shrink the control interval separately from increasing the number of sample nodes, record numerical rank limits, and include a degenerate single-setting control. Check a lower cap and the fully marked limit. For a worked comparison ask what absolute histogram accuracy would be needed to protect an incident .05 single-probability difference. This is a calibration and precision exercise, with no additional laboratory decision or sampling claim.

## Queries

~~~text
1 optimal extrapolation Chebyshev minimax bias bounded perturbations extrapolation optimal design noisy polynomial interpolation error amplification outside interval exact
2 site:arxiv.org Hoel Levine Chebyshev optimal designs extrapolation polynomial regression least squares evaluation outside interval
3 site:arxiv.org loss inversion photonic statistics finite efficiency binomial inverse conditioning singular modes minimax error photon-number reconstruction
4 site:arxiv.org multivariate extrapolation optimal recovery bounded noise polynomial Padua Chebyshev bivariate polynomial extrapolation extremal sets
5 site:arxiv.org minimax photon number loss calibration tomography total variation probability extrapolation error mitigation quantum channels inverse Bernstein polynomial Richardson 2025 2026
6 site:arxiv.org polynomial interpolation extrapolation optimal Lebesgue constant point outside interval Chebyshev optimal curves optimal design prediction variance
7 site:arxiv.org extrapolation mitigate quantum noise Richardson error amplification Chebyshev bounded noise coefficient growth photonic loss statistical
8 site:arxiv.org general instabilities least squares moment identifiability minimax modulus inverse binomial thinning sample complexity total variation
~~~
