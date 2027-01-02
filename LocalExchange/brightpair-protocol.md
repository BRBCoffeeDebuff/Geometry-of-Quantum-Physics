# 82G · Can two brightness settings force a common step without sharp inputs?

1 January 2027 UTC · [Source 6b80e425](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6b80e42542cc1321e43f47ac9a019dd4d5b7de10) · [Plan](../RESEARCH_PLAN.md)

## Screen and claim

Let $P$ be the law of one nonnegative calibrated amount at a fixed brightness. Let $Q$ be the law at twice the intensity. Assume a doubling comparison $Q=P*P$ of distributions, that $Q$ gives zero probability to every $P$-null set, and that in two independent readings the likelihood ratio of bright against dim depends only on the sum and is nondecreasing in that sum. Test whether the only possibilities are zero or Poisson counts in a single common step. No sharp inputs, preassigned energy spectrum, continuous intensity family, finite moments, density or initially positive probability of zero.

* [Fitzsimmons, Theorem (1.10)](https://arxiv.org/pdf/math/9803049#page=4), [published](https://doi.org/10.1214/EJP.v3-34). Equality of certain Markov bridges under regularity and duality assumptions imposes a transformation by endpoint weights. The test here concerns just two sums at one doubling, with possibly singular laws and no Markov path.
* [Conforti, Kosenkova and Roelly, Theorem 2.6 and §3](https://arxiv.org/pdf/1801.07600#page=6), [published](https://doi.org/10.1007/s10959-018-0863-8). Conditional point processes and bridges with prescribed jump structure. [Assunção and Ferrari, Theorem 1](https://arxiv.org/pdf/math/0103104#page=3), [published](https://doi.org/10.1007/s11749-006-0012-z), characterize a Poisson process by independent complementary thinning. A point process and independently marked points already enter their setup.
* Related order argument, [Skrzypczyk, Silva and Brunner, proof using virtual temperatures](https://arxiv.org/pdf/1412.5485), [published](https://doi.org/10.1103/PhysRevE.91.052133). Ordering probabilities under many copies by total energy constrains their logarithms. Here a two-copy test and convolution may generate the many-copy restriction internally, with no assumption that a source is thermal.
* [77F](threescores.md) already obtains a convolution semigroup from independent mixer outputs and then tests three Laplace values. [82F](traincontrast.md) shows a weakness of comparing only sums. This test asks what brightness information is lost when we omit the division between two amounts. It has a different, strong preparation premise.

Screened convolution powers, likelihood ordering, exponential tilts, bridge characterizations, optical thinning and later indexed work. Full access to some sources was limited to preprints or metadata. No assertion of priority, especially for general sufficient-statistic characterizations.

## Registered checks

Try to force a vacuum atom from the two-reading comparison, then a gap and a single elementary amount by ordering sums. Check the inverse on arbitrary positive measures. Remove the order with two incommensurate sizes, and remove sum sufficiency with continuous readings (exponential versus its convolution). Keep the distinction between brightness scaling of the incoming law and a programmed instrument. Check a one-size law by independent convolution and rate doubling, a two-size one by exact enumeration of order reversals and a continuous one by direct integration.

For an accessible falsifier compare the partition of a pair of readings at two intensities. Use the fraction in the first slot when the total is in a fixed nonzero band, with equal amounts of total-selection bias removed by recording all trials and testing conditional laws at matched totals. For a simple alternative use an exponential dim reading of mean one and a gamma bright reading with shape two and scale one. Register the fraction outside [1/4,3/4] and derive the probabilities. Report a valid finite 1% comparison and 99% power, stating why broad total bins cannot in general certify conditional equality. Check digitization and finite resolution.

## Search log

~~~text
site:arxiv.org "Lévy bridges" same bridges reciprocal classes Esscher transform characterization Lévy processes same conditional distribution jump measure
site:arxiv.org "same bridges" "Lévy processes" exponential tilt Esscher transform Markov processes Fitzsimmons conditional laws
site:arxiv.org "reciprocal classes" "compound Poisson" processes bridges same invariants random jumps compound Poisson Conforti
site:arxiv.org "reciprocal characteristics" random walk jumps bridge characterization Poisson same bridges
site:arxiv.org "sufficiency" exponential families iid sum sufficient statistic Pitman Koopman Darmois likelihood ratio distributions singular support
site:arxiv.org "monotone likelihood ratio" "compound Poisson" intensity parameter conditional distributions convolution Poisson count total claim
site:arxiv.org "monotone likelihood ratio" sum sufficient implies one parameter exponential family sum statistic additive
site:arxiv.org subordinator increments total jump count independent time conditioned endpoint same bridge Poisson rate parameter conditional time scaling
site:arxiv.org characterization Poisson law conditional distribution of summands given sum independence scaled thinning Rao Rubin photocounts
site:arxiv.org Poisson characterization thinning conditional distribution given sum independent parameter Raikov binomial splitting general independent increments
site:arxiv.org photon counting coherent light independent beam splitter outputs conditional total number statistics Poisson characterization nonideal detector
site:arxiv.org "power series distributions" "convolution" reproductive exponential dispersion models Tweedie Poisson natural exponential family variance proportional mean
site:arxiv.org exponential family power series distribution closure convolution semigroup reproductive property linear variance Poisson characterization NEF
site:arxiv.org "infinite divisibility" "Esscher transform" tilted subordinators scale parameter compound Poisson characterization identity
"Markov processes with identical bridges" Fitzsimmons exponential family
"reciprocal class" "compound Poisson" Conforti Dai Pra random walk bridges jumps conditional processes fixed endpoint
"same bridges" "Lévy" "Esscher" exponential family bridge property laws
"characterization" Poisson natural exponential family variance proportional mean exponential dispersion distributions convolution semigroup Morris
site:arxiv.org "natural exponential families" linear variance function Poisson NEF QVF Morris theorem Poisson variance mean
site:arxiv.org "same bridges" Markov processes equivalent bridges h transform reciprocal classes Doob transforms
site:arxiv.org "Markov processes with identical bridges" Fitzsimmons
"sum is a sufficient statistic" exponential family sample size two Pitman Koopman order likelihood ratio monotone
site:arxiv.org "reciprocal class" random walks integers finite jump set Conforti
site:arxiv.org "conditional law" "total" characterizations of Poisson process thinning splitting independence counts binomial
site:arxiv.org "monotone likelihood ratio" empirical comparison distribution pairs total positivity TP2 stochastic order
site:arxiv.org "sufficient statistic" sums of iid observations exponential distribution family generalized functional equation additive almost everywhere
site:arxiv.org "complete passivity" energy ordering "Gibbs" spectrum copies log affine work activation rational gaps many copies
site:arxiv.org "Gibbs" geometry complete passivity virtual temperatures pairs ordering energies integer combinations proof
"Poisson" convolution "likelihood ratio" sum of two iid Fisher sufficiency characterization Poisson exponential family doubling measure invariant power series
"Poisson" characterization "sum is sufficient" two samples sample size n=2 exponential family sufficiency likelihood ratio measure discrete continuous distributions
"Poisson" "convolution" "exponential tilting" characterisation sum two iid distribution Esscher transform equal convolution power
"distribution" "exponential tilt" "convolution square" random variable Poisson characterization convolution Esscher tilted
"Poisson distribution" "exponential tilting" "convolution powers" semistable natural exponential family power function variance infinitely divisible
"Poisson characterized" "likelihood ratio" sufficient statistic sum conditional independent increments thinning characterization Poisson
site:arxiv.org "complete passivity" "geometry" Gibbs expectation order ensemble virtual temperature 2020 theorem
site:arxiv.org quantum optics "Poisson" characterization law no coincidences vacuum beam splitters number distribution dependent condition statistics
site:arxiv.org characterization Poisson point process independence adding independent copies superposition thinning characterization probability distributions sufficient statistic
site:arxiv.org "Convolution" "Esscher" characterization Poisson distributions exponential family infinitely divisible tilted 2025 2026
~~~
