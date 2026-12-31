# 44F · Does conservation of the average suffice?

30 December 2026 UTC · [Source eae0dff](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/eae0dff8ba663ebef832c34bec814fd6029f3a9b) · [Plan](../RESEARCH_PLAN.md)

## Nearest work and scope

[44E, Eq. (2)](divider-proof.md) gives the positive tilt $p^x(1-p)^y$ in units of the candidate spacing even if the total distribution varies. Study laws of this form with **constant mean total** at all settings, including 0 and 1. Ask separately about whole readings, their division and the effect of an upper bound.

* Stopped Bernoulli samples already have the count likelihood above. The Fisher information identity with expected sample size is standard. See [Objective Priors under Sequential Experimentation, p. 3, information lemma](https://www2.stat.duke.edu/~berger/papers/OB-sequential.pdf#page=3) via indexed extract only, direct access failed. [Mendo, IEEE Communications Letters](https://doi.org/10.1109/LCOMM.2009.091128), [opening sequential rule](https://arxiv.org/pdf/0904.3812#page=1), uses a fixed success target. A varying total by itself presents no puzzle.
* [Mendo, Eqs. (2)–(4), Algorithm 1 and square-root example](https://arxiv.org/pdf/1612.08923#page=3), [Stochastic Processes and their Applications](https://doi.org/10.1016/j.spa.2018.11.017), uses positive series to simulate a success with a prescribed probability from a coin. Fractional success probabilities are distinct from a fractional **reported amount** in the exponent with constant mean and matching information. [Fractional binomial laws, Definition 1.2](https://arxiv.org/pdf/2408.12011#page=4), [Mathematische Annalen](https://doi.org/10.1007/s00208-026-03424-6), have a setting-dependent normalizer in general.
* Searched neighboring positive representations, mixture identifiability, Bernstein polynomials, sequential information and subsequent Bernoulli factories. Access incomplete. No claim of priority. The target is the exact physical premise of common mean, finite costs and calibrated empty ports. A mathematical distribution is sufficient as a counterexample to this implication. A passive physical realization would be a separate question.

## Checks fixed before calculation

1. Try a bounded stopping tree with constant mean count and dependent allocation. Then try a fractional exponent and positive tail with compensated mean. Look for endpoint discontinuity, divergent budgets, hidden changes in the mean and a cutoff obstruction. Include a deliberately uncompensated control. If only a bounded support theorem holds, distinguish that physical restriction.
2. Compare explicit atom sums to analytic identities, taking care with high-order rare events. Refine truncation separately from setting and sampling. Include $p=.7$, $.5$, $.1$, $.01$, both endpoints and a range of cutoffs. Target $10^{-7}$ on resolved finite moments. Use only formulas for independent sums of moments when the support is too large to enumerate, and check a small version by direct enumeration.
3. Compare with a passive splitter and a fixed source. Use the unconditional probability of total one at $p=.1,.9$ as a conservation diagnostic on a bounded example. Require absolute instrumental bias at most .02 per setting. Budget .01 false alarm and .01 miss. Other checks exploratory.

## Queries

~~~text
1 site:arxiv.org Bernoulli factory power series non integer p^a expected number of tosses bounded complexity stopping times
2 site:arxiv.org sequential estimation binomial complete sufficient statistic stopping rules expected sample size constant Bernoulli sampling non binomial
3 site:arxiv.org Fisher information sequential experiments Wald expected sample size equality Bernoulli stopping time
4 site:arxiv.org mixtures beta density uniform arbitrary parameters identifiability beta mixtures integer counterexample powers
5 site:arxiv.org binomial likelihood real powers p^x (1-p)^y positive sum constant binomial family generalization random n
6 site:arxiv.org Bernoulli factory cost fractional exponent power series nonnegative coefficients Mendo Nacu Peres exact probability
7 site:arxiv.org representation of unity positive generalized Bernstein polynomials noninteger exponents generalized binomial distribution continuous fractional counts
8 site:arxiv.org mixture beta distribution identifiability linear independence parameters mixture uniform density 2026
9 site:arxiv.org curved exponential family nonnegative unbiased estimation negative binomial binomial sequential stopping rules
10 site:arxiv.org noninteger binomial distribution normalized p^x q^y partition of unity beta B splines probability
11 "Fisher information" sequential sampling plan stopping rule expected sample size Wolfowitz identity sequential Cramer Rao Bernoulli Girshick
12 site:arxiv.org Bernoulli factory power functions 2026 Mendo expected number of inputs Nacu estimator p^a
13 site:arxiv.org beta mixtures non identifiable mixture finite beta binomial distribution beta density powers p
14 site:arxiv.org binomially bounded functions fast Bernoulli factories exact identity Bernstein polynomials coin sequences Keane O Brien
15 site:arxiv.org predictable quadratic variation stopping rules binomial Pólya likelihood Wald probability sequential sample expected value
~~~

## Further screen for the tail question

For the extension from bounded totals to bounded moments compare the finite Dirichlet mixture [Theorems 2, 7 and 12](https://arxiv.org/pdf/2603.21914) and [Beta and Dirichlet kernels, pp. 8–9](https://arxiv.org/pdf/2608.08597#page=8), both consulted as 2026 preprints. The unit shift relation of beta kernels is precisely the addition of a trial. Finite mixtures at fixed mass and identifiability of mixing measures differ from positivity of a possibly continuous representation of the constant with unbounded exponents. No priority claim. This extra check concerns the extension after the finite computations.

~~~text
16 site:arxiv.org fractional exponents beta mixture derivatives at zero analytic Dirichlet mixture identifiability uniform moments endpoints generalized power series integer support
17 site:arxiv.org analytic generating function absolutely monotone Laplace transform integer exponents probability generating function positivity at zero discrete lattice support
18 site:arxiv.org integer power beta mixtures finite support nonidentifiability bounded parameters Dirichlet kernels identifiability 2025 2026
~~~
