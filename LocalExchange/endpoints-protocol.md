# 74T · Can one triple of local timers cover all three inputs at once?

1 January 2027 UTC · [Source d19977cf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d19977cfa4007e1c25b0b76a1389bdffa4a19045) · [Plan](../RESEARCH_PLAN.md)

## Scope and literature

For three normalized intensities test whether the delayed veto bound from half inputs is also the exact boundary for one report on **every** division, zeros included. A candidate rearranges the usual inverse CDF so that only two endpoints need compare a local number. Include the possibility of logging the comparator setting alongside the first report.

* [Dimitriev & Zhou, Eq. (7) and Algorithm 1, p. 6](https://papers.neurips.cc/paper_files/paper/2021/file/6e16656a6ee1de7232164767ccfa7920-Paper.pdf#page=6), NeurIPS 2021, explicitly shuffle categories and use inverse CDF intervals, in a method to couple several samples. Sampling a categorical variable by a partition is standard. [Feng & Yin, introduction and model](https://arxiv.org/abs/1802.06686) treat local distributed sampling on networks via communication rounds. Our stations can send only an inhibition after a commitment, have arbitrary shared randomness and must match the joint identity and time of the first mark.
* The delay model, sharp half-input lower bound, backward links to anticorrelation and to Makarov couplings are in [74R and its screen](stopdelay-protocol.md). The [unequal-input extension](unequalclock.md) failed for three equal inputs. [Shah et al., Thm. 1](https://arxiv.org/pdf/0909.1241#page=7), [IEEE Trans. Commun.](https://doi.org/10.1109/TCOMM.2010.06.090266), optimize a different timer objective. [Pellonpää, Thm. 1 and Remark 2](https://arxiv.org/pdf/1308.3154#page=9), [J. Phys. A](https://doi.org/10.1088/1751-8113/47/5/052002), cover the joint-record restriction of [74Q](turnclock-protocol.md). No new principle of quantum detection is claimed.
* Searched proportional selection, distributed sampling, later timer and antithetic work, hidden classical detectors, systematic sampling and sharp probability bounds. Coverage limited to selected public texts and search indexes.

## Checks fixed before computation

1. Use the local information, independent launch, unit gate and nonpreemptive delayed stop in [74R](stopdelay.md). Use the common three-mode rotation CDF and at least one other continuous law. Require a sharp label with the same conditional first time at every point in the closed input triangle. Compare the interval rule with an ideal one-excitation arm measurement and that delay. Check positivity, silence, ties, time rescaling and a transition between zero and tiny positive inputs. Attempt to remove the late report where it would be costly. Avoid asserting optimal nonzero rates on the interior without proof.
2. Run explicit local timers on at least 100,000 draws per case at delays .10, .50, 1 and near onset, seed 74020. Check joint first CDFs to .008, compare quadrature at two resolutions or exact interval enumeration, include vertices, half inputs, held-out .61/.27/.12, a balanced triple, fixed roles, an incorrect threshold and independent stop errors. No fits on the test settings.
3. One prospective test at .10. Prelog whether an early reader's own comparator threshold is at most .5. Score one if the winner is an early reader with that flag. Compare a random sign superposition of the first two arms with a fair mixture of the two axes. Keep all launches. Use .005 bias per rate, independent samples, one-sided .001 Hoeffding targets at a midpoint and simulate 20,000 experiments. All other contrasts exploratory. A programmable classical receiver can use its share as a number. A physical quantum apparatus has access only to the incident state and independent auxiliary systems.

## Search log

~~~text
distributed categorical sampling probabilities local weights one hot output shared randomness timers finite deadline
distributed weighted leader election local probabilities random threshold exact proportional weights exponential race communication
sample three outcomes probability simplex inverse CDF two simultaneous thresholds shared randomness endpoint categorical conditional probability
dependent randomized rounding shared uniform three variables preserving marginals sum one pivotal sampling systematic sampling
distributed contention resolution local timer proportional fairness selection weights collision relay timers vulnerable period
local distributed simulation single photon with hidden variables time delayed anticorrelation threshold multiple modes
"systematic sampling" 1 unequal probability inclusion Madow 1949 cumulative inverse discrete distribution weighted one
weighted reservoir sampling priority sampling Efraimidis 2006 local probabilities priority exponential race
single photon N arms click detector threshold coincidence detectors shared randomness classical wave model threshold Grangier
distributed sampling no communication local probability simplex exact select categorical decentralized sampling shared seed Bernoulli race
three receiver shared randomness timers delayed stop signal minimum separation arbitrary probability proportional selection
quantile coupling minimal probability difference Makarov time deadline guard interval optimal selection 2026
CARMS categorical antithetic NeurIPS 2021 Algorithm 1 cited by inverse CDF categorical sampling
"Optimal Timer Based Selection Schemes" delay timer more recent cited by feedback fairness correlation selection timer relay
Feng Yin distributed sampling local counting shared randomness round LOCAL model sampling perfect 2025
site:arxiv.org distributed "categorical sampling" exponential race Bernoulli factory shared randomness local weights endpoint 2026
Makarov bounds sharpness coupling 2025 relaxation risk aggregation CDF difference probability treatment effects
~~~
