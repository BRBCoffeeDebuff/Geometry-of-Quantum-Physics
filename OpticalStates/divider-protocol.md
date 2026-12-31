# 44E · Can a single splitter sweep constrain the amount and its destination?

30 December 2026 UTC · [Source 08bce87](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/08bce878a72019072edc57f6c0eb826b9147e076) · [Plan](../RESEARCH_PLAN.md)

## Claim to screen

Use fresh pulses in one channel, a blank second input, a continuously variable passive two-port splitter and two meters reporting any nonnegative action in external units. Include blanks. Vary one splitting angle while the **distribution** of the sum stays fixed. Ask if equality in a comparison of statistical speed and fluctuations of the action difference can fix the unit, support and conditional distribution without assuming photon counts, division into smaller channels or a Poisson source.

## Closest results

* [Nair, Eqs. (12)–(14)](https://arxiv.org/pdf/1804.02211#page=3), [Phys. Rev. Lett. 121, 230801](https://doi.org/10.1103/PhysRevLett.121.230801), gets angle Fisher information four times mean photon number and the counting formula for transmittance. Photon sectors and the bosonic channel are already specified. Here the direction of inference matters.
* [Ito and Dechant, Eq. (1), Appendix A5–A8](https://arxiv.org/pdf/1810.06832#page=17), [Phys. Rev. X](https://doi.org/10.1103/PhysRevX.10.021056), and [Nicholson et al., Eq. (9) and saturation](https://arxiv.org/pdf/2001.05418#page=4), [Nature Physics](https://doi.org/10.1038/s41567-020-0981-y), give the observable speed limit and its efficient exponential family. [Morris, Annals of Statistics](https://doi.org/10.1214/aos/1176345692) classifies natural exponential families with quadratic variance, including the binomial. These are established mathematical ingredients.
* [Albeverio, Gottschalk and Wu, §4.1 Eq. (9) and following](https://arxiv.org/pdf/math/0501183#page=8) give the integer obstruction for powers of an unequal Bernoulli law. Preprint text checked. See [35R](../OutcomeGeometry/retap-proof.md) for positivity after a second division and [35P](../OutcomeGeometry/meter-proof.md) for an integrated equality along frequency attenuation. [37K](split-proof.md) starts with a positive operator meter on coherent states. [33G](../ActionScale/boundary-proof.md) supplies the quadratic boundary action. None of these premises by itself implies a speed optimum for this experiment.
* Backward and subsequent searches included loss sensing, statistical speed limits, natural families, divisible transforms and attempts to reconstruct quantum probabilities. Access to some journal material was limited to preprints or indexed extracts. No priority inference. The narrow question is a pooled comparison in measured units for an arbitrary common sum law, including which noise definition is needed.

## Frozen comparison and failure cases

1. Parameterize by calibrated first fraction $p=\sin^2 u$ from 0 to 1. Require empty dark outputs at endpoints, finite positive mean total and regular square-root paths. Compare statistical speed in angle and the residual $(1-p)X-pY$ divided by $\sqrt{p(1-p)}$, averaging squares uniformly in $p$. Check dimensions and exact equality. Compare a centered variance version. Try to violate either implication by changing the odds, introducing fractional readings, fluctuating the total or breaking the passive assumption. Separate the physical argument for the budgets from the logical consequences of saturation.
2. Standard quantum model with one populated input and ideal number readout gives the binomial conditional on the total. Classical deterministic wave division gives $X=pS$. Include that moving support as a singular control and stochastic routing in continuous external units. No threshold detector assumption. Compare direct finite-sector wave mixing with finite differences of square roots and exact likelihood calculations. Refine integration and differentiation separately. Use deterministic target $10^{-7}$ on resolved cases, document singular failures. Check a mixed preparation with vacuum. Hold out 70/30, vary the amount scale and include a nonintegral total in a proposed unit.
3. For a fixed total of two candidate units compare an equal whole-pulse lottery with independent division at 70/30. Use the middle-event frequency for one prospective test at size and miss probability below .01 with up to .02 absolute classification error, no trials discarded. All other cases are diagnostics. A histogram at a single setting cannot verify a differential premise. No empirical claim.

## Queries

~~~text
1 site:arxiv.org quantum Fisher information beam splitter rotation photon counting optimal number difference variance optimal estimation fixed total Fock binomial loss
2 site:arxiv.org Fisher information beam splitter photon counting loss estimation optimality binomial fixed total input variance angle SU2 quantum metrology
3 site:arxiv.org Cramer Rao equality efficient estimator binomial quadratic variance function exponential family characterization bounded random variable trials positivity integer parameter
4 natural exponential families quadratic variance functions Morris binomial characterization Cramer-Rao equality efficient angle variance support integer NEF
5 site:arxiv.org real power probability distribution Bernoulli characteristic function partly divisible noninteger binomial Laplace transform Albeverio
6 derivation quantization of energy and Born rule minimum Fisher information photon beam splitter double detector statistical distance energy variance binomial exponential family
7 site:arxiv.org derivation discreteness energy number photons binomial from efficient statistical speed variance estimator exponential family angular splitter photon counting 2025
8 site:arxiv.org thermal bosons beam splitter quantum Fisher information two modes Fock states binomial parameter geometry phase variance Fisher matrix pure 2026
9 site:arxiv.org Monras Paris optimal quantum estimation loss bosonic channels photon counting beam splitter Fisher information Fock states Nair
10 site:arxiv.org Nair quantum limited loss sensing estimator beam splitter total photon number idler optimal loss estimation photon counting angle Fisher
11 site:arxiv.org Cramer Rao equality conditions exponential family characterization efficient estimator linear sufficient statistic Cauchy Schwarz
12 site:arxiv.org Fisher speed limit expectation variance saturation efficient speed observable exponential tilt Ito Dechant Nicholson
13 site:arxiv.org tilted binomial law Fisher information variance characterization random number of trials support nonnegative shape parameter Bernoulli divisibility distribution convolution
14 "natural exponential families with quadratic variance functions" theorem Morris binomial six families 1982
15 site:arxiv.org derivation of Born rule beam splitter photon number from statistical information minimal requirements boundary action photon 2025
16 site:arxiv.org 2026 Nair estimation loss parameter photon number information saturation 1804.02211 cited
17 site:arxiv.org 2025 speed limit Ito Dechant time information relation equality geometric statistical speed connections exponential family saturation
18 site:arxiv.org efficient binomial characterization power series NEF Morris V function quadratic binomial integer variance function natural exponential family
~~~
