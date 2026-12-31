# 56H · Can the same two counters certify transfer at any efficiency?

31 December 2026 UTC · [Source dccca0d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dccca0d55295c8a593a007c18bd2ca94a89b7fc4) · [Plan](../RESEARCH_PLAN.md)

## Question

Use the [56G](splitbit.md) balanced Mach–Zehnder experiment with a known single photon, isolated reference arm and arbitrary deterministic trace-preserving map on the signal. Can a linear score on **unconditional** click rates certify Bell fidelity to the ideal transfer at every positive equal efficiency, including the cases where the unweighted difference fails? Require the score to be one for perfect transmission and nonpositive for every zero-fidelity channel. Optimize the dark-click penalty in the two-marginal class, and separately check whether retaining all four frequencies helps. No claims of general optimality outside stated classes.

## Closest earlier calculations

* [Ralph, Eqs. (5–6)](https://arxiv.org/pdf/quant-ph/9906072#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.61.044301)) tests a specified teleporter in one arm of a Mach–Zehnder by mean number visibility. Give credit for that interferometric comparison. This problem has threshold meters with arbitrary contamination on the signal and aims at a fidelity bound without the teleporter model.
* [Sekatski et al., Eq. (15) and p. 5](https://arxiv.org/pdf/2112.11370#page=5) ([Quantum](https://doi.org/10.22331/q-2022-12-13-875)) use statistics of a split optical signal from an unknown source to bound single-photon probability. [Detection mismatch study, p. 6](https://arxiv.org/pdf/1609.03911#page=6) ([PRA](https://doi.org/10.1103/PhysRevA.95.042319)) bounds high photon sectors using double clicks. [Photonic preparation witness, Theorem 1](https://arxiv.org/pdf/2602.12269#page=7) uses photon reversibility and additional observables. Here both arms enter the **final** mixer and may be entangled. One arm is known to have occupation at most one.
* [Previous detector and memory screen](splitbit-protocol.md) applies. Count beam splitting, threshold response, number sector analysis and Choi probes as prior. Search limited to reachable indexes and full texts. No claim of priority.

## Checks before proving

Test if any threshold is fundamental to the two-port apparatus. Under conventional optics the perfect device gives bright fraction $\eta$, no dark event and silence $1-\eta$. A coherent state with the same mean gives bright fraction $1-e^{-\eta}$. Analyze low efficiency, exact unity, the false channel at half efficiency and unobserved higher levels. Verify using independent number-basis propagation, a distinct matrix calculation and a deliberately weakened assumption such as bypass access. Include a simultaneous precision calculation and a fixed rejection rule. Keep detector efficiency and accidental events distinct. Use $10^{-8}$ deterministic numerical tolerance and report loss of statistical power as $\eta$ falls.

## Queries

~~~text
1 split photon interference Mach Zehnder bright port dark port threshold detector ratio single rail channel fidelity bound verification Choi qubit transfer multiphoton higher sectors arbitrary loss
2 site:arxiv.org optical qubit memory verification Choi witness threshold detection no photon cutoff multiphoton channel fidelity Bell vacuum one photon threshold detectors dark port beam splitter conditional
3 site:arxiv.org bipartite entanglement witness single photon mode qubit coherence beamsplitter threshold detection dark port fidelity witness no photon number cut off large loss single rail Bell projection
4 site:arxiv.org quantum bit single-photon path entanglement fidelity lower bounds threshold detectors no number resolution single photon entanglement visibility photon number total quantum memories
5 site:arxiv.org Mach-Zehnder distinguishing single photon entanglement untrusted channel visibility dark port false photons interference click rates one good arm linear inequalities higher photon number threshold detection
6 site:arxiv.org threshold detector POVM beamsplitter Fock space product one qubit space entanglement witness single photon full space no squashing contrast optimal measurement
7 site:arxiv.org quantum optical channel fidelity verification one photon threshold detectors linear optical device testing loss detection efficiency split qubit witness 2026
8 site:arxiv.org entanglement witnesses threshold detector use of double clicks squashing model bipartite state no photon-number resolution strong optical signals Fock space detector inefficiency
9 "The Mach-Zehnder and the teleporter" single photon teleportation efficiency gain dark port quantum channel interference later benchmark
10 single rail qubit fidelity single-photon interferometer quantum teleportation optical qubit Mach-Zehnder interference dark ports higher photon components one photon beam splitter reference channel non-Gaussian
11 site:arxiv.org interference visibility quantum teleporter quantum channels environment vacuum reference path photon interference channel distinguishability visibility channel fidelity interference single photon wave-particle duality
12 site:arxiv.org threshold detector squashing problem single photons double clicks optical qubit threshold detectors quantitative entanglement verification effective witnesses operator inequality finite efficiency
13 site:arxiv.org single photon purity verification threshold click dark port beam splitter all multiphoton contaminations exact lower bound fidelity 2026 characterizing single-photon sources dark events
~~~
