# 44P · An actual classical message for separate qubits

30 December 2026 UTC · [Source 7d806c7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7d806c796863ab28e5466b6ee447753003e0e59b) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and prior work

For independent pure preparations and separate binary projective questions, find the infimum asymptotic expected self-delimiting message length per system with prior shared randomness. Test uniform directions and worst inputs, exact sampling and errors vanishing on average. Check which costs are being ignored. No entangled measurement or postselection.

* [Montina, Eqs. (12)–(13)](https://arxiv.org/pdf/1206.2961#page=4), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.109.110501) already gives the 1.28-bit parallel upper bound. [Montina, Pfaffhauser and Wolf, Theorem 1, Eq. (8)](https://arxiv.org/pdf/1301.4441#page=3), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.111.160502) give the asymptotic channel optimization for games with finite measurements. See their reverse Shannon references and [Montina and Wolf, Fig. 2](https://doi.org/10.1103/PhysRevA.93.042315). Compare [Renner, Tavakoli and Quintino](https://doi.org/10.1103/PhysRevLett.130.120801), [Supplement, Thm. 1](https://arxiv.org/pdf/2207.02244#page=8), on a single qubit and a fixed two-bit budget.
* [Li and El Gamal, Definition 1, Theorem 1, §III, Appendix A](https://arxiv.org/pdf/1701.02827#page=3), IEEE Trans. Inf. Theory 64 (2018), already supply the Poisson method, index bounds and simulation. [Causal rejection sampling, Theorem III.1 and Appendix A](https://arxiv.org/pdf/2401.16579#page=2) addresses runtime under a prescribed proposal scheme. Compare [Greedy Poisson rejection sampling](https://arxiv.org/abs/2305.15313), and later refinements [Theorem 8](https://arxiv.org/pdf/2611.13397#page=7) and [Theorems 1 and 5](https://arxiv.org/abs/2611.20279), manuscripts consulted. We do not seek optimal finite-block overhead.
* See also [the earlier search](bias-protocol.md). No claim of priority. Some searches hit abstracts and preprints only. The remaining task is to connect [44L](bias-proof.md) and [44N](contrastcost-proof.md) directly to this particular operational problem, covering continuum directions, randomized joint processing and vanishing average single-coordinate error. Treat the coding methods and previous upper bounds as established.

## Frozen comparison

* Standard quantum prediction for independent prepared directions and separate analyzers is the product of binary overlap laws. A polarized wave and Bernoulli readout give the same law. A real-valued classical description has no bit cap. Require one prefix-free message before learning the questions. Charge its expected length and report the cost of searching shared proposals separately. No fit, no hidden time channel. Test the full sphere, circle and imperfect visibility.
* Independently implement shared arrival times and spherical labels for small blocks without inserting the target answer. Compare the joint output histogram against the product prediction and compare work to the analytical stopping calculation. Verify decoding and prefix property exhaustively through index 4096. Include a second reference sampler, a deliberately truncated search, a held-out nonparallel two-question block and a three-question block. Check error against six marginal standard errors plus .001 for small cells. The code bounds and limits must be proved separately.
* Use this as a mathematical consistency test. Give a rejection condition for a physical communication emulator claiming these exact costs. No inference about photon storage, gravitational area, or the one-shot optimum.

## Queries

~~~text
1 site:arxiv.org classical simulation asymptotic communication cost Montina Wolf exact qubit channel shared randomness in parallel reverse Shannon theorem single shot
2 site:arxiv.org exact channel simulation variable length expected communication strong functional representation Poisson Li El Gamal index prefix shared randomness Harsha
3 site:arxiv.org arbitrary input qubit 1.28 exact simulation projective classical shared randomness independent qubits Montina 2026 asymptotic bits lower bound Kochen Specker
4 site:arxiv.org Poisson functional representation coding relative entropy exact channel simulation expected computation Gumbel A star Flamich finite run time
5 site:arxiv.org classical simulation quantum measurements classical message shared randomness qubits Renner Tavakoli one shot channel capacity steering lower bounds qubit 1.278
6 Classical asymptotic communication complexity qubit lower bound Montina Wolf exact Shannon information setting classical simulations Poisson representation theorem qubit channel
7 site:arxiv.org improved exact one shot classical channel coding Poisson rank expected bits strong functional representation lemma 2026
8 site:arxiv.org lower bound channel simulation unbounded shared randomness amortized bipartite prepare measure arbitrary distribution expected communication qubit
9 Strong functional representation lemma applications DOI Li 2018 Poisson communication expected length theorem Elias index
10 site:arxiv.org greedy poisson rejection sampling channel simulation computational complexity expected ratio greedy Flamich exact samples search order complexity
11 site:arxiv.org 2026 revised exact communication parallel simulations classical qubit 1.278 minimum lower bound projective qubit simulations asymptotic Montina spherical rearrangement
12 site:arxiv.org exact channel simulation expected proposal count Poisson functional representation bounded likelihood ratio stopping A star coding causal rejection sampling
13 site:arxiv.org 2026 quantum communication prepare measure antipodal qubit projective minimum expected variable length 1.28 lower bound bits information
~~~
