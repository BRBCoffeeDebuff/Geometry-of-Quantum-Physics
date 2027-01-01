# 74Y · Can a fixed local reader learn about an earlier switch if each turn has a fresh phase?

1 January 2027 UTC · [Source 823db90b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/823db90be86d62bb1b13d8dc69def7686b64a7d7) · [Plan](../RESEARCH_PLAN.md)

## Small claim and screen

Keep the measured single-time Bell law of [74W](hiddenorbit.md). Drop the repeated phase in [74X](quietphase.md) while keeping exactly one flip between successive extrema of the remote-conditioned correlation. Ask whether a local report whose unconditional distribution is exactly independent of the remote setting can guess the occurrence of a switch in the first quarter turn. Distinguish a guess about unobserved motion from a physical test. Compare the entire report together with a delayed local reading and remote outcome.

* [Banik et al., Eqs. (15)–(17)](https://arxiv.org/pdf/1204.3835#page=6) precede the angular construction. [Montina, Eqs. (2)–(5)](https://arxiv.org/pdf/1108.5138#page=2), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.108.160501), models a qubit using a classical bit and temporally correlated noise, distinguishes noninvasive and disturbed dynamics. [Gisin, Eq. (10) and Fig. 4](https://doi.org/10.3390/e20020105) cautions against treating two hidden positions as measured. [Exact no signaling in time, Thm. 1](https://arxiv.org/pdf/2607.14583#page=2), preprint, concerns temporal marginals of measurements. Here the question concerns a fixed report about hidden events and a remote choice.
* [Rassouli & Gündüz, Prop. 1](https://arxiv.org/pdf/1712.08500#page=5), [IEEE JSAIT](https://doi.org/10.1109/JSAIT.2021.3053432), already explain how additional observations can permit useful disclosure via a null space. [Asoodeh et al., §II.B](https://arxiv.org/pdf/1707.02409#page=6), [IEEE Trans. Inf. Theory](https://doi.org/10.1109/TIT.2018.2865558), distinguish independence from criteria based only on guessing probability. [Lehmann, Testing Statistical Hypotheses, §4.3](https://gwern.net/doc/statistics/decision/1986-lehmann-testingstatisticalhypotheses.pdf#page=161) and [completeness of the binomial, p. 2](https://engineering.purdue.edu/ChanGroup/ECE645Notes/Lecture017.pdf#page=2) cover the standard conditional test principle. [Xian, Yin & Zhao, Thm. A.3](https://proceedings.mlr.press/v202/xian23b/xian23b.pdf#page=13), ICML 2023, treat optimal classification with equal rates in the noiseless case. Credit the statistical principles to prior work. The question is whether the requisite inputs can actually be obtained from a minimum-motion history, without access to the remote axis.
* Searches cover later work on readout, privacy, renewal, rank statistics and conditional tests. Selected public texts and indexes. The lack of an exact match establishes no priority.

## Conditions fixed before the runs

1. At angle $t$ use $O(t)=Z\cos t+X\sin t$ and remote $O(b)$ on the maximally entangled pair of [74W](hiddenorbit.md). Retain its fair marginals and $\cos(t-b)$ correlation for every single local time. Use no local access to $b$ or the remote sign in generating a report from the local history. Target any switch in $[0,\pi/2)$, exactly the old early flag when phases repeat. Count two as yes and none as no. Compare matched later windows at multiples of $2\pi$, including repeats, independent phases and correlated phases. Score for uniform $b$ in $[0,\pi)$. Require the **binary output distribution** to be identical at every $b$, then investigate what happens if the device also exposes a tie flag, an auxiliary sample, a time stamp or a later local arm. Include a perpendicular choice. Seek the optimum for readers limited to the sampled timing bits.
2. Verify with explicit event times from independent draws, a separate population calculation, integrated probabilities and finite optimization. Check probability errors to .007 at 120,000 or more histories per setting, mesh refinement separately. Include two, four and at least eight windows, held-out angles .217 and 2.33 and seed 74025. Compare actual sequential observations and a fixed quantum device emitting an independent coin before any final arm measurement.
3. Only prospective test is in a **programmable emulator** where a separate audit register can check the target. Compare accuracy of a two-window reader against the periodic prediction of .5 with 2,048 independent launches at freshly randomized remote angles, .005 mean bias and one-sided .001 Hoeffding error. Simulate 20,000 experiments. No scoring with the target in an ordinary optical experiment unless independently justified. Audit all unconditional local reports including timing, missed trials and changes with settings.

## Search log

~~~text
perfect privacy restricted Markov disclosure multiple correlated observations same nuisance parameter exchangeable binary sample difference randomized comparison output useful data
distribution free statistics estimating first of two exchangeable observations randomized ranks order statistic tie ancillary statistic Bercu concomitant prediction
optimal private guessing data release perfect privacy conditional inference Bernoulli binomial samples uniformly guess first coordinate ancillary statistics exchangeability
optimal prediction of first Bernoulli from permutation ancillary statistic independent of probability exact similarity hypothesis tests nuisance parameter UMPU complete sufficient binomial
perfect privacy guessing probability one sensitive attribute full data output perturbation minimal leakage observation binary Rassouli 2026
probability integral transform conditional exchangeability estimator individual mark rank exact ties randomized rank uniform predictive information
hidden variable multiple independent renewals jumps conditional population probabilities quantum steering Bell trajectories no signalling trajectory timing repeated crossings
Bell Bohm process jump one dimensional two level transitions independent phase reset time qubit minimal rates trajectory Markov point process
qubit hidden sign trajectory jump rates cosine interleaving poles Markov random interval remote spin steering non signalling
quantum trajectory measurement no signaling remote hidden variables temporal statistics controlled disturbance pilot wave readout positions Gisin two time continuation
renewal processes phase shifted random lattice jittered periodic point process one iid uniform point per period displacement count correlation two phase flippings
time randomized renewal displacement thresholds hidden jump probability timing Bell's jump model two-state Hamiltonian transitions qubit dynamics deterministic alternating sign
no signaling accessible parts hidden trajectory information ontological model qubit measurement independence common output conditional marginals no signaling 2026
site:arxiv.org "perfect privacy" information utility binary guessing multiple samples ancillary sufficient statistic selection privacy tradeoff
"Kochen-Specker" model qubit hidden variables "trajectories" Markov process random jump with nonnegative probability Bell cosine uniform direction
site:arxiv.org rank binary randomized ties ranks exchangeable conformal theorem uniform sorted iid examples
site:arxiv.org exact similar tests conditionally similar bounded complete Lehmann Scheffe nuisance Theorem conditional size
site:arxiv.org information theoretic privacy "guessing" "perfect privacy" probability correct guessing MAP binary optimal release finite alphabets
site:arxiv.org independent auxiliary samples perfect privacy conditional uniform ranks ancillary binary Bernoulli data guessing estimate
site:arxiv.org qubit bell jump trajectories jump rate dynamics piecewise two level system Bell existence minimal transition probabilities pilot wave cosine hidden model
site:arxiv.org no signaling repeated records non invasive detector quantum signals "Leggett" temporal hidden variable two times memory 2026
site:arxiv.org "optimal transport" "fairness" Wasserstein group median classification binary demographic parity accuracy
"binary classification" "statistical parity" error lower bound weighted median protected groups prevalence absolute difference equal rates optimal
"perfect privacy" joint conditional independent data multi sample demographic parity generating function Bernoulli mixture 2026
"completeness" "binomial" example polynomial sufficient statistic Lehmann proof statistics lecture notes boundedly complete site:edu
site:edu completeness binomial family p open interval polynomial sufficient statistic Bernoulli conditioning similar tests
"similar" "Neyman structure" boundedly complete similar tests Lehmann Scheffe theorem pdf
fairness binary classification "Wasserstein barycenter" optimal transport NeurIPS Xian Zhao theorem explicit optimal classification error with parity
~~~
