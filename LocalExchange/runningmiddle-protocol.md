# 81R · Can we predict a variable payment without looking inside the store?

1 January 2027 UTC · [Source cb17cb65](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cb17cb65a67cdb77631a02577d8d761bd6193715) · [Plan](../RESEARCH_PLAN.md)

## Problem

[76D](borrowed.md) already gives a stationary covariance test. Drop stationarity. Require all settled consecutive blocks of recorded amounts minus known input to have magnitude at most the inventory width $W$. Can one rule announced before each deposit capture its predictable component from the visible past alone? Aim for a pathwise inequality with the best possible leading coefficient and worst starting cost, plus a finite test. Compare the same rule under fresh stores. Keep unknown initial fill, allow arbitrary non-Markov records, and distinguish a forecast of excess amount from a prediction of the port.

## Literature checkpoint

* Horikoshi and Takemura, [§2.2.1, Eqs. 16–17, Lemma 2](https://arxiv.org/pdf/math/0703743#page=9), [Stochastic Processes Appl.](https://doi.org/10.1016/j.spa.2007.11.007), use the negative running sum and a telescoping square for fair coin moves. Replacing the number of moves by the sum of squared changes is immediate. Test whether tracking the midpoint of the observed range gives a sharp **bounded** score for arbitrary steps in a strip of unknown offset.
* Beiglböck and Siorpaes, [Theorem 1.2, Eqs. 1.1–1.2](https://arxiv.org/pdf/1305.6188#page=2), [Bernoulli](https://doi.org/10.3150/13-BEJ570), pathwise Davis inequalities using a bounded adapted integrand. Their quantity is the **square root** of quadratic variation against the running maximum. [Dubins, Gilat and Meilijson, abstract](https://arxiv.org/abs/0807.3571) study expected diameter relative to final standard deviation. [Martingale inequalities and deterministic counterparts, abstract](https://arxiv.org/abs/1401.4698) gives the broader proof method.
* Compare the [stationary block variance](borrowed.md) and [unknown initial offset](launchlog.md) in this repository. Later indexed results, market models, pathwise hedges and storage included in the search. No priority claim for the trading identity or its specialization.

## Registered checks

Set input two, width one. Try a symmetric two-level store with switch probability 1/8, a fresh reset each time, deterministic delaying rules, continuous and nonstationary histories, a known first fill, and imperfect cumulative readings. Enumerate paths on a small lattice and compare with an independent minimax recursion over feasible next deposits. Check inequalities and sharp examples to $10^{-10}$. Seed 81018, two sample sizes, Monte Carlo tolerance .005 on long-run mean scores. Test the conditional-mean null once at .01 with predictable bounded scores, including unknown readouts. No postselection on range or unseen inventory.

## Search log

~~~text
site:arxiv.org pathwise quadratic variation bounded price range trading strategy mean reversion game theoretic probability Vovk discrete sums guaranteed gain
site:arxiv.org "quadratic variation" "trading" pathwise "range" drawdown market making discrete intraday prediction bounded price volatility trading mean reversion
site:arxiv.org model free variance swap pathwise superhedging quadratic variation martingale running maximum range trading gain bounded increments discrete
site:arxiv.org discrete pathwise martingale inequalities running maximum minimum "range" quadratic variation hedge range squared sharp deterministic price
site:arxiv.org online prediction bounded partial sums squared increments quadratic variation sequential betting predictability martingale deterministic sequence
site:arxiv.org finite capacity energy storage deviations cumulative energy predictors online prediction next increment bounded sum stock martingale mean reversion
site:arxiv.org bounded partial sums stationary process conditional expectation predictable part martingale variance coboundary increment bounded stationary sequences
site:arxiv.org discrete time sharp martingale inequalities "range" diameter quadratic variation conditional mean Azema Yor Skorokhod pathwise maximum minimum
site:arxiv.org deterministic probabilistic martingale trading volatility capture contrarian strategy quadratic variation Shafer Vovk capital bounded price fluctuation
site:arxiv.org "pathwise" trading gains "realized variance" discrete dynamic trading drawdown portfolio harvesting variance bounded price 2026
"range" "quadratic variation" sharp maximal martingale diameter Dubins Gilat expected diameter bounded martingale price extremes
"variance swaps" pathwise hedging realized variance bounded trading Carr Madan identity log contract discrete
"quadratic variation" "contrarian" pathwise trading gains bounded price discrete time volatility harvesting online betting Skeptic Vovk
"variance" "bounded" pathwise martingale range max min drawdown sharp pathwise inequality conditional diameter variance price pathwise bound
site:arxiv.org "pathwise" "range" "maximum" martingale diameter sharp range Brownian increments bounded variance finite time Dubins Gilat Meilijson
site:arxiv.org Vovk Shafer portfolio gambling bounded market paths price square identity discrete time "contrarian" strategy quadratic variation
site:arxiv.org pathwise martingale inequalities discrete hedging running maximum quadratic variation Davis Burkholder Gundy Beiglbock Siorpaes
site:arxiv.org "midrange" deterministic online trading strategy prediction running range support resistance bounded time series cumulative increments 2026
site:arxiv.org "contrarian" coin betting adversarial partial sums bounded deviations random walk squared increments sharp deterministic gambling strategy
site:arxiv.org "finite storage" anticorrelated noise fluctuation suppressed hyperuniform time series constrained sums utility prediction coboundary
site:arxiv.org "contrarian" "fair-coin game" capital strategy convergence Takemura 2026 pathwise hedging quadratic growth
site:arxiv.org "pathwise versions" "Davis" sharp pathwise inequality Beiglbock quadratic variation optimal martingale hedge 2025 2026
site:arxiv.org martingale range mean square sharp expected range Dubins Gilat max min discrete martingales terminal range
site:arxiv.org "range" "variation" pathwise bounded price best trading approach mean reversion quadratic increments prediction bounded gains
~~~
