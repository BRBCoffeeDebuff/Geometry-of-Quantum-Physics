# 67J · Can randomized routing and actual payments replace the mixer response calibration?

31 December 2026 UTC · [Source 00363bcf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/00363bcf5a19431c072a6ed9076209ad9079f762) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and prior work

Fix two input arms and four separate stores, one for each direct or recombined port. On every launch a fresh random choice after the field is committed sends both arms directly to the two lamps or through a balanced sum/difference mixer to two other lamps. There is no income at idle receivers. The alternative may use arbitrary histories and varying pulse energies with an upper bound on **mean total** input over all gates, arbitrary loss and missed marks. Every credited mark must remove one calibrated unit at that lamp. Can the [common bill](equalfeed.md) on direct gates plus the number of paid bright marks exceed an optical bound, without any lower response requirement?

* [Oppenheim and Wehner, Eqs. (5)–(7)](https://arxiv.org/pdf/1004.2507#page=2), [Science](https://doi.org/10.1126/science.1192065), and [Ren and Fan, Eq. (3)](https://arxiv.org/pdf/1312.6744#page=1), [PRA](https://doi.org/10.1103/PhysRevA.90.052110), give the fine-grained uncertainty comparison with a distribution of measurement choices. Treat the largest eigenvalue of a weighted sum of projectors as established. [64K](twotilts.md) uses two tilted analyzers and an excursion of the accumulated energy difference. [64J](pairroute.md) and [64L](twoerrors.md) use two selected rows to bound input fluctuations. Here one setting requires a *history-dependent minimum bill* for a repeated destination. In the other count payments at one fixed output.
* [Van Himbeeck et al., Eq. (3)](https://arxiv.org/pdf/1612.06828#page=4), [Quantum](https://doi.org/10.22331/q-2017-11-18-33), distinguish average and individual energy assumptions in prepare-and-measure tests. [67F](twodark-protocol.md) records the delayed-choice experiments and classical competitors, including prior anticorrelation work. [67I](refillcap.md) explains the cost of a lower response calibration. Searches included memory, variable energy, detector thresholds and weighted two-basis tests. No inference of priority. An ordinary powered binary counter does not establish a payment hypothesis.

## Comparison decided before computation

Use $n=192$ launches per block, probability $p=1/3$ for direct and $1-p$ for mixed, and a half unit of initial and usable storage per lamp. At most one credited mark per receiver per gate. Count only sole direct reports but retain every gate. Count the bright report even in a mixed coincidence. Score $(P+N_{\rm bright}-K_{\rm bright})/n$, where $P$ is 67H's direct common bill. Require an upper bound of one on the mean incident energy in units of the mark. The source may know all previous settings, fields and records. The null gives no click probability law other than physical funding. Explicitly break the independence of the current setting, relax payment, and allow more stored energy. Check the optical bound by direct mode propagation, independent eigensolution and grid refinement at $p=0,1/3,1/2,1$ and held-out $.2,.8$, with $10^{-9}$ agreement of the exact value and eigensolution. Do not infer that the entire score can saturate the per-field limit.

The quantum benchmark sends one occupied input mode with numbers 0, 1, 2 of probabilities .001, .998, .001. Independent .99 probability of absorption for a photon reaching each lamp, recovered counters, .00001 independent false flag probability per gate per active channel. Use .996 contrast with independent per-photon phase noise. Check perfect states, .95 absorption, .95 contrast, zero contrast and one-unit stores as controls. Include independent enumerations of the count law and the finite expected bill. Compute the tolerance to source energy and mark miscalibration. The primary rejection rule is above .885 for 80,000 independent blocks, mean adverse score bias at most .004. Seed 67010. Distinguish memory within blocks from independence across blocks. If the separation fails, retain the result.

## Search log

~~~text
site:arxiv.org delayed-choice single photon classical light finite energy conservation detector stores click energy witness memory random path recombination anticorrelation
site:arxiv.org wave particle duality absolute energy constraint interferometer photon detector threshold hidden variable model delayed choice interference which path photons local
site:arxiv.org complementarity detector efficiency loophole anticorrelation single photon delayed choice local energy constraint empty wave memory Absorption
site:arxiv.org visibility predictability inequalities intensity averages unconditioned visibility detector efficiency fair sampling single photon energy conservation dark counts complementarity
"energy conservation" beam splitter single photon delayed choice interference energy absorption click detector local random variable experiment 2026
site:arxiv.org "interferometer" "average energy" wave particle duality classical energy witness complementarity interference device independent thresholds detector energy absorption
site:arxiv.org fine grained uncertainty two measurements biased qubit BB84 bases probabilities optimal retrieval guessing angle eigenvalue bound
site:arxiv.org two observables maximum probability sum unequal weighted mutually unbiased bases Landau Pollak maximal probability inequality qubit predictability visibility
site:arxiv.org detection efficiency average energy classical pulse model dimension witness one-bit single photon interferometer delayed choice energy conservation prepare measure 2026
site:arxiv.org semi device independent energy mean bound optical states classical deterministic energy witness conditional photon average threshold device prepare measure
site:arxiv.org 2026 guessing probability weighted fine grained uncertainty relation binary qubit two angle random access code biased measurement BB84
~~~
