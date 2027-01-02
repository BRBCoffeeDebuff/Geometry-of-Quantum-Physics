# 91F · Can we measure the starting reserve instead of assuming what is on hand at the mark?

2 January 2027 UTC · [Source 5dd5f0c9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5dd5f0c936cd4af041cbc415a07f4ea39e40b2ee) · [Plan](../RESEARCH_PLAN.md)

## Question and prior work

Can a random stop bound final mean squared error from a reference energy without assuming that the first mark has exactly one unit available? Try [91A's reserve moment and aggregates](threeaverages.md) together with [91D's inspection statistic](lagarea.md). Allow storage as in [91E](binclock.md), no rate bound and no positive minimum deposit. Seek a universal correction sharp in order even for small inspection signals. Retain a fixed cumulative incident energy on each realization, as well as the absence of outside funding and refunds. No independent or uniform mark law.

* [Yang and Ulukus, Optimal Packet Scheduling in an Energy Harvesting Communication System, Eq. (3)](https://arxiv.org/pdf/1010.1295#page=6), later published in IEEE Transactions on Communications, constrain what can have been spent by the energy harvested so far. The upper bound on cumulative use is standard. [The 91A screen](threeaverages-protocol.md) covers random inspection and moment problems. [91D](lagarea-protocol.md) places heat at earliest times subject to a rate. Here we need an obstruction only for amounts above the original balance plus input at the mark.
* [Waudby-Smith and Ramdas, Estimating means of bounded random variables by betting, §4, Proposition 2](https://arxiv.org/pdf/2010.09686#page=13) give the underlying nonnegative product method. Use a single fixed coefficient and a fixed batch count. The elementary product proof will suffice. Evidence from indexed papers on tail moments and pulse readout does not establish priority for this combination.

## Before calculating

Three independent sampling arms. One measures the initial reserve statistic, the second records full heat both in total and for marks preceding a uniform inspection, the third stops at inspection and measures flags and heat. No pairing of a reserve with its subsequent load. Check the clean fixed-output case, a variable reserve, a terminal-only discharge, a nonuniform tag, a burst beyond the available energy, and a receipt funded by outside energy. Compare to a narrowband single photon in equal-weight temporal segments with ordinary absorption and both an empty and a separately prepared store.

Choose fixed linearization parameter .02 for the timing correction. Test whether full mean squared error is below .10. Allow .01 adverse bias on the entire linear statistic. Use 20000 independent blocks each with 16 launches per arm. Multiply factors $1+(.09-Z)/128$ for the block score $Z$. Require product at least 200 and nonnegative mean score, one-sided risk .005 conditional on bounded readouts and calibration. Underlying reserve in $[0,1]$ for this forecast. Keep misses, saturations and late tags. Compare small continuing amounts .005, .01, .02 and .04. Use direct path integration and independent discrete optimization with mesh refinement and $10^{-8}$ deterministic tolerance. Hold out a low-frequency mixed reserve distribution and late release. Seed 91006.

## Search log

~~~text
energy harvesting causality energy arrival curve upper bound cumulative energy offline scheduling battery integral area under curve variance energy release
site:arxiv.org energy causality constraints energy harvesting available cumulative curve initial battery theorem Tutuncuoglu
moment inequalities upper partial moment excess shortfall integrated stop loss bounded variance positive second moment asymmetric mean Markov inequality calibration bounds optimal transport positive part
site:arxiv.org inequalities first second moments positive part optimal moment inequalities downside risk stop loss excess stochastic ordering integrated tails
optical calorimetry photon pulse deposited energy variance measured at random shutter time total divided energy initial detector reserve pulse bounds
Cauchy Schwarz energy release variance upper bound moment random variable supported by another initial stock cumulative detector gate time light
site:arxiv.org Estimating means of bounded random variables by betting §4 Proposition 2
~~~
