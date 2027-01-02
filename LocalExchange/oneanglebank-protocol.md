# 81X · How much energy storage is needed at just one splitter setting?

1 January 2027 UTC · [Source cc2f9a2a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cc2f9a2a6644060bf48e4a62b59a30c2d1e8d269) · [Plan](../RESEARCH_PLAN.md)

## Prior work and smallest claim

Take two independent-in-time marginal laws, the incoming and outgoing action at one site. Couplings between the two processes may be causal and have memory. A bounded local inventory limits the difference between their partial sums. Ask for the least asymptotic range per launch for exact reproduction of the entire output law with a fixed initial charge. A constant splitter setting and complementary second arm suffice.

* [Aubrun and Nechita, Prop. 2.5, p. 4](https://arxiv.org/pdf/0707.0211#page=4), [published](https://doi.org/10.1214/08-AIHP175). Strict comparison of exponential moments in the two directions, means and extremes gives stochastic ordering of all sufficiently high convolution powers. This is the central large-deviation step. The order compares totals and by itself makes no running inventory claim.
* Forward link and alternative proof route in [Mu, Pomatto, Strack and Tamuz, Theorem 6 and Lemma 1, pp. 24–25](https://arxiv.org/pdf/2102.00618#page=24), [published](https://doi.org/10.3982/ECTA19967). They use an independent extra risk to achieve stochastic dominance and discuss the convolution theorem explicitly after Lemma 1. An extra risk can have different correlations and cost from a detector store.
* Related current conservation in [Wachtel, Vollmer and Altaner, Proposition 1, p. 8](https://arxiv.org/pdf/1407.2065#page=8), [published](https://doi.org/10.1103/PhysRevE.92.042132). Adding a gradient leaves the scaled cumulant generating function of a finite-state Markov jump current unchanged. We need finite-horizon, causal statements with no stationary Markov meter assumption.
* [76D](borrowed.md), [81R](runningmiddle.md) and [81W](paythesample.md) already use balance. The last needs access to arbitrarily small fractions. Here programs may know the single fraction. No claim of priority for the ordering, coupling or blocking methods. Search covered accessible preprints, linked references and indexed citations, without exhaustive journal or queueing database coverage.

## Checks before computing

Use one optical input of two units, balanced, and request either zero or two with equal chances. Test whether the maximum signed differences between log exponential means divided by tilt, added for both directions, give the exact limiting width per launch. Necessary via spectral order even for a quantum store. Try to achieve this using quantiles of large block totals and one completed block of delay. Every prefix must work, including the first. A future-dependent schedule fails the claim.

Compare exact integer ranks at block sizes through 1024 against the rate and a separate transport feasibility linear program at small sizes. Hold out five arrivals and a two-draw meter at fraction 3/10. Require agreement within $10^{-8}$ for the transport widths and no finite block crossing the analytic lower bound beyond $10^{-9}$. Inspect causal output marginals and lag for seeded simulations. Deliberately allow correlated payments and an independent one-step delay. Reject any inference of individual matching from equality in law alone.

For a finite test preselect 32 shots per reset, balanced input, width two and fill one. Compare paying at least 44 units with receiving at least 43. Use the exact one-sided 1% count test over 10,000 independent resets. Report power and the largest null rate still rejected at the chosen threshold. Treat one such test as primary. A record of indications without local energy calibration cannot run this comparison.

## Search log

~~~text
asymptotic Wasserstein infinity distance convolution powers probability distributions logarithmic moment generating functions Aubrun Nechita asymptotic stochastic order normalized sums
site:arxiv.org "stochastic domination" "convolution powers" Laplace transform Aubrun Nechita Catalytic
site:arxiv.org infinity transportation distance convolution powers bounded random variables asymptotic stochastic dominance cumulant generating function additive statistics independent sums
site:arxiv.org monotone additive statistics independent risks cumulant generating functions stochastic dominance large numbers Pomatto Mu Strack Tamuz
site:arxiv.org boundary terms change large deviation statistics current reservoir conservation finite Markov systems stochastic thermodynamics gauge invariance scaled cumulant generating
site:arxiv.org full counting statistics conservation zero frequency current noise finite charge storage displacement quantum transport identical cumulants different contacts
site:arxiv.org bounded perturbation exponential equivalence large deviations additive functionals finite inventory currents counting statistics conservation law
site:arxiv.org departure process independence input output queueing Bernoulli bounded queue Burke theorem tandem stationarity independent departures uniqueness
site:arxiv.org "energy conservation" photon counting beam splitter bounded stores correlated energy detector independent blocks moment generating
site:arxiv.org quantum measurement large deviations independent outputs repeated operations conserved quantities bounded inventory cumulative energy statistics memory
Aubrun Nechita stochastic domination iterated convolutions Laplace transforms large deviations theorem arxiv
site:arxiv.org "Monotone additive statistics" "stochastic dominance" large number iid condition cumulant generating functions theorem
site:arxiv.org "asymptotic" "convolution" "stochastic dominance" ordered vector space Aubrun asymptotic order Fritz probability applications additive invariants 2026
site:arxiv.org "asymptotic" "Wasserstein" infinity normalized convolutions stochastic dominance risk entropic distances stochastic order rate supremum
site:arxiv.org causal coupling random walks transport martingale L infinity deterministic bound displacement strong approximation block coupling delay sample
site:arxiv.org energy harvesting finite battery storing block Markov scheme previous block energy arrival consumption independent energy management rate
site:arxiv.org optical energy storage iid payment sequences catalytic stochastic dominance battery work extraction deterministic finite costs cumulant order
site:arxiv.org stochastic dominance Aubrun Nechita Strack Fritz large deviations catalytic transform 2025 2026
~~~
