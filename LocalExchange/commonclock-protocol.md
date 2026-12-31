# 69H · Does reading each route as accurately as possible force a pattern of shared errors?

31 December 2026 UTC · [Source 6d3703b4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6d3703b4f8f7d158abd927f8295532b5e57a64e7) · [Plan](../RESEARCH_PLAN.md)

## Physical comparison

Use n fair binary markers of [69G](halftrain.md). Before the common supply is discarded, also prepare one known phase token, supported on L consecutive levels with prescribed real positive amplitudes c and lowered against the same supply. Assume enough clearance for every shift. Read all n route labels jointly with the token. Compare the best mean fraction correct, the all-correct frequency and the distribution of mistakes with equal individual error from separate references. Test whether achieving the individual optimum forces the joint law, and obtain a noise-tolerant inequality for at least one small case.

## Prior results

* [Bartlett et al., IV C (22)–(24)](https://arxiv.org/pdf/quant-ph/0602069#page=7), [NJP](https://doi.org/10.1088/1367-2630/8/4/058), already optimize the one-qubit phase reference via a sine state and discuss wear in sequential use. [Bounded references, IV](https://arxiv.org/pdf/0812.5040#page=11), [NJP](https://doi.org/10.1088/1367-2630/11/6/063013), describes effective decoherence. [69E](supplyphase-protocol.md) covers energy-conserving control. A new uncorrelated token supplied after dephasing is useless for this task.
* [Optimal phase estimation in quantum networks, (24) and following discussion](https://arxiv.org/pdf/0706.4412#page=4), [J. Phys. A](https://doi.org/10.1088/1751-8113/40/28/S07), and [Optimal probe state, Theorem 3](https://arxiv.org/pdf/2606.18169#page=3), preprint, include the canonical measurement and matrix optimization for suitable periodic costs. [Optimal phase observables, §3.2](https://arxiv.org/pdf/0810.2758#page=11), [J. Phys. A](https://doi.org/10.1088/1751-8113/42/14/145304), describes phase matrices of modulus one. [69F](relativebits-protocol.md) covers pure orbit measurements separately within energy sectors.
* Screen included phase discrimination, clocks, multimeters, correlated errors, measurement uniqueness, bipartite inclusion graphs and graph comparison. Remaining issue is whether good performance on single positions forces the joint **mistake statistics** for this specific invariant measurement with a common token. Indexed publications and accessible preprints, no priority claim.

## Test before calculation

Use sign averaging of the effects to preserve the entire error pattern. Compare edges of the binary cube within each sector with all pairs, test disconnected supports and arbitrary complex effects. Look for a phase average reproducing the joint probabilities and an ordinary classical mechanism mimicking them. Compare direct conserving amplitudes, independent integration refinement and diagonalization, random controls and a deliberately bad clock. Hold out n=4, L=2 uniform token. Seed 69008, algebra $10^{-9}$ and sampling within five standard errors.

Use one lower-bound test of a linear combination of entire-word and per-bit scores on 20,000 independently prepared blocks. Calibrate an absolute .005 per score allowance including missed blocks. Compare with independent bit errors at identical mean accuracy. Pick midpoint between the derived boundary and that competitor after determining the slope. Require certified false rejection and missed separation below .001 each by a bounded tail estimate or discard this design. Other variants are diagnostic. No claims about the mode count of an uncalibrated optical detector.

## Search log

~~~text
site:arxiv.org finite quantum phase reference energy conserving measurement optimal independent qubits collective read relative phase average bit errors many identical equatorial states reference frame Navascues Popescu
site:arxiv.org "reference frame" "phase reference" multiple signals qubits relational measurement optimal amount of information alignment phase estimate a sequence phase shift dephasing BPSK
site:arxiv.org "phase reference" finite resource multiple systems simultaneous discrimination approximate measurements qubit sine phase reference degradation Bartlett optimal likelihood relative phase common error
site:arxiv.org "measuring" repeated qubits with finite quantum reference frame angle error phase covariance finite reference correlations measurement resource reuse 2026
site:arxiv.org maximum likelihood covariant measurement phase difference optimal fidelity many systems quantum clocks relative phase equality canonical phase measurement Holevo
site:arxiv.org "phase reference" "quantum" degradation measuring qubit repeated phase reference single qubit coherent reference shifts relative phase degradation longevity
site:arxiv.org "quantum reference" number states sine profile use many times measurement correlations finite accuracy qubit measurements catalytic phase reference 2025 2026
site:arxiv.org optima phase estimation discrete state discrimination common unknown phase classifier probability all bits correctly error floor quantum training qubits quantum reference phase discrimination
site:arxiv.org "without a phase reference" pilots known phase coding multimode quantum communication probability correct scaling reference amplitude n random binary phase shifts
site:arxiv.org programmable measurement qubit reference frame equatorial orthogonal unknown states discrimination N copies multimeter Fiurasek Dusek 2004
site:arxiv.org "clock" common phase "multiparticle" random errors correlated measurements quantum reference relative time uncertainty classical bits
site:arxiv.org "phase reference" measurement n copies simultaneous quantum reference frame "correlations" joint phase measurement indicator phase shifts shared reference frame average channel decoherence
site:arxiv.org optimal reference frame communicating many identical qubits superselection phases Bagan finite resource phase estimate decoherence random rotation collective twirl
site:arxiv.org "phase reference" "entanglement fidelity" "reference frame" optimal state U(1) maximization channel recovery finite reference frame many photons sine optimal eigenvalues phase estimation binomial
site:arxiv.org "quantum batteries" finite energy gate implementation many qubits product Hadamard fidelity sine error optimal eigenvalue Toeplitz binomial distribution
site:arxiv.org maximum global fidelity optimal phase covariant cloning equatorial states measure prepare n qubits binomial Toeplitz qubit phase estimation measure-and-prepare
site:arxiv.org "quantum clocks" "correlations" time reference retrieval phase variance collective dephasing measurement 2026 phase alignment clock states
site:arxiv.org n qubits "phase reference" "average error" Bob Alice relative phase discrimination bits "phase estimation" BPSK collective
site:arxiv.org "Cost" phase estimation cos^2n theta/2 n copies state estimation cloning kernel optimal input state Berry Holevo
site:arxiv.org "phase estimation" "Toeplitz" cost function covariant phase shift optimal weight sine concentration subspace Hayashi scaling 2026
site:arxiv.org simultaneous optimal measurements conservation law reference system approximate projective measurements Wigner Araki Yanase joint errors phase measurements quantum reference 2026
site:arxiv.org covariant phase measurement uniqueness saturating cost nonnegative connected graph rank one measurement Cauchy Schwarz optimal canonical phase observable
site:arxiv.org "phase" "optimal" "unique" phase estimation positive semidefinite covariant seed Holevo connected graph state discrimination measurement fidelity
site:arxiv.org "uniqueness" optimal measurement geometrically uniform quantum ensembles joint state discrimination cost Hamming distance error patterns
site:arxiv.org graph Laplacian Loewner comparison synchronisation phase matrices rank one approximation spectral gap Poincare variance correlation matrix unit vectors arbitrary graph eigenvalues
site:arxiv.org hypercube graph induced on two consecutive levels subsets spectral gap inclusion graph normalized Laplacian Johnson lattice bipartite Kneser
site:arxiv.org measurement "calibration" measurement rigidity Wigner Araki Yanase relation quantitative noise approximate measurement many qubits conservation law
site:arxiv.org "uniqueness" canonical phase POVM optimality clock coefficient cosine fidelity Holevo rank one measurement optimal 2026
~~~
