# 64F · Can a fixed energy allowance per launch produce the same joint record?

31 December 2026 UTC · [Source 70287211](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/70287211be84b916a1621c1a172b0289844ca103) · [Plan](../RESEARCH_PLAN.md)

## Question and prior

Start with the energy channel in [64E](oneprize.md). Test a noiseless classical preparation supplying exactly its integrated energy on **each launch**, no additional power or significant initial meter stock. More generally allow a fixed bound proportional to incident field energy. Ask whether independent conservation through a single delay allows even a random retained fraction, before imposing boost covariance or count statistics. Price reproduction of the conventional joint target with a separate reserve or errors in the law.

* [Cufaro Petroni, p. 7](https://arxiv.org/pdf/0708.1239#page=7), [Physica A](https://doi.org/10.1016/j.physa.2007.11.036), states the classical obstruction to bounded nondegenerate infinitely divisible laws. [64B](colorcost.md) already implies infinite divisibility given its additional regularity and symmetry. Try using only variance consistency on descendant profiles and a proportional cap. Compare the [smoothing transform](https://arxiv.org/pdf/0906.3133#page=2), where copies typically share one law. Here the pulse shape changes on every branch.
* [40F §1](../OpticalStates/reserve-proof.md) gives the exact simultaneous reserve for a discrete menu using tail domination. Apply the one-source continuous bound and the elementary expected excess formula here. Treat reserve pricing and the standard maximum variance for bounded observations as prior. [33V](../ActionScale/spectrum-proof.md) already gives the corresponding coherent-state energy distribution. A coherent state's energy is not sharp.
* Public searches include bounded laws, charge accounting, actuarial tails and optical energy. An unmeasured amplifier supply would invalidate a bound on the energy of the whole apparatus. No priority claim.

## Design

For the [64D](logmatch.md) reference pulse, choose $A=d=1$, mean count one and the same log error bound 0.02. Compute a conservative minimum excess using an allowance of 2.25 energy units, larger than the mean. The primary threshold is a recorded energy above 2.32. Include a fixed energy clamp, a fully powered random comparator and a calibrated bound on altered records. Test the mean-energy allowance as well. Keep the rare high end. Compare analytical conditioning, spectral quadrature and 200,000 independent simulated launches with seed 64006. For the threshold probability use 20,000 primary trials, error budget 0.01 per rate and reject at 0.03 for each specified comparator.

Separately check independent splitting of bounded random retained fractions through delay 0.8 and a held-out delay 1 on that pulse. Use a depth bound at 1, 2, 4, 8 and 16, comparing grouped outputs with explicit paths through eight stages to $10^{-8}$. Break the result by common randomness. For a variance margin use per-node residual at most 0.001 times the squared local cap. Separate simulated variance checks from the threshold test.

## Search log

~~~text
site:arxiv.org bounded support infinitely divisible nondegenerate bounded distribution degenerate compound Poisson tails proof
site:arxiv.org quantum optics coherent states energy fluctuations energy conservation emission classical fixed energy threshold energy photon detection bounded source
site:arxiv.org optimal coupling one sided stochastic order minimal violation probability Strassen one dimensional CDF gap coupling positive part expectation
site:arxiv.org optimal transport stop loss distance coupling expected shortfall positive part sum convex order compound Poisson distribution
site:arxiv.org single photon classical wave continuous energy conservation conditional energy detector clicks accounting calorimeter photon number shot noise energy conservation source 2026
"infinitely divisible" "bounded support" degenerate theorem law variance elementary bounded random variable infinitely divisible law Feller nondegenerate
site:arxiv.org "infinitely divisible" "bounded support" non-degenerate support laws variance distributions classical
site:arxiv.org coherent light full counting statistics compound Poisson laser energy detector probability bounded energy quantum-classical 2026
"compound Poisson" stop loss premium numerical Panjer approximation bounds risk theory insurance exponential compound losses
site:arxiv.org smoothing transform bounded support fixed point weight sum one random variable degenerate independence weighted average variance tree recursive distributions
site:arxiv.org finite variance concentration independent bounded sums maximal variance Bhatia Davis inequality 2026
site:arxiv.org Poisson energy quantum optical detectors calorimeters pulse classical deterministic energy splitting semiclassical bound energy conservation shot noise coherent state energy variance
~~~
