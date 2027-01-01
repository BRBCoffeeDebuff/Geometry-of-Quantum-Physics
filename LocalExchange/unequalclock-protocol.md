# 74S · Do the best three timers still work when the selected pair gets unequal shares?

1 January 2027 UTC · [Source 5b2abb15](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5b2abb1564366a15b49baaebd71871804dbd9cd4) · [Plan](../RESEARCH_PLAN.md)

## Screen and comparison

Keep [74R](stopdelay.md), except that each selected pair can receive any two complementary shares $p,1-p$. Require the same local response function, independent of the partner, for every division. Include arbitrary shared seeds. First test the least possible worst double rate at fixed delay with a common first-time law, arm probabilities proportional to intensity and no misses. Then bound what could be achieved with continuous response times controlled separately for each seed. Distinguish continuity of a probability from continuity of the underlying timer.

* The exact half-input obstruction and the sharp sorted-timer construction are [74R](stopdelay.md#proof-and-a-schedule-attaining-the-optimum). Its [screen](stopdelay-protocol.md) covers three-bit anticorrelation and sharp couplings. [Shah, Mehta and Yim, Thm. 1](https://arxiv.org/pdf/0909.1241#page=7), [IEEE Trans. Commun.](https://doi.org/10.1109/TCOMM.2010.06.090266), optimize a common metric-to-time map with a vulnerable interval and maximum deadline. Discrete solutions are prior work. Their independent metric model and goal of choosing the best metric differ from complementary shares, arbitrary shared seeds and the prescribed joint distribution of first time and label.
* [Bavarian et al., introduction and model](https://theoryofcomputing.org/articles/v016a012/), Theory of Computing 16 (2020), study shared-randomness sampling by parties that each see a distribution. They seek agreement between outputs. Our arms each receive one scalar and require one early mark. [Maximal coupling, Example 5.9](https://www.maths.dur.ac.uk/stats/courses/Proba34/1617Probability34H.pdf#page=15) gives the standard fact behind a change-of-winner lower bound. [Sassoli de Bianchi, §10](https://arxiv.org/pdf/2612.07917) and [Kadri, §V](https://arxiv.org/pdf/2612.10051) are already credited for the race and timing distinctions in [74Q](turnclock-protocol.md).
* Searches covered shared random sampling, relay timers, quantile couplings, threshold regularity and decision margins. Only selected texts and index records were accessible. No priority claim.

## Predeclare

1. Keep the three stations, active pairs only, normalized deadline one, and the rotation CDF $F(t)=1-\cos^4(\pi t/2)$ from 74Q. Compare with ordinary single-excitation arm measurement and an independent delay. Require $p_i F(t)$ for the first record at each selected station. At fixed veto delay seek the exact minimax double rate over all pairs and all divisions, retaining monotone local timers if possible. Test an alternative requiring a common Hölder bound on each seed's times clipped at one. Examine the effect of the deadline. Include zero inputs, a fixed known pair, finite errors, equality, a discontinuous control and a third active input as a domain check.
2. Test every ordered pair, five or more interior divisions including .17 and .70, at delays .10, .50 and 1 on at least 100,000 independent draws per configuration. Use direct time scheduling, analytic marginals and an independent enumeration or quadrature. Flag absolute discrepancies above .008. Also try arbitrary bounded-slope schedules with and without misses, check the inference pathwise. Seed 74019. Sweeps over settings sharing seeds are diagnostics only.
3. Sole prospective contrast for the regularity premise, one selected pair, shares .46, .50 and .54 at station 1, delay at least .10. For each seed assume the two potential timers clipped to the deadline move at most one unit of time per unit share. Compare station 1's change of first rate with doubles or first time at or after .92 at the middle share. Misses always count as late. Include independent calibration, .002 bias per rate, 16,384 independent launches per setting, one-sided .001 Hoeffding threshold and 20,000 synthetic experiments. This tests a specified electronics model. Do not infer faster-than-light communication, quantum exclusivity or a fixed action scale.

## Search log

~~~text
"exponential race" "shared randomness" distributed sampling one categorical draw weight proportional choice local exponential clocks Gumbel max choice models continuity
"competing risks" hazard "independence" winner independent waiting time competing clocks generalized Marshall Olkin correlated thresholds min stability characterization
Luce choice axiom Yellott "Thurstone" random utility invariance independent choices dependent errors shared randomness continuous probabilities race alternatives
distributed "correlated sampling" local categorical distribution proportional selection communication sum weights sampling lower bound protocols public randomness
"exponential clocks" "weighted" distributed sampling leader election CSMA delay timers probability collisions guard interval wireless fair selection backoff
"selection" "timer" collision probability optimal timer mapping vulnerable window relay selection dependent network nodes opportunistic wireless distribution
"finite propagation" hidden thresholds model coincidence single photons local model arbitrary beam splitter ratio detection probability anticorrelation unequal arms
"hidden measurement" "simplex" variables normalized threshold time race dependence quantum probabilities Sassoli Kadri angle arbitrary detector thresholds shared randomness
"shared randomness" universal coupling simultaneous maximal coupling Bernoulli variables probability one out of three marginal outcomes probability weighted sampling positive orthant
"first" "second" exponential clock correlated race timer distributions maximal gap dependent ordered marginals delay inhibition model
"race models" response times selective influence dependent redundant signal distributions context dependence first arrival probability monotone
"maximal coupling" random categorical outputs p shared random variable monotone Gumbel max categorical structural theorem counterfactual noise stability
local inputs randomized threshold rounding "shared" "correlated sampling" dependent choices binary non-interactive sampling complementary thresholds
exactly one local timer probability proportional weights "exponential" distributed timers network collision probability first relay CSMA shared random seed
"shared randomness" "communication" classical optical waves detector response unequal polarization threshold probability classical model split wave first arrival time joint local
"bounded" switching probability stable randomized maps Lipschitz margin anti concentration random classifiers randomized threshold p-sampler robust rounding
"quantum probabilities" "burning fuses" duration normalized thresholds necessity arbitrary winner distribution Kadri simplex
probability Lipschitz coupling Bernoulli processes random path bounded speed time anti-concentration margin "decision boundary" robust classification noise lower probability
joint distribution winner and time independent competing risks characterization proportional hazards latent times random variables arxiv
distributed contest fair selection optimal vulnerability window probability collision timer monotone Lipschitz bound selection fairness nodes energy timers
Hölder continuity threshold first passage time inverse distribution coupling hitting time jump behavior continuous time common random numbers uniform p Bernoulli process
noise stability randomized rounding Lipschitz threshold marginal Bernoulli confidence margin lower bounds probability shared randomness coupling p
"quantile" "Hölder" density "inverse" first arrival times boundary density distribution near endpoint power law
"competition" race activation uniform threshold hidden measurements two detectors rotation threshold last firing time occupation Kadri Sassoli holding one simultaneous
"weighted" distributed timer selection shared randomness monotonic best node collisions arbitrary scores fairness clock vulnerability window by selection time
"maximal coupling" Bernoulli variables common uniform indicator order lower bound probability total variation Thorisson theorem
"time" "race" continuity of stochastic first passage dynamics boundary threshold crossings regularity transversality detector
~~~
