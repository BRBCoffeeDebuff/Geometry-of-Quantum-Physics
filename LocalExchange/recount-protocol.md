# 81V · Can a passive splitter identify its action step from the two readouts?

1 January 2027 UTC · [Source 2bd09de7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2bd09de79a743c57a674ca85e40f37d41507765b) · [Plan](../RESEARCH_PLAN.md)

## Decision before derivation

[81T](smallstore.md) uses an angular optimum with cost product $CD=\mu^2$. Compare the **same** passive fixed-number beam and a fixed but arbitrary positive measurement, with a swept splitting fraction and controlled relative phase. Grant the ordinary quantum model to test the proposed implication in a particularly well specified setting. Require perfect dark ports, a constant reported sum and the calibrated mean. Does passivity of the optics supply the two upper bounds at the optical scale? If the optimum holds with a different inferred step, classify all possibilities for the recorded pair. Separately address true energy payments and numerical reports. Distinguish an unknown private phase, measurements on a known meridian and full phase scans. No derivation of the assumed photon number is intended.

## Closest prior results

* [Nair, Eqs. 9–12](https://arxiv.org/pdf/1804.02211#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.121.230801), gives binomial loss and angle Fisher information $4n$ for number input. [The best Fisher is upstream, abstract](https://arxiv.org/pdf/1404.3225), [PRA](https://doi.org/10.1103/PhysRevA.90.014101), applies classical data processing to metrology. [Intrinsic noise, Eqs. 4–5](https://arxiv.org/pdf/1312.4393#page=6), [RMP](https://doi.org/10.1103/RevModPhys.86.1261), is the first-moment lower bound on measured variance. [81O](pursemeter.md) gives its one-copy endpoint case.
* [Latorre et al., Eqs. 4–5](https://arxiv.org/pdf/cond-mat/0409611#page=2), [PRA](https://doi.org/10.1103/PhysRevA.71.064101), gives hypergeometric weights when a symmetric spin state is partitioned. The equivalent Bernstein polynomial degree elevation and drawing a random subset without replacement are standard. [Amiet and Weigert, p. 1](https://arxiv.org/pdf/quant-ph/9906099), [J. Opt. B](https://doi.org/10.1088/1464-4266/2/2/309), establishes informational completeness of suitable spin-coherent projectors. [Recursive detector tomography, abstract](https://arxiv.org/abs/1207.3501), [NJP](https://doi.org/10.1088/1367-2630/14/11/115005), separates diagonal and coherent information.
* [44E, equality condition](../OpticalStates/divider-proof.md) fixes a binomial output law for the given fixed sum. Here compare its inferred count with the independent optical count, including when the apparatus keeps phase information. Indexed and accessible literature including subsequent applications only. No priority claim for the composition of these methods.

## Checks

Main case $n=5$, apparent count $m=2$, balanced input. Hold out $n=1,2,3,7,9$, other counts, .3 and .91, finite phase scans. Independently reconstruct the detector kernel from splitter input probabilities, compare a direct unitary splitter with finite differences and explicit sampling of subsets. Tolerance $10^{-8}$ for identities and .006 for large simulated frequencies. Include a controller mixing counts, a phase-sensitive change invisible on a meridian and a count exceeding the input. Fixed seed 81022. One .01 two-sided held-out comparison. Record raw energy checks separately.

## Search log

~~~text
site:arxiv.org binomial thinning hypergeometric Markov kernel mapping Binomial n p to Binomial m p Blackwell statistical experiment garbling unique
site:arxiv.org binomial experiments comparison sufficient statistic subsampling n Bernoulli trials randomization hypergeometric Bernstein degree elevation statistics
site:arxiv.org spin coherent states symmetric n qubits reduced density matrix Dicke states hypergeometric probabilities partial trace formula n k
site:arxiv.org symmetric subspace coherent states POVM spin tomography classical postprocessing detector readout photon binomial hypergeometric sampling without replacement
site:arxiv.org optical splitter Fock state photon number resolving quantum Fisher information photon counting detector response postprocessing noisy generalized meter loss
site:arxiv.org quantum Fisher information projective coherent probes passive loss attenuation phase variance estimators unbiased optimal photon number loss sensing Nair
site:arxiv.org quantum Fisher information classical data processing equality postprocessing sufficient statistic measurement noise Fisher upper bound 2025 2026
site:arxiv.org passive linear optics on Fock states calibration unknown measurement optical detector tomography mean count photon number calibration phase randomized diagonal detector
site:arxiv.org quantization statistics spin-coherent symbols sharp measurements all coherent projectors expected variance intrinsic noise POVM Kadison phase reference
site:arxiv.org n qubits cloning faithful partial measurements tomography coherent states resolution amount variance meter finite energy reservoir independence reference
"binomial" "hypergeometric" "degree elevation" Bernstein polynomial identity probability sample without replacement
"Markov kernel" "binomial" "hypergeometric" number of trials subsampling distribution Bernoulli Bernstein polynomials unbiased detector efficiency
site:arxiv.org "Dicke" "hypergeometric" Schmidt decomposition states n k particles bipartition
site:arxiv.org spin coherent state projectors operator tomography "Amiet"  "Weigert" discrete Q-symbol operators reconstruction
site:arxiv.org "quantum detector tomography" POVM phase insensitive photon-number diagonal coherent measurement Lundeen Eq
site:arxiv.org measurement Fisher information data processing losses score conditional variance missing information identity statistic
site:arxiv.org "loss sensing" Fisher information noisy PNRD number resolving detection Fock states unknown phase 2026
site:arxiv.org quantum metrology level under detection noise effective measurement collective spin coherent estimating unknown angle Fisher information error 2026
site:arxiv.org "Dicke" "hypergeometric" photon loss quantum sampling 2025 2026
site:arxiv.org projective measurement accuracy "coherent states" measurement calibration angular momentum variance optimal spin detector intrinsic noise
~~~
