# 83L · Can one dark output certify the entire conjugator or exclude near-certain single photons?

2 January 2027 UTC · [Source dc798bbc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dc798bbc2dc978aa440e37f21c005741aefe5537) · [Plan](../RESEARCH_PLAN.md)

## Claim

Replace the exact levels of [83K](ladderlaw.md) with one pure two-mode squeezed input of finite mean, a trusted reference isolated from a deterministic one-mode channel, a balanced-in-amplitude cancellation adjusted to the input parameter, and an on/off counter. No assumed gain or energy bound on the channel. Test whether exactly zero photons in one recombined mode identifies the entire channel. For nonzero failure seek the largest probability of darkness compatible with a specified probability of exactly one photon when the device receives vacuum. Optimize over arbitrary channels, including rare bright outputs. Aim for a projection or affinity formula, not large moment inversion. Distinguish identifying a map from identifying its physical realization.

## Screen

* **The apparatus already exists in the literature.** [Bai and Chiribella, Appendix D, Eqs. (D-10)–(D-11) and Fig. 6](https://arxiv.org/pdf/1711.10240#page=11), [published](https://doi.org/10.1103/PhysRevLett.120.150502), give a two-mode squeezed input, a splitter and a single on/off measurement for the pure coherent conjugation benchmark. [Namiki, optimal phase conjugator](https://arxiv.org/pdf/1011.2014#page=3), [published](https://doi.org/10.1103/PhysRevA.83.040302), and [mean square deviation inequality (19)](https://arxiv.org/pdf/1502.05031#page=3), [published](https://doi.org/10.1103/PhysRevA.92.032326), address average performance. [Quantum-limited phase conjugation, §V](https://arxiv.org/pdf/1708.04256#page=7), [published](https://doi.org/10.1103/PhysRevA.97.022339), gives the measure-and-prepare description. Do not count the test or the ideal response as original.
* [48S](../OpticalStates/darkmode-proof.md) covers identification under loss, [the inversion screen](../OpticalStates/darkmode-protocol.md) includes population recovery, and [48V's follow-up](../OpticalStates/nocap-proof.md) covers arbitrary accuracy with many settings. Exact loss inversion need not be stable. Use the known marginal of an untouched reference. Compare a support constraint after a splitter with the quantum channel constraint and classical affinity between two coarse count laws. [83I](turnnoise.md) and [83J](secondprobe.md) already distinguish first moments from full statistics.
* Searches on 1–2 January UTC included tests citing the benchmark, phase-conjugate channels, optical loss inversion and population recovery. No claim of priority for the equality case or the calculations. Did not identify an exact bound for a different vacuum test from a finite failure probability in the accessible excerpts. Full citation coverage unavailable.

## Registered checks

Set successive input probabilities in ratio $1/2$. Primary alternative at least .98 probability of one on vacuum. Also test .50, .25 and a low probability. Use the actual two-mode projection in one computation and ray or classical mixture geometry in another. Compare lower and upper certificates separately from numerical optimization stopping criteria. Seek an absolute gap below .001 for the primary comparison without a tail premise. Test reference leakage or dephasing, an empty source and the earlier near-certain device, and check a second ratio. Include a realistic missed-photon model, false signals and a one-sided binomial experiment. No finite dark record proves exact silence.

## Search log

~~~text
"phase conjugation" "two-mode squeezed" channel verification witness mean squared error benchmark coherent state conjugate fidelity Namiki
"phase conjugation" "benchmark" quantum coherent states EPR uncertainty Namiki amplifier mean square deviation ensemble phase conjugate output
site:arxiv.org average fidelity witness phase conjugation coherent state Gaussian optimality single test two mode squeezed state channel benchmarking coherent conjugator
site:arxiv.org optimal quantum phase conjugation "benchmark" coherent states "two-mode" amplifier score heterodyne testing Gaussian average non Gaussian benchmark amplification
site:arxiv.org "one-shot" verification bosonic channel witness continuous variable Gaussian channels efficient verification squeezed state phase conjugation
site:arxiv.org "quantum-limited phase conjugator" amplifier test exact quantum channel added noise equality general arbitrary channel bosonic energy constraints
site:arxiv.org "quantitative" "heterodyne" "self-testing" coherent states quantum phase conjugates measure prepare channel tomography thermal input robust uniqueness amplifier
site:arxiv.org Fisher thermal amplifier EPR steering lower bound error photon number two mode squeezed channel estimation phase conjugation optimal covariance
site:arxiv.org "optimal phase conjugation" "coherent" ensemble channels Gaussian fidelity measurement prepare optimal uniqueness heterodyne quantum
site:arxiv.org "phase-conjugating" amplifier noise limits displacement covariance channel "mean square" benchmark average deviation coherent
"phase conjugation" "two-mode squeezed" "beam splitter" optimal quantum benchmark quantum channel Namiki vacuum entangled input coherent state phase conjugate amplification
site:arxiv.org "phase conjugation" "beam splitter" benchmark entanglement fidelity time reversal Namiki squeezed state amplifier
site:arxiv.org "phase conjugation" "beam splitter" test one test many benchmark conjugate coherent states Chiribella channel verification
"phase conjugator" "quantum benchmark" optimal channel verification two mode entangled coherent measure prepare beam splitter UNIQUENESS
"time reversal" coherent states optimal channel unique benchmark quantum NOT amplifier bosonic transposition optimal cloning mixed states purification Chiribella test squeezed
"phase conjugation" "vacuum" optimal channel "uniqueness" single mode phase conjugating continuous variables time reversal two-mode squeezed test
"benchmark" "minimum" "phase conjugating" amplifier Namiki mean square deviations conjugation bound continuous variables quantum coherent verification
"phase conjugate" channel verification Choi state uniqueness thermal marginal attenuator beam splitter two-mode squeezed states output
"conjugation" continuous variable optical channels "benchmarking" phase-conjugating channel quantum channels Fock benchmark entanglement-based scheme exact fidelity test
"phase conjugation" phase conjugator "heterodyne" optimal channel verification uniqueness coherent states vacuum overlap amplifier time reversal bosonic Cauchy Schwarz
"Test one to test many" "phase conjugation" amplifier benchmark experimental 2025 optical implementation verification Chiribella Liu conjugate coherent state fidelity channel
"photodetector" "phase conjugator" "beam splitter" minimum achievable fidelity optimal conjugation coherent probe channel optimality uniqueness
"phase conjugation" arbitrary channel performance coherent states average fidelity versus output on vacuum single photon benchmark trade-off nonGaussian normalized gaussian distribution
"conjugation" optimal deterministic time reversal quantum channel coherent Gaussian benchmark uniqueness fidelity optimal transposition Chiribella noisy optical thermal coherent
"Test one to test many" quantum benchmark Yang Chiribella robust certification optimal channel uniqueness amplifier quantum optical channels generalized fidelity
Hellinger distance photon number distribution Bernoulli thinning inverse optimal loss vacuum bounds binomial thinning photons "population recovery"
"lossy population recovery" Hellinger optimal analytic continuation functional binomial thinning bounds linear programming LP dual site:arxiv.org
site:arxiv.org binomial thinning Hellinger distance noisy population recovery Polyanskiy functional estimation geometric mixing
"vacuum" "thinning" photon distribution inverse Bernoulli transform optical tomography detection efficiency Paul Kiss Herzog attenuator injectivity
"beam splitter" thermal mixture number statistics photons distribution inversion thermal marginal vacuum projection rotated channel certification trace distance
~~~
