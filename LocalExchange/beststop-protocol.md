# 86L · Which one linear analyzer and stop time give the greatest gap between single and multiple occupations?

2 January 2027 UTC · [Source ceddd50b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ceddd50ba2a62531553addb328b6f1d49faa5365) · [Plan](../RESEARCH_PLAN.md)

## Screen and definition

Under the whole-device cap in [86I](fringecost.md) compare the largest possible normalized mean with **one** incident excitation to the largest with vacuum and multiple occupations only. Allow one readout of mean occupation in any fixed output after a passive linear mixer, calibrated as a fraction of the input mean. Optimize the difference of the two maxima over both the mixer and the stop time. Seek an upper bound valid also for arbitrary linear effects between zero and identity, with any number of modes. No worst-case separation between the two preparations is expected since their possible readings overlap.

* [Gutoski & Watrous, §3](https://arxiv.org/pdf/cs/0412102#page=4), [STACS](https://doi.org/10.1007/978-3-540-31856-9_50), separate convex state sets by a single measurement via trace norms. [Convex approximation of states, §II](https://arxiv.org/pdf/1710.01565#page=1), [PRA](https://doi.org/10.1103/PhysRevA.96.042325), gives the trace approximation framework. Only the variational meaning of trace distance is needed. The preparation sets here intersect. The interest is in the **largest difference in upper limits** for a specific speed-limited moment problem.
* [86K](midfront-protocol.md) covers one-particle measurements and common observations, [86I](fringecost-protocol.md) covers charging and occupation assumptions. Searches extended to minimax discrimination, trace-distance witnesses and marginal state optimization. Partial citation coverage. No priority claim for the support-function method.

## Checks before optimization

Compare against the 86K tangent, a balanced measurement, zero and late times. Aim to bracket the global gap within $10^{-4}$ using a construction and a rigorous upper bound. Distinguish numerical search from the proof and retain failures of simple candidates. Test additional occupied numbers and at least one setting away from the predicted optimum, and reproduce the proposed optimal pair by a fixed matrix rotation. Assess effect magnitude, readout cost and sensitivity to the uncalibrated per-particle bandwidth model.

## Search log

~~~text
site:arxiv.org optimal measurement distinguish N bosonic particles quantum speed limits one particle marginal trace distance bounded fidelity initial state
site:arxiv.org optimal qubit witness trace distance convex set single POVM separating hyperplane best one measurement discriminating states minimax dual
site:arxiv.org "optimal" "measurement" "speed" quantum charging optimal control time one body distinguish bosons collective transfer angular momentum
site:arxiv.org optimal distinguishability between set of quantum states minimax Helstrom operational trace distance convex sets quantum hypothesis
site:arxiv.org optimal witness "linear optical" single photon probability first order coherence measurement tilted beam splitter number statistics fixed mean
site:arxiv.org maximum visibility distinguishability spin coherent amplitude quantum speed limits fidelity single marginal multipartite entanglement generation
site:arxiv.org "optimal" "speed limit" Hamiltonian turn time single excitation qubit linear optical analyzer measurements purity robustness transition probability
site:arxiv.org "trace distance" closest state zero entanglement single qubit reduced density symmetric quantum marginal constraints supporting hyperplane
site:arxiv.org symmetric extension single marginal pair constraint geometric fidelity pure state maximum angle spin coherent approximation two qubits
site:arxiv.org quantum measurement distinguishability speed limit optimal testing time projection on input mode populations transfer single qubit
site:arxiv.org "distinguishing" "convex sets" quantum states trace distance separating measurement Watrous Gutoski theorem
site:arxiv.org "minimum trace distance" convex mixtures witness Helstrom measurement minimax discrimination quantum states operator
site:arxiv.org separating hyperplane closest pure state trace distance resource theory optimal witness quantum states distance convex quantum measurement
site:arxiv.org "quantum" "convex sets" "trace distance" minimax Matthews Wehner measurement distinguishability
site:arxiv.org "trace distance" "witness" duality distance from convex set quantum states resource theoretic distinguishability optimal tests
~~~
