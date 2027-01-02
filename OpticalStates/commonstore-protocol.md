# 54L · What does a shared clock cost in emitted light?

30 December 2026 UTC · [Source 905eb91](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/905eb91ad550bd9b43b2405ff542366c635879e6) · [Plan](../RESEARCH_PLAN.md)

## Comparison

Allow one *pure entangled* preparation of the source store $A$ and the receiver's share $B$ with sharp total $L$ in common steps. Both spectra run from zero to $L$, with arbitrary finite degeneracies. The message is a degenerate $d$-dimensional unknown state, independent of the preparation. The source acts once on message, store and empty field, leaves a common blank, conserves energy, and sends only the field. The receiver conserves energy and may consume $B$. Require exact unconditional recovery of quantum entanglement. No further communication. Compare the fully independent result [54K](clockreader.md) with a shared state of the same width, using mean photon number, vacuum probability for a maximally mixed input, and residual energy distributions. Can it beat one photon? Is there a positive limit even for arbitrarily wide references? Test the qubit first. Keep the cost of establishing the correlation explicit and separate.

## Prior overlap

* [Schuch, Verstraete and Cirac, introduction and discussion of reference frames](https://arxiv.org/pdf/quant-ph/0404079#page=1), [published](https://doi.org/10.1103/PhysRevA.70.042310), already distinguish shared reference resources and entanglement under a number rule. [Bartlett et al., §IV](https://arxiv.org/pdf/0812.5040#page=11), [published](https://doi.org/10.1088/1367-2630/11/6/063013), bound an independent reference, a different preparation.
* Compare the information constraints for pure state sharing in [Cleve, Gottesman and Lo, Theorems 1–2](https://arxiv.org/pdf/quant-ph/9901025#page=2), [published](https://doi.org/10.1103/PhysRevLett.83.648), and the spectral threshold in [Phys. Rev. A 103, 042421, Theorem 2](https://arxiv.org/pdf/2010.14796#page=3), [published](https://doi.org/10.1103/PhysRevA.103.042421). The latter bounds the largest weight of a prior entangled resource in a different transfer task. Here the travelling field itself need not be independent of the message. We seek an energy-resolved bound on its vacuum weight given two other systems with fixed marginals. No security claim.
* [Classical capacities under physical constraints, Theorem 1](https://arxiv.org/pdf/2504.21748#page=2), manuscript, concerns asymptotic classical capacity. [Recent charge budget, Theorem 1](https://arxiv.org/pdf/2612.39675#page=3), preprint, concerns an input-dependent conserved charge. Here the logical energy is constant and both ends must implement the transfer with specified initial resources. Searches span related terminology and selected earlier and later papers. They cannot establish priority.

## Checks fixed in advance

Derive bounds directly from the state including the input reference and exact energy blocks. Seek explicit physical encoders and invariant inverses at $L=1,2,3,8$, holding out $5,13,32$. Check number and full reference marginals, dephase the shared resource, and compare the same number law with and without correlations. Target tolerances $10^{-9}$ on ideal constructions and $10^{-8}$ for independent inequalities or relaxations. Distinguish a finite-size bound from an asymptotically sharp one. Report a possible test, including the reference preparation, uncounted supplies and all missed events.

## Queries

~~~text
1 minimum photon cost shared entanglement reversible transmission exact one shot quantum communication probability vacuum bounded energy secret sharing photon number
2 site:arxiv.org quantum secret sharing imperfect share dimension entropy min entropy largest eigenvalue shares perfect quantum state threshold two of three secret spectra
3 site:arxiv.org quantum secret sharing quantum min entropy share masking min entropy no hiding universal maskers largest eigenvalue randomness cost
4 site:arxiv.org exact quantum masking arbitrary quantum state minimum safe state min entropy quantum information recoverability 2025
5 site:arxiv.org energy conserving quantum masking conserved charge secret sharing transversal continuous symmetries shared reference frames covariant information
6 site:arxiv.org entanglement assisted perfect quantum transmission energy constraint average energy one shot communication shared reference clocks vacuum photon cost
7 site:arxiv.org quantum secret sharing min-entropy share quantum catalysis dimension communication exact erasure correction code volume communication cost largest Schmidt coefficient entropy assisted communication protocols
8 site:arxiv.org photon cost shared entanglement quantum information physical costs information exact quantum communication energy constrained vacuum correlations send qubit without phase reference superselection resource charge
9 site:arxiv.org energy constrained communication vacuum probability entanglement assisted dense coding zero error protocols optical one shot bounded energy assistance 2025
10 site:arxiv.org energy preserving information qubit transmission shared entanglement single photon zero particle energy time translation distributed state transfer shared clock reference frames variance superselection
11 site:arxiv.org quantum communication minimum energy interstellar photon single-shot EPR pairs transmitting qubits energy efficiency entanglement assisted quantum channels
12 site:arxiv.org important share min entropy Bell reference bound min entropy quantum channel largest eigenvalue imperfect quantum error correction communication cost shares quantum min entropy private state transfer necessary theories
13 site:arxiv.org min entropy important share bound quantum secret sharing dimension Renyi largest eigenvalue min entropy information Rényi 2024 maximal entanglement Li
14 site:arxiv.org entanglement assisted quantum communication with energy constraint one shot energy compressed vacuum dimension noiseless optical Hilbert space zero error average energy lower bound
15 site:arxiv.org charge superselection constraints sharing reference frames quantum communication assigned particle number shared bounded variance threshold qubit resource theory particle conservation
~~~
