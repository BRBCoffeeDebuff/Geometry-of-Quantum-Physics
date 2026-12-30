# 49B · Can a second receiver read the hidden difference?

30 December 2026 UTC · [Source b300bd5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b300bd579066b2948ce792f00aa434e2151e4870) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Use [49A's six phases](sixways.md) as equatorial two-mode qubits. Compare distributing **one** state through a fixed channel, preparing multiple systems from the same phase label, and repeating a hidden response. The outputs are labeled qubits with arbitrary equatorial analyzers. At each receiver the hidden exit sign has the mean given by projecting a unit-bounded planar arrow. Signs are independent given the instructions. Compare the Niu–Griffiths two-output map with the central Dicke isometry for three. Test for a forced arrow distribution, its sensitivity to errors and the effect on equivalent mixtures of a third read. Do not infer identical full quantum states from their equatorial statistics.

## Prior and limit

* [Durt, Fiurášek and Cerf, end of Sec. IV](https://arxiv.org/pdf/quant-ph/0412201#page=5), [published](https://doi.org/10.1103/PhysRevA.72.052322), give the economical symmetric map. [Rezakhani et al., Sec. III B, Eq. 42 and surrounding argument](https://arxiv.org/pdf/quant-ph/0312024#page=5), [published](https://doi.org/10.1016/j.physleta.2004.12.015), examine separability for a cloner with an ancilla. Different dilations need not give the same joint states.
* [D'Ariano and Macchiavello, Eq. 36](https://arxiv.org/pdf/quant-ph/0301175#page=4), [published](https://doi.org/10.1103/PhysRevA.67.042306), and [Chiribella and Yang, Eq. 14](https://arxiv.org/pdf/1306.6427#page=6), [proceedings](https://doi.org/10.4230/LIPIcs.TQC.2013.220), give the odd-output construction. [Sciarrino and De Martini, Fig. 2 and p. 8](https://arxiv.org/pdf/quant-ph/0412041#page=8), [published](https://doi.org/10.1103/PhysRevA.72.062313), report a conditional optical implementation with imperfect fidelity. [Tóth, Theorem 2 Eq. 23](https://arxiv.org/pdf/quant-ph/0511237#page=4), [published](https://doi.org/10.1364/JOSAB.24.000275), already bounds the planar pair score for separable states. Treat these results as prior.
* [De Angelis et al., final page and Fig. 4](https://arxiv.org/pdf/0705.1898#page=4), [published](https://doi.org/10.1103/PhysRevLett.99.193601), test how clone correlations prevent signaling. [D'Ariano et al.](https://doi.org/10.1103/PhysRevA.77.032344) study decorrelation. [Cao et al., Eq. 2.7](https://arxiv.org/pdf/1410.3217#page=5), [published](https://doi.org/10.1088/1367-2630/17/5/053014), illustrate the earlier harmonic selection mechanism in coherent states. Look for implications specific to the two-receiver arrow law and the five mixtures. Indexed search and selected references only, no priority claim.

## Tests

Derive exact moments before numerical work. Compare full joint probabilities from complex state vectors and independently calculated moments at the six angles, with extra phases and analyzer directions. Include the full density matrix, a non-equatorial test, an incorrect independent-copy calculation, and comparison to a source sharing the label rather than a quantum input. Check errors to $10^{-8}$. Bound the effect of imperfect moment estimates analytically if possible. A single experimental proposal will use two planar settings for a random pair of three receivers and a known independent detection efficiency .90. Keep empty events. Allow .005 absolute score bias per prediction, one-sided .01 risk. All other comparisons are mathematical controls.

## Queries

~~~text
1 phase covariant cloning correlations N 1 to 3 clones equatorial qubit entangled optimal cloning Dicke states joint output correlations experimental
2 site:arxiv.org phase covariant cloning 1 to M Dicke states equator optimal qubits Bruß D'Ariano Macchiavello economical Fan
3 site:arxiv.org Niu Griffiths phase covariant cloning joint output correlations clones entanglement measurements two receivers classical counterpart phase estimation
4 site:arxiv.org equatorial qubit two copies three trine antitrine ensembles distinguishability preparation contextuality no cloning multiple copies identical density PBR
5 site:arxiv.org entanglement witness Dicke two body XY X X Y Y correlation separability two spins Toth collective measurements two-qubit reduced state
6 site:arxiv.org Experimental test no signaling theorem clone spin correlations cloning machines D'Ariano polarization output photon correlations
7 site:arxiv.org economic phase covariant cloning optimal 1 to 3 phase covariant cloning unitary equator experiment optical 2026
8 site:arxiv.org entanglement XY XX YY correlation witness planar separable bounds bipartite qubits Toth correlation tensor entanglement Dicke
9 site:arxiv.org is copying quantum states distinguish mixtures faithfulness ensemble moments t-design trine equatorial phase states distinguishable n copies orthogonal
10 site:arxiv.org 2026 phase covariant cloning qubit optical correlated errors N receivers joint correlations Dicke equatorial experimental no signalling photon
11 site:arxiv.org nonclassical sets states generalized contextuality cloning broadcastability no broadcasting preparation mixtures noncontextuality
12 site:arxiv.org indistinguishable trine ensemble antitrine double trine distinguishability equatorial t design three copies state moment tensor amplitude discrimination
13 site:arxiv.org mixed state mixtures different decompositions multi copies no signaling nonlinear operations cloning trine correlated copies source density distinguishability
14 site:arxiv.org entanglement witness phase-covariant cloning clones correlations separable cloning optimal planar equatorial qubits Bužek Cerf Niu Griffiths 2026
15 site:arxiv.org two qubits XY XX YY upper bound one separable entanglement witness correlation tensor separable states Bell Toth Dicke 2 settings
16 site:arxiv.org simultaneous copies incoherent coherent trines phase randomized coherent state three fold discrete randomization n copies phase information
17 site:arxiv.org phase covariant cloning equatorial pair clones hidden angles extremal decomposition orthogonal trine 45 degrees two clone correlations contextuality
18 site:arxiv.org saturation variance XY separable phase covariant clones qubit optimal product ensemble +/- pi/4 two qubits classical context
19 site:arxiv.org Spekkens trine preparation contextuality maximal psi-ontic copying monogamy probability broadcast equatorial quantum phase covariant clones collective local hidden variables
~~~
