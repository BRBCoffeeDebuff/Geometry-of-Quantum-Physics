# 45Q · Can entangled detectors evade the distance test?

30 December 2026 UTC · [Source 4c8b824](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4c8b824c542161550dbcdaff26f71abf61f8bc7c) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior results

[45P](halfway-proof.md) treats local detectors with classical advance instructions. Replace them by arbitrary shared quantum memory. Each party gets a private input state, and acts with one fixed binary quantum measurement on its state and memory. No setting messages, adaptation to the other station or communication. Compare the sum $S$ of two full-power singles to the probability $C$ of both firing at half power, with the same pure-state squared overlap $s$ as in 45P. Other than the memory the two prepared waves are a product. This is a conventional quantum comparator, not a derivation of quantum measurement.

* [Buscemi, PRL, Proposition 1](https://doi.org/10.1103/PhysRevLett.108.200401) gives the general semiquantum game framework. [Branciard et al., PRL](https://doi.org/10.1103/PhysRevLett.110.060405) turn such comparisons into tests using trusted inputs and uncharacterized measurements. The question here fixes two local pure inputs and a particular marginal and coincidence score. [Local simultaneous state discrimination, Theorem 3.1](https://doi.org/10.1103/PhysRevA.109.052217) concerns a different payoff. [Molina and Watrous](https://doi.org/10.1098/rspa.2011.0621) show how correlated tests can change failure probabilities with joint processing. Our receivers stay separate.
* [Heinosaari and Tukiainen, Proposition 4](https://doi.org/10.1007/s11128-015-1025-x) on sharp observables, and [Heinosaari, Miyadera and Tukiainen, §4.1](https://doi.org/10.1007/s11128-017-1541-y) on program fidelity constrain measurements selected by nonorthogonal states. Apply the ordinary [two-input tradeoff](halfway-protocol.md). Search included program-state bounds, nonlocal games, measurements on quantum inputs, hedging and subsequent work. Some sources checked through abstracts or preprint equations only. No priority claim.

## Frozen comparison

1. Check exact zero, then the full 45P curve and the weaker practical line $S-2.4C\le1.4$ at $s=.75$. Seek a proof or a physical small-dimensional counterexample. Check that a counterfactual full/full calculation really follows from locality for product probe states. Test one common readout versus a label that changes it. Distinguish entangled memory from entangled input.
2. Use independent direct matrix calculations and random or variational search with two-state memory first. Include separable memory and $s=0,1$. Check identities to $10^{-8}$ or better. A local optimum is not evidence of a universal bound. Preserve negative controls.
3. Reuse the source, dark flags, bias and unconditional record of [45P](halfway-check.md). If its rejection rule fails, derive a replacement with one-sided risk and miss below .01. If it holds, identify the physical hypothesis removed and any hypothesis newly added.

## Queries

~~~text
1 site:arxiv.org semiquantum games two nonorthogonal input states independent shared entanglement classical random strategies witness binary quantum inputs state discrimination nonlocal games Buscemi
2 site:arxiv.org quantum input Bell games two pure states per party entanglement advantage local binary quantum questions detect entanglement minimal quantum inputs distributed guessing
3 site:arxiv.org entanglement assisted distributed quantum state discrimination two nonorthogonal states binary local measurements guessing both simultaneous error no communication
4 site:arxiv.org quantum hedging probability pass at least one of two measurements product tests no communication nonorthogonal projective input operator games
5 site:arxiv.org programmable measurements nonorthogonal program states sharp qubit binary effect noise unsharp joint measurability programming state overlap no programming theorem
6 site:arxiv.org semiquantum guessing games payout binary nonorthogonal optical coherent quantum input state exclusion two detector coincidence entangled ancillas no communication 2026
7 site:arxiv.org measurement device independent entanglement witness minimum input quantum states binary two inputs real qubit entangled memories overlap pure state preparation advantage
8 site:arxiv.org incompatible measurements quantum programming states approximate overlap effects fidelity local questions two nonorthogonal single quantum input POVM
9 site:arxiv.org detector programming quantum observables program fidelity bound programming channels Heinosaari Tukiainen programming sharp observables overlap equation
10 site:arxiv.org local simultaneous state discrimination nonorthogonal states quantum win product two quantum states noncommuting strategy known examples 2025 2026
11 site:arxiv.org nonlocal quantum state discrimination games semiquantum with binary pure inputs product states two quantum questions nonlocal entanglement advantage
12 site:arxiv.org optimal entanglement assisted strategies quantum state discrimination qubit quantum inputs nonorthogonal detector uncertainty binary measurement operator noncommutative fidelity tradeoff
~~~
