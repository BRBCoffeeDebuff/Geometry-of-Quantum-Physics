# 54S · Can a shortest distance predict the cost of a partly readable mark?

30 December 2026 UTC · [Source 6d74657](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6d7465753d4bdcd4156af0e6c1f2a93a0d68967a) · [Plan](../RESEARCH_PLAN.md)

### Model

Use [54R's calibrated codes](numberprint-proof.md) with two field energies. The only additional degrees of freedom are two normalized pure states of an inaccessible surface, one for each energy. Neither the photon modes nor the energy change. Their inner product has known modulus $c$ and a removable phase. No coherent access to the surface after the interaction. Obtain the maximum unconditional joint target overlap with arbitrary receiver correction of the damaged wave. Compare a fixed inverse, complete dephasing, absent mark and treating the external mark as if its distinction were a classical coin toss. Ask whether optimizing a **distance** to the possible marks gives the actual result.

### Sources

* [Bény and Oreshkov, Theorem 3](https://arxiv.org/pdf/1103.0649#page=6), [published](https://doi.org/10.1103/PhysRevA.84.022333), and [54R](numberprint-protocol.md) cover purification and complementary recovery. [Fidelity Determines the Minimum Error of Quantum Recovery, Eq. (1)](https://arxiv.org/pdf/2611.07344#page=1), preprint, uses a minimization over logical inputs for a channel criterion. Here take one specified global test and a nonuniform reference marginal.
* [Afham, Kueng and Ferrie, §4 and Eq. (60)](https://arxiv.org/pdf/2206.08183#page=16), preprint version, already optimize sums of root fidelities and give the commuting case. [Miszczak et al., Eq. (86) and its discussion](https://arxiv.org/pdf/0805.2037#page=20), QIC 9 (2009), give the spherical embedding. [Chen et al., Eqs. (14)–(16)](https://arxiv.org/pdf/quant-ph/0112169#page=3), [published](https://doi.org/10.1103/PhysRevA.65.024303), give qubit fidelity geometry. Do not claim a new metric or optimizer. Ask which states and weights the actual energy-conserving receiver produces and whether every optimizer is attainable by a physical reader.
* [Wave interference with path markers](https://arxiv.org/pdf/1711.10219#page=4), [published](https://doi.org/10.1103/PhysRevA.98.022130), and [quantum erasure with assistance](https://arxiv.org/pdf/quant-ph/0611111#page=2), [published](https://doi.org/10.1103/PhysRevLett.99.180501), concern neighboring observables or assistance. We keep the surface inaccessible and the whole reserve in the target. Coverage is selective.

### Predeclared checks

Use $c=0,0.25,0.5,0.75,1$ with intermediate values held out. Compare [54Q](tetraflow.md), [54P](levelcycle.md), [54O](thirds.md) and direct transmission. Check the small-disturbance limit at fixed message, convolution with a calibrated timing signal, a wrong sign and an incorrect geometric proxy. Require agreement within $10^{-8}$ between optimization with a supporting upper bound and direct amplitude correction. A screen that gives its phase back to the reader is a different physical preparation. Provide an implementable test of the two reading contexts.

## Queries

~~~text
1 quantum error correction recovery fixed input environment decoupling fidelity geometric barycenter mixed state mean qubit root fidelity Uhlmann exact optimization weak partial measurement
2 site:arxiv.org Uhlmann theorem recovery entanglement fidelity complementary environment fixed purifying input optimal quantum state averaged fidelity pure tripartite decoupling
3 site:arxiv.org qubit Bures hemisphere extended Bloch vector dot product square root fidelity average state estimation mean states
4 site:arxiv.org qubit fixed point algorithm optimal quantum mean states maximize average root fidelity noncommuting weights Afham 2025 2026
5 site:arxiv.org weak which-path marking imperfect distinguishability optimal error correction environment assisted recovery mixed phase tags quantum eraser visibility record overlap decoherence
6 site:arxiv.org correction of partial dephasing weak measurement quantum code fixed input average entanglement fidelity optimal recovery pure conditional interference visibility qubits
7 site:arxiv.org square root fidelity optimal mean state Bures-Wasserstein barycenter density matrices quantum state fixed point arxiv maximizing average root fidelity 2025
8 site:arxiv.org Uhlmann fidelity qubit geometric representation hemisphere S3 Hübner extended Bloch sphere Miszczak sub super fidelity qubit
9 site:arxiv.org Bures angle qubit metrics sphere radius 1/2 hyperhemisphere fidelity equation 3 sphere state geometry
10 site:arxiv.org generalized which way interferometers Englert mixed state duality visibility distinguishability imperfect path marks detector pure-state overlap formula 2024
11 site:arxiv.org dual channel quantum error correction exact optimal entanglement fidelity environment error optimal recovery fixed input Bény Schumacher Barnum Knill 2026
~~~
