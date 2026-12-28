# 29V · Does writing a label cost extra?

28 December 2026 UTC · [Source df32e3d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/df32e3d5942c78c339beb37f460ac632050ade53) · [29U cost convention](speed-proof.md)

## Claim to test

Prescribe either a single cyclic channel or its entire curve from launch. Minimize integrated joint half spectral width subject to a correct-report target, an allowed probability of wrong reports and a fixed projective pointer on separate storage. That pointer is initially certainly blank. A single read at a prespecified stop is allowed. Measure joint pointer and Fourier counts on a uniform wave and the confusion matrix on named arrivals. Can a useful label exist at the least cost of the wave alone?

## Closest work

* [Uzdin and Gat, PRA 2013](https://doi.org/10.1103/PhysRevA.88.052327), [Eqs. (8)–(10)](https://arxiv.org/abs/1309.2620), obtain a least norm action for embedding a given lossy transformation. [Fung and Chau, PRA 2014](https://doi.org/10.1103/PhysRevA.89.052306), [Theorem 1, Eq. (15), and Theorems 2–4](https://arxiv.org/abs/1402.5025), treat POVM costs with choices of outcome labels and unitary completions. [Minimal normal measurement models, Theorem 1](https://arxiv.org/abs/1509.08886) concerns dilation dimension. A fixed initially blank subspace and prescribed returned channel at intervening times restrict the implementation here.
* [Nakahira, Usuda and Kato, PRA 2012](https://doi.org/10.1103/PhysRevA.86.032316) already solve discrimination of geometrically uniform pure states with fixed inconclusive rate, by filtering and minimum error discrimination. Abstract inspected, full theorem numbering unavailable. See also [Herzog, PRA 2012](https://doi.org/10.1103/PhysRevA.86.032314), [Jiménez et al., PRA 2011, Eq. (10)](https://arxiv.org/abs/1112.5322) for the dimension divided by alphabet size confidence bound, and [Melo et al., PR Research 2023](https://doi.org/10.1103/PhysRevResearch.5.043149) for a qubit experiment. [Melo et al., NJP](https://doi.org/10.1088/1367-2630/aeac7b), [Eqs. (20)–(21)](https://arxiv.org/abs/2601.13083), use separation and a subsequent measurement for multipath information. Treat optimal filtering absent an action budget as prior work.
* [Budiyono and Deffner, §III](https://arxiv.org/abs/2604.23160) establish speed constraints for changing measurement probabilities. [Huang et al., 2026 preprint, Theorem 1](https://arxiv.org/abs/2609.31221) separate bounded feedback requirements under channel-equivalent monitoring for ensemble preparation. [29T §1](when-proof.md) gives the error-free readout ceiling, [29U §2](speed-proof.md) the unread trajectory cost. The decomposition of probability amplitudes by conditioning and the calculus of lengths on surfaces of revolution are familiar tools.

Screened these problems, their precursors and related later work, including quantum speed limits, Fisher geometry, discrimination under error allowances, isometries and constrained lengths. Some sources available only by index, abstract or manuscript. The remaining comparison is the simultaneous price of a fixed readable report and a prescribed channel trajectory. No priority assertion.

## Decisions before solving and computing

* Use the uniform prior, a fixed clock, no fitted parameters and stop S = 4 for 2, 3, 4 and 8 arrival times, holding back 5 and 12. Also try S = 1 and 12. The ideal exponential target allows the integrable initial singularity. The classical coherent wave and joint quantum amplitude calculation predict the same returned intensities. A classical random phase account can leave the pointer blank. Neither the unread channel nor a terminal read assumes a persistent event.
* Compare a terminal optimization to a prescribed path. Include zero cost increment, exact labels at the [29T](when.md) ceiling, the cost of always reporting, and an incorrect label without extra cost. Try a terminal readout in a rotated basis which ignores the blank constraint. Try a second interrogation of the same pointer. A sharp bound needs an explicit unitary implementation. Check the resulting Gram matrix, success, errors and normalization within $10^{-9}$. Test unequal mode weights and a nonoptimal split.
* Compare continuous lengths against a separate direct minimization of discretized lengths on nested meshes at n = 2, 4 and held-out 5. Require agreement within $10^{-4}$ radians on the finest grid and retain failures. Compare noisy optimum to unrestricted small positive matrix optimizations with no assumed symmetry at n = 2, 3, 4 and held-out 5, tolerance $10^{-5}$. Distinguish the optional solver from the base replay.
* One prospective test at four slots and S = 4. On every launch of a uniform wave log a report coincident with return to the bright mode. Null action budget is the least unread path length plus .01 radians, against exact reports on 60% of trials. Use total probability bias .002 each way. Allow the conservative length inequality from the measured joint event. Design one exact binomial upper-tail rejection with size 1%, power at least 95%. No multiplicity correction needed for one designated comparison. Log all misses. No significance tests on simulation grids.

## Search ledger

~~~text
m5008  minimum interaction time cost quantum unambiguous discrimination positive operator valued measures initial blank ancilla Fung Chau norm time energy cost Uzdin
m5009  coupling cost unambiguous state discrimination Hamiltonian action time energy unitary embedding ancilla flag inconclusive outcome Uzdin Gat
m5010  time energy cost of quantum measurement von Neumann fixed pointer Kraus operators dilation channel with output register quantum instrument speed limit
m5011  measurement time cost writing record Hamiltonian bound pointer initial blank orthogonal ancilla quantum measurement speed limit estimate probability record dimension
m5012  quantum speed limit quantum instrument measurement interaction cost speed limit unambiguous discrimination Hamiltonian dilation time trajectories Fisher geometry
m5013  quantum information disturbance tradeoff path distinguishability unambiguous interferometer sequential which way measurement interaction energy speed limit coherent erasure pointer
m5014  minimal rotation time achieving measurement success blank flag unambiguous state discrimination task channels maximum fidelity Fung Chau 2025 2026
m5015  Uzdin norm action unambiguous discrimination unitary embedding cost singular values flag output power coherent filtering
m5016  quantum speed limit measurement duration error bound unambiguous pointer probability postselection Hamiltonian Lidar Gisin 2026
m5017  Kraus operators measurement fixed ancilla blank initial final time energy costs instruments Fung Chau papers extension instrument norm action trajectory fixed outcomes
m5018  optimal unambiguous discrimination time dependent path coherence conditional phase randomization instrument energy cost geometry Fisher evolving blank memory tradeoff
m5019  measurement cost quantum speed limit finite time orthogonal pointer states quantum channels Stinespring angle discrimination interferometer path information 2026
m5020  minimum error discrimination fixed inconclusive rate symmetric states geometric uniform pure states water filling optimal formula Fourier coefficients error margin 2025
m5021  geometrically uniform pure states fixed rate of inconclusive results discrimination FRIO symmetric N states filtering maximum confidence Jimenez pure covariant state discrimination sequential coherently
m5022  multi path interference coherence path discrimination inconclusive error symmetric optimum filter Fourier Gram complementarity error probability
m5023  unambiguous discrimination interpolation tradeoff Fisher time energy success label wrong cost abelian covariant measurement blank pointer norm Hamiltonian minimum disturbance apparatus 2026
m5024  Hamiltonian cost isometric implementation Gram matrix group covariant POVM energy fixed input Fourier basis uniform group state filtering error margin 2026
m5025  symmetric states unambiguous discrimination with errors equiprobable exact solution fixed inconclusive Herzog Nakahira maximum confidence discrimination geometrically uniform state arxiv 2026
m5026  discrimination covariant states minimum error trade-off inconclusive cost restricted readout group representation water-filling geometrically uniform phase states path knowledge
m5027  measurement efficiency classical records cost repeated measurement information geometric quantum speed limit disturbance measurement time PAC quantum Zeno projective measurement pointer orthogonality
m5028  "Discrimination between geometrically uniform quantum states with inconclusive results" Nakahira solution conditions pure states formula Fourier fixed failure optimal arxiv
m5029  "fixed rates of inconclusive outcomes" symmetric qudit state discrimination water filling FRIO Jimenez Neves analytical solution arxiv state separation 2026
m5030  "2601.13083" multipath interferometer FRIO measure minimum error filtering quantum erasure symmetric states prior filtering label blank
m5031  Uzdin Gat time energy tradeoff measurement costs quantum measurement fixed interaction follow up optimal Kraus dilations energy 2026 measurement time bound Hamiltonian norm apparatus controlled
m5032  Nakahira Usuda fixed inconclusive optimal geometrically uniform pure states water-filling theorem inconclusive measurement closed form maximum confidence 2012
m5033  measurement time energy tradeoffs blank pointer minimum action extend Fung Chau fixed labels fixed output channel probability inconclusive quantum measurement Hamiltonian projective 2025
m5034  minimal unitary dilations given channel path geometric costs prescribed final POVM angle ancillary outcome Hamiltonian Stinespring lifts Fisher Rao constrained terminal split atom geodesic
m5035  information geometry Fisher metric conditional probability decomposition square roots warped product geodesics prescribed marginal curve fiber endpoint geodesic action spherical Hellinger Rao
m5036  optimal unitary dilation fixed reduced dynamics trajectory prescribed environment measurement terminal angular cost variational norm speed geodesic surface of revolution quantum channels
m5037  quantum speed limits prescribed quantum trajectory rotating outcome subspaces measurement instrument Fisher information minimum integrated generator cost environment information
m5038  constrained shortest curve fiber bundle Fisher Rao metric fixed marginal prescribed observed distribution quantum speed limit horizontal lifts fixed endpoints geometric phase isoholonomic
m5039  minimum rotation cost prescribed path of projections parallel transport ancilla outcome unread quantum instruments Stinespring path length angular velocity terminal Kraus family
m5040  quantum measurement tradeoffs fidelity time speed limit following measurement strength curve Pareto geometry sequential path detector interferometer measurement back action records 2026
m5041  geodesics on warped product metrics prescribing base curve lifting length integral Clairaut relation terminal angle speed minimization Riemannian submersion information geometry Fisher Rao chain rule distance
~~~
