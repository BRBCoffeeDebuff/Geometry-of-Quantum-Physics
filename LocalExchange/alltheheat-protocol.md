# 67L · Can the measured outputs replace a bound on the source?

31 December 2026 UTC · [Source 789245ea](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/789245ea7dcf99cdb48fe7610f6aae87d289fedd) · [Plan](../RESEARCH_PLAN.md)

## Narrow question and previous work

Retain [67J's switch, four stores and paid flags](paidchoice.md). Replace the independent upper bound on mean input energy with a total for all absorbed, escaping and stored energy. Seek a finite range for a block integrator with a guaranteed overflow flag, even for a source adapting to earlier choices with no specified energy distribution. Does a guarantee that holds on the same trials as the payment score suffice?

* [Rusca et al., p. 3 at Fig. 1 and p. 4](https://arxiv.org/pdf/1904.04819#page=3), [PRA](https://doi.org/10.1103/PhysRevA.100.062338), calibrate a power and attenuation to impose the input energy bound for a random number generator. [67J](paidchoice-protocol.md) covers earlier energy constraints, delayed choice and weighted projection bounds. [67I](refillcap.md) bounds what one receiver can use. The additional issue is truncation of the measured **total** with an adaptive source.
* [Romani et al., p. 3, direct-hit energy fractions](https://arxiv.org/pdf/2408.11158#page=3), [journal DOI](https://doi.org/10.1063/5.0234265), demonstrate simultaneous measurements in an optical transition-edge sensor and a phonon receiver. The indexed passage reports 35.1% and 26.4% for that configuration. Direct PDF access failed. [Swordy et al., Fig. 1, Table I and §B on p. 4](https://arxiv.org/pdf/2611.17350#page=4), preprint, study phonon escape, resolution and saturation. Resolution at a calibration peak alone gives no upper bound on all escaped energy. No sufficiency of either apparatus is assumed.
* [Howard et al., §2 and Table 2](https://arxiv.org/pdf/1808.03204), [Probability Surveys](https://doi.org/10.1214/18-PS321), and [Warnke, Theorem 1](https://arxiv.org/pdf/1212.5796#page=2), preprint version, cover the probability tools. See [64K](twotilts.md) for the distinct excursion score. Indexed searches include calorimetry, threshold detectors and concentration. No priority claim.

## Design held fixed before derivation and numerical tests

Use 192 gates per block, 2,000 blocks, direct probability 1/3, capacity .5, unit minimum payment. Subtract the optical eigenvalue times the measured total in payment units from the direct bill plus bright marks less starting allowance. Divide by all launches. Require a proof of safe saturation before using any clipping. Reject above .014 with total adverse change at most .003 per launch averaged over the run. Require false rejection below .001 and power above .95 in the model. No selection on overflow, silence or total. Require independence of current choice given the committed fields and past. Include a valid adaptive source with intense bursts and explicit false positives from omitted waste and a too-low ceiling. Check deterministic inequalities at $10^{-9}$ and the payment recursion against the repeat rule.

Photon comparison as in 67J, independent launches, probabilities .001, .998, .001 of 0, 1, 2 incident photons, equal direct likelihoods, contrast .996, independent absorption .99 and independent spurious probability .00001 per active detector. Account for every absorbed and escaping photon, even on a double or a silence. Use the **unclipped** expected difference as a lower comparison if the capped difference is higher. Check simulated mean within five standard errors plus a proved truncation correction. Seed 67012. Hold out .95 absorption and a case with only final reserves bounded. Report separate calibration and sampling budgets. A counterexample ends the claim under its stated assumptions.

## Search log

~~~text
site:arxiv.org optical witness total energy measurement classical light detector energy conservation finite memory calorimeter output energy test beam splitter anticorrelation visibility energy balance
site:arxiv.org photon statistics calorimetric measurements optical pulse energy electrical substitution radiometry single photon detector efficiency energy accounting losses
site:arxiv.org optical calorimeter single photon detector energy collection efficiency phonon losses thermalization transition edge sensor missing energy incident
site:arxiv.org fully passive energy conservation classical wave model photon duality beam splitter photon detector experiment all output energy total power input intensity late choice
site:arxiv.org optical coherence inequalities photon-number fluctuations intensity correlations classical light beam splitter normalized inequality unbounded pulse energy conditioning single photon anti correlation
site:arxiv.org nonnegative supermartingale bounded wealth quantum optics Bell test trial energy variable unbounded scores expected values memory detector cutoff truncation
"energy budget" input output calorimetry "transition edge" phonons total measured photon energy optical TES 2026 coincidence
site:arxiv.org 2026 energy assumption measured output power monitored energy input measurement random choice prepare-and-measure unbounded energy self testing photon number
site:arxiv.org energy test non-iid detector saturation bounded energy tail clipping optical energy constraint prepare and measure randomness excess photon energy
site:arxiv.org supermartingale conditional Hoeffding lemma range predictable bounded increment infinite negative drift finite upper tail sum bounded differences
site:arxiv.org duality interference path predictability energy conservation calorimeter total measured energy bright port classical fields choice closure wave particle optical instrument
site:arxiv.org "A Transition Edge Sensor" Romani phonon "efficiency" photons combined energy loss "TES" percent 2408
site:arxiv.org "Hoeffding's lemma" "McDiarmid" bounded differences Theorem conditional subgaussian bounds bounded range martingale applications
site:arxiv.org "calorimetric" "energy conservation" single photons witness radiation absorbed energy budget measurements interferometer classical models of light threshold
~~~
