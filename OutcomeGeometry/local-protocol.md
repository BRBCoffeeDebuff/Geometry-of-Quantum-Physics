# 35M · Does an energy unit need interchangeable cells?

29 December 2026 UTC · [Source 994adc5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/994adc5a37de3bb92cce7affd5d394e642946e0a)

Retain [35L's action ruler](curvature-proof.md) for one angular frequency. Delete permutation symmetry and the opposite-delay condition. Allow arbitrary cells with known action budgets $\lambda_i$ summing to $\mu$, refining to maximum budget zero. Each cell is compared to a blank and delayed separately. Assume its probability of nonzero energy and its energy variance, in the candidate units, are each no larger than its budget. Require only total mean calibration and appropriate physical grouping. Can individual resolved energies, or just the means, be determined? Can the assignment law still be deduced?

## Related work

* [Daley and Vere-Jones II, §9.3, Eq. 9.3.17, Definition 9.3.XI and Exercise 9.3.6](https://doi.org/10.1007/978-0-387-49835-5) relate intensity, possible multiplicities and limits under fine partitions, including purely atomic marked measures. These are the established orderliness and Korolyuk questions. Our inputs are nonnegative real **cell readings** with two bounds. Compare also [Dean–Kawasaki with initial condition in positive distributions, Theorem 1.2 and proof around Eq. 3.9](https://arxiv.org/pdf/2311.10006#page=12), where a dynamical law enforces atomic units. No stochastic flow is assumed here.
* The second-moment lower bound on the probability of a positive value is the usual Cauchy–Schwarz or zero-threshold Paley–Zygmund inequality. Treat it and the elementary variance equality as prior tools. [35L](curvature-protocol.md) identifies the phase-speed and tap precedents. The open comparison is whether there is a quantitative conclusion for coarse **energies** with uneven budgets using only single-cell comparisons. A single-arm delay requires a phase reference.
* [Kuna, Lebowitz and Speer, Corollary 4.3](https://arxiv.org/pdf/math-ph/0612075#page=14) gives nonuniqueness from a pair of correlation functions in the stated point-process class. [Point processes and optics](https://arxiv.org/abs/2210.05522) and [higher photonic correlations](https://arxiv.org/abs/2109.01437) give background. Three fair bits tied by parity are a standard example of pairwise independence without mutual independence. Use it as a control, not as an originality claim.
* Searched nonnegative random measures, weak occupancy, second moments, integer-valued fluctuation processes, optical higher correlations and their cited precedents. Some sources limited to indexed pages or preprints. No priority claim.

## Locked comparisons

1. Seek a finite error bound in terms of budgets and measured means without independent cells or a known count. Require a precise statement about which groupings are needed, the order of the finite resolution error and whether an exponent can be improved. Check a zero budget, vacuum, unequal fractions, adversarial fluctuations of individual means, missed small deposits and failure of refinement. Compare a consistent continuous wave with an arrangement that can imitate only one finite resolution. Report controls that already fail the assumptions.
2. For the allocation test compare an ordinary single-input three-photon state and a correlated three-mark classical control whose first two binary addresses are independent and whose third address obeys a parity relation. Try to preserve individual and pair statistics of locations under arbitrary masks. Hold out fractions 3/8 and 5/16 and an irregular mask. Verify by direct enumeration, ordinary number amplitudes and independent moment checks to $10^{-9}$. Sweep dyadic refinement. No use of inferred energies to drive any simulated evolution.
3. Predesign one contrast, the probability of an odd number of units in the right half at total 3. Compare the specified correlated source with the usual input. Use a midpoint threshold, .02 total absolute adverse bias in that probability, .01 directional error per law. Require a calibrated source and energy meter, including the reports on every launch. This tests correlations. It does not establish a breakdown of the quantum passive transformation.

## Search ledger

~~~text
n8245  simple point process random measure variance less than mean avoidance function intensity orderliness integer characterization partition small intervals second moments Kallenberg
n8246  nonnegative random measure variance mean atom integer valued simple process capacitary functional intensity second moment measure infinitesimal characterization local orderliness
n8247  point process characterization small cells probability of nonzero intensity variance mean law of rare events integer random measures convergence moment partition Kallenberg Grigelionis
n8248  beam splitter antibunching witness vacuum probability variance photon number no-click bound mean occupation threshold nonclassicality second moment
n8249  two moments and mass at zero stability Cauchy Schwarz nonnegative variance mean Bernoulli Paley Zygmund optimal distance bound finite approximation integer concentration random measure
n8250  two point correlation insufficient higher order photon statistics pairwise independent point process non Poisson intensity matching Poisson detection third order coincidences
n8251  orderliness simple point process void probability characterization random measures intensity diagonal second moments jumps integer variance local simple point process Kallenberg theorem
n8252  characterization counting process infinitesimal mean variance equal simple probability positive interval Dobrushin theorem nonnegative increasing process point process necessary sufficient
n8253  random measure first second moment and void probability atomic support capacity measure probability random sets atomic mass intensity characterization
n8254  site:arxiv.org first two correlation functions realizability point process higher correlation construct different distributions with same second order Poisson
n8255  site:arxiv.org triple coincidences photons pairwise independent three variables XOR pairwise uniform optical beam splitter intensity correlations higher order moments
n8256  site:arxiv.org photon number variance mean probability nonzero vacuum Paley Zygmund photodetection lower bound probability event photon pulse
n8257  "9.3.17" "Korolyuk" ordinary Daley Vere Jones simple point measure 9.3.XII intensity measure probability small cells
n8258  "atomic random measures" "9.3.6" ordinary intensity simple multiple points Daley Vere Jones exercise generalization concentration
n8259  site:arxiv.org characterization integer valued random measures martingale problem Dean Kawasaki noise variance atomic solutions Konarovskyi counting quantization empirical measure
n8260  site:arxiv.org integer valued measure characterization laws moments atoms variance bound capacity support random measure Dean Kawasaki rigidity particle number
n8261  site:arxiv.org pairwise independent Rademacher random variables parity product not jointly independent joint distribution uniform triples
n8262  site:arxiv.org low intensity probability nonzero variance concentration given mean Paley Zygmund equality stability nonnegative variables
n8263  Dean Kawasaki equation ill posedness triviality solution only integer alpha empirical measures Konarovskyi Lehmann von Renesse fluctuating density result
n8264  integer valued solutions Dean Kawasaki martingale problem sharp regularity 2026 characterization empirical measures noise gradient Brownian particles
~~~
