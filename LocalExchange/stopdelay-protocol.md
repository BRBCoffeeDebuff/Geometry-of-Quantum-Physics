# 74R · How long can a stop message take before second records become unavoidable?

1 January 2027 UTC · [Source 5452f1ef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5452f1ef79f5a748458c24ce79b4a0a2289e212b) · [Plan](../RESEARCH_PLAN.md)

## Screen and restricted question

Three fixed local readers. Choose one of the three pairs uniformly, independently of the shared seed, and give each selected reader an identical half-input locally. The third has no input. Allow arbitrary common randomness and arbitrary different timers. Only the first report may send a message to suppress a later one, arriving after a known minimum delay. How small can the unconditional double rate be for a given first-time distribution? Compare with the particular common quarter-turn mechanism of [74Q](turnclock.md).

* [Liang, Spekkens & Wiseman, Eqs. (12)–(13)](https://arxiv.org/pdf/1010.1273#page=9), [Physics Reports](https://doi.org/10.1016/j.physrep.2011.05.001), [erratum](https://doi.org/10.1016/j.physrep.2016.12.001), already give the classical 2/3 anticorrelation limit for three joint bits. This is exactly the no-message limit with perfect time coverage. The application here is a restricted model of local half-inputs. It is not a claim of a new contextuality inequality or an unrestricted Bell test. [56K](../OpticalStates/continuousports.md) studied identical independent rules on all divisions. Shared randomness, a delayed veto and the repeated identical half-inputs change the hypotheses.
* [Tsiatis (1975)](https://doi.org/10.1073/pnas.72.1.20) shows nonidentification of latent competing times. [Zhang & Richardson, Thms. 25 and 27](https://arxiv.org/pdf/2405.08806#page=26), preprint version inspected, treat sharp bounds on the difference of two variables with specified marginals, following Makarov and Frank et al. Here only a mixture of two ordered time distributions is fixed. Distinguish strict and non-strict comparisons and check attainment. Searches covered later work, quantile couplings, scheduling, competing risks and detector communication.
* [Guerreiro et al., Fig. 2 and timing discussion](https://arxiv.org/pdf/1204.1712#page=2), [Phys. Lett. A](https://doi.org/10.1016/j.physleta.2012.05.019), and [Grangier et al., Eq. (7)](https://doi.org/10.1209/0295-5075/1/4/004) precede any new anticorrelation proposal. [16](../PhaseRouting/FollowUp/experiments.md) treats missed launches and accidental coincidences. Selected public texts or index entries only. No priority claim for the extension to finite delays.

## Freeze tests

1. Normalize the gate length to one. Vacant readers are silent in the ideal timer class. A reader given the active input has no information on the partner before another active reader reports. It may have an infinite timer. No preemptive messages. Allow perfect inhibition at and after delay $d$, keep all earlier records. For a sharp construction take a continuous strictly increasing first-time CDF including all trials by the deadline. Seek a lower inequality using the observed sub-CDF that also covers missed events. Check $d=0,1$, empty signals, differing shared times, both reports, a leaked choice and distinguish delayed records from processing latency.
2. Compare the exact three-mode rotation CDF to an alternative shared schedule with identical first records. Check the double rate against numerical integration, random simulations (at least 100,000 independent draws per principal case, tolerance .007) and finite linear programs over timer triples. Check resolution separately and include held-out continuous laws. Use seed 74018.
3. Sole prospective comparison, random pair among three, verify $d\ge.5$, first CDF at .625 minus half that at .125 minus double rate. Keep all launches and budget .01 absolute score bias, one-sided .001 Hoeffding tail over 4,096 independent trials. Compare an ordinary input with 2% vacuum, 97% single and 1% two equal-mode excitations, .95 per-excitation efficiency, .0005 dark probability per active reader per gate. Use the rotation CDF as an illustrative calibrated arrival distribution, same for both arms. Include recovery, same-gate coincidences and misses. Simulate 20,000 experiments. Address the inactive arm and switching leakage explicitly. All other settings diagnostic. This tests only the restricted communication model.

## Search log

~~~text
locally deterministic single photon multiple paths exclusivity no click hidden variables "three" detector anticorrelation Hardy Kochen Specker triangle
"single photon" "three detectors" "energy conservation" beam splitters local model spacelike nonlocality at detection one photon one count Suarez three paths
"Specker's triangle" classical anticorrelation 2/3 contextuality probability one exactly one three binary observables
odd anti-correlation triangle classical bound Specker graph max cut anticorrelation maximum complete graph n variables binary unbiased quantum contextuality
lower bound classical anticorrelated pair same marginal probability maximal couplings complete graph Bernoulli exclusive events "max-cut" perfect anticorrelation single clicks
"one photon" "one count" three beamsplitter quantum classical anticorrelation delayed inhibition detector threshold local no detection
local wave detection single photon indivisibility argument many paths shared random thresholds three arms Pauli Einstein nonlocality local waves simultaneous detector trigger collapse
"distributed sampling" probability proportional "one winner" independent local weights shared randomness no communication exactly one node election
"shared randomness" "distributed sampling" "exactly one" leader election unbiased labels probabilities local weights randomness no communication
"one-hot" "dependent rounding" shared randomness marginal probabilities joint distributions communication oblivious rounding correlated sampling local marginal sum one categorical
"Specker's Parable" "anticorrelation" 2/3 arxiv Liang Spekkens Wiseman three boxes
"single photon" "nonlocality at detection" Stefanov Guerreiro local anticorrelation spacelike beam splitter experiment heralded single photon arxiv
random schedules inhibition classical detection threshold stochastic competing risk minimum distributions latent times nonidentifiability Tsiatis cause-specific pairwise
ordered marginals maximum minimum spacing simultaneously coupling one-dimensional Strassen stochastic order quantile separation transports W infinity spacing minimal distances antimonotone coupling
"coupling" "separation" prescribed marginals maximum essential infimum distance repulsive multi marginal optimal transport 1D quantile cyclic shift avoidance diagonal
"bottleneck" coupling two different distributions "maximum" minimum distance quantile one dimensional optimal transport separated one-sided probability
nonparametric dependent competing risks Tsiatis identical observables competing latent times nonidentification time interpretation lower bounds
"photon" "inhibition" detection randomness shared classical beam splitter "spacelike" second response times finite time delay probability two clicks detector event veto
maximum probability exactly one out of two given three binary variables correlations Specker triangle inequalities classical 2/3 violation noncontextual hidden dependence communication
Makarov bound difference Y-X probability X<=Y fixed marginals sharp Kolmogorov distance cyclic shift coupling probability order 1971 1982 quantiles arxiv
"optimal transport" "stochastic precedence" maximal probability P(X<=Y) cyclic shift shuffle coupling Makarov Endograph arxiv
"Specker" "Liang" "2/3" anti-correlation site:arxiv.org three boxes perfect correlations inequality
arxiv "Single-photon space-like antibunching" Guerreiro spacelike single photon
Tsiatis competing risks "nonidentifiability" 1975 survival latent times DOI theorem
"joint mixability" maximum anti-concentration repulsion multi marginal optimal transport separated two marginals points minimum distance support overlap arxiv
"competing risks" order statistics latent dependence sharp bounds time to second event unobserved CDF event probabilities unknown cause duration competing random variables
"first two" "order statistics" given mixture marginals largest gap order probability threshold nonparametric estimation constrained optimal transport order statistics general identically distributed
Makarov bounds Kolmogorov differences attainable distribution of sum fixed marginals arxiv 2024 Zhang Richardson theorem
"On distributions" Makarov "endographs" copula rotations probability x less than y Trutschnig arxiv
Specker parable overprotective seer Liang arxiv 1010.1273 correlations probability anticorrelation
"spacelike" "antibunching" Guerreiro critique detector causal local probabilities three detectors photons later work
~~~
