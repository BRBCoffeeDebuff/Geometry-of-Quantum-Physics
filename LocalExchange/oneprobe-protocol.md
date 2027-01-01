# 74I · Can one reference per launch test the amount and the active fraction together?

1 January 2027 UTC · [Source 87a8ed81](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/87a8ed8104752114904047a9ad0647a02a97d6c4) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Use the same independent choice of one deposit or their sum, same positive gain and bounded random phase law as [74H](randomdial.md). Compare three kinds of experiments on the same preparation. First try repeated undisturbing probes on a single stored value. Then try a **single** probe whose strength is the sum of one, two or three independent signed strengths. Seek a test for an unknown common deposit on one port and find what can still hide at finite precision. Preserve the simpler direct measurement as a comparator. The classical mixture and a quantum reference coupled to commuting observables give identical phase means.

* [Wood, §1](https://doi.org/10.1214/aos/1017939148), Annals of Statistics 27 (1999), describes the moment curve behind binomial mixtures and the incomplete information in finitely many trials. Indexed text consulted. The boundary case used here is elementary. [73T](threeenergies.md) already uses a three-moment equality for another observable with a strong subdivision hypothesis. [Courtois et al., Eq. (4)](https://lstat.kuleuven.be/research/seminars_events/files/3afmd/Courtois.PDF#page=3) give the two-moment extremal representation. No claim of new moment theory.
* [Guerlin et al., Eq. (1)](https://arxiv.org/pdf/0707.3880#page=2), [Nature](https://doi.org/10.1038/nature06057). A conditional sinusoidal readout is repeated on a stored microwave photon number. Here the measured quantity can be continuous and the tag strength is randomized. The single probe version seeks to remove the assumption that the first probe leaves later readings intact.
* [Lin and Tong, Eq. (11), randomized Fourier evaluation](https://arxiv.org/pdf/2102.11340#page=10), [PRX Quantum](https://doi.org/10.1103/PRXQuantum.3.010318), and [Blunt et al., Eqs. (15)–(16)](https://arxiv.org/pdf/2304.05126#page=4), [PRX Quantum](https://doi.org/10.1103/PRXQuantum.4.040341). Randomly selecting individual Fourier terms to estimate functions of a spectral measure is prior work. The convolution identity for independent strengths is standard. We ask what this enables for a pooled positive response and compare its cost.
* Screened binomial mixtures, repeated observations, sparse populations, randomized phase estimation and spectral filtering, including recent indexed work. Selected texts only. No priority inference from missed results.

## Tests set before calculation

Define $S=2D(X)$ with D as in 74H, and $X$ the dimensionless selected reading. Source A delivers to one side with nonblank probability .45. Its active phase obeys $S=.5$. Source B sends to one side with unconditional weights .5625 and .140625 at the phases solving $S=.2,.8$ respectively. Use 70/30 conditional destinations. Hold these two against one another through direction and size estimates, without using the expected answer in the simulation. Verify indistinguishability of the first two pooled moments by a grid optimization on response levels. Include all-split, stable whole, gain mismatch, extreme scale, tiny amounts, storage disturbance and settings correlated with the source. Compare the three-probe and random-sum versions, independent numerical quadrature and individual launch samples. Seed 74009. Tolerance $10^{-9}$ for identities and five standard errors plus .0001 for sampling.

Sole confirmatory challenge uses B against the entire exclusive fixed-amount family in the single-read variant. Use $2^{24}$ launches per type (one, two, three signed terms), with .0001 absolute rate calibration error per type. Reject only when the entire simultaneous .999 Hoeffding box gives strictly positive weighted variance. Check worst covered power and 20,000 count simulations. Include 65,536 per type descriptively. Compare the cost with direct deposits and a repeated-read implementation. Do not report finite data as verification of population equality.

## Search log

~~~text
"zero inflated binomial" "three" moment estimators "two" overdispersion factorial moment detection probability identifiability mixtures binomial three trials
"zero inflated binomial" method of moments estimation test goodness of fit higher moments equality Cauchy Schwarz heterogeneity mixing distribution
"binomial mixtures" three trials mixing distribution support zero and one other testing homogeneity moments identifiability zero inflation binomial counts repeated measurements
"zero inflated" "detection heterogeneity" repeated visits occupancy probability three repeat surveys identification mixture nonidentifiability moments detection probability occupancy
"binomial mixture" "moment" two point support boundary distribution mixture three observations Hankel determinate Hausdorff moment problem two atoms theorem
"truncated Hausdorff moment problem" "singular" univariate moment matrices atoms first three moments zero variance probability measure endpoint moment space support finite
site:arxiv.org "zero-inflated binomial" "moments" estimators mixing calibration occupancy
site:arxiv.org quantum repeated measurements effects eigenstate support statistics joint Bernoulli moments nondemolition conditional state tests known active shift response
"binomial mixtures" "moment problem" homogeneous detection population occupancy number repeat visits mixing distribution 3 moments lower bound detectable fraction zero
"estimating the size of a population" "detectability" binomial mixture moment problem sharp lower bound first two moments Chao Bunge capture recapture heterogeneity
"occupancy" "detection heterogeneity" "identifiability" Royle Link binomial mixture zero rate lower bounds multiple repeated observations nonparametric
"moment space" "binomial mixtures" moment curves discrete measure lower bounds Markov Krein zero point mass truncated moment estimator two moments Chao
random Fourier features kernel product convolution spectral distribution moments characteristic function random sums kernel mixtures Bochner
site:arxiv.org "Fourier" observable estimation randomized time sampling energy filter linear combination single ancilla spectral projector statistical phase estimation Lin Tong
site:arxiv.org detecting one nonzero photon number Ramsey repeated quantum nondemolition photon number distribution superposition repeated shots
"truncated Hausdorff" "boundary" first three moments mixing distribution canonical representations Markov Krein moment curve probability on [0,1] zero and support
"binomial mixtures" Wood 1999 uniqueness moment curve boundary support theorem 3 observations
"mixtures of binomial" zero-inflated distribution identification two three trials nonparametric moment identifiability Teicher
"repeated" "random phase" moment energy distribution unity sparse spectral measurement averaged signal quantum phase estimation postprocessing Fourier spectral functions estimates moment convolution powers 2026
~~~
