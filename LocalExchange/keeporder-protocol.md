# 73C · If two inputs leave the same blank, can the receiver ignore arrival order?

1 January 2027 UTC · [Source 7ff788a0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7ff788a0f35f5751197734c1df9eaf77576e7667) · [Plan](../RESEARCH_PLAN.md)

## Screen and decision

Let m orthogonal, equal-energy probe states be reset to one distinct ground state by a fixed unitary with a Gibbs receiver. We ask for the maximum average blank probability at fixed gap if the successful transition operators commute. Commutation is an extra statement about two successive inputs. An unordered photon occupation basis alone does not imply it. Seek a sharp bound without fitting the receiver dimension and keep an allowance for measured energy errors. Compare full storage of the sequence with storage in symmetric occupation modes.

* [Aksak and Turgut, Theorem 3 and Fig. 1](https://arxiv.org/pdf/1002.0733#page=14), [J. Phys. A](https://doi.org/10.1088/1751-8113/44/27/275304), give the strict exponential trace inequality for the **mean** heat transfer operator of complete pure-state erasure, together with an infinite-level shift construction. See also [Turgut on conditional entropy production](https://pubmed.ncbi.nlm.nih.gov/19518168/). Treat the heat threshold and retention of information as known. Here the blank lies outside the incident subspace, there is a single repeatable unitary, and the extra requirement is a prescribed gap on successful energy transitions. No claim about erasing the blank itself.
* [Laca and Neshveyev, Theorem 2.1, Eqs. (2.1)–(2.2)](https://arxiv.org/pdf/math/0304435#page=5), [JFA](https://doi.org/10.1016/j.jfa.2003.08.008), give the thermal states on the Toeplitz–Pimsner algebra and their word weights. [Finite graphs, Theorem 3.1](https://arxiv.org/pdf/1205.2194#page=6), [published](https://www.sciencedirect.com/science/article/pii/S0022247X1300259X), treats the above-critical inverse temperature case. A density matrix on the ordinary full Fock space has to be normalizable. Algebraic equilibrium states at a boundary need separate care.
* [Davidson and Le, §§1–2, especially p. 5](https://arxiv.org/pdf/0906.4526#page=5), [BLMS](https://doi.org/10.1112/blms/bdq016), review the commuting shift, isometric extension and Wold decomposition for orthogonal shifts. Compare [constrained shift theory](https://arxiv.org/abs/math/0507158) and [stimulated emission and cloning](https://doi.org/10.1103/PhysRevLett.84.2993). Multiplicities of words and symmetric tensors, the normalized symmetric shift and the purely geometric dilation are established. See the project's [hidden states in transfer](../RayGeometry/relay.md) and [blank costs](pricedport.md).
* The remaining check is a quantitative **instrument** comparison using only mean reset success, temperature, gap and a two-way discrepancy rate. Check saturation by an explicit energy-preserving unitary. Search included subsequent work on thermal populations, including [Thm. 1](https://arxiv.org/abs/2610.35433), preprint. Some materials were available only in abstracts or excerpts. No assertion of priority.

## Comparison before computing

Use dimensionless gap $s=\log4$, m=2 equally sampled incident labels. Compare a receiver storing the sequence of arrivals up to length 8 to two symmetric modes truncated at total occupation 8 with normalized creation on each successful input. Check lengths 1 through 12 and the infinite limits. Hold out m=3 and scan through the thermal threshold by changing s. Include a classical ordered memory, no coupling, spectators, a deliberately flawed gap and a weak perturbation spoiling commutation. Compare the coherent order reversal test separately from mean success. Count all failures including leaves of a finite tree.

Independent calculations use explicit matrix dynamics at small cutoffs and a sector count at large cutoffs. Check unitarity, conservation on ideal transfers, commutators, endpoint probabilities and the proposed success bound within $10^{-9}$ where applicable. Verify any uniform estimate on independently attenuated commuting models and hidden-energy rotations. State which perfect-storage claim applies only in the infinite limit.

Use two independent arms with 5,000 then 100,000 launches each. First estimate success on a uniformly chosen excited state. Then weight each excited forward experiment by $e^{-s}/(1+m e^{-s})$ and a blank adjoint experiment by $1/(1+m e^{-s})$. Flag only a transition between the blank and an excited state with absolute combined energy discrepancy measured above .02. Assume additive error at most .005 except with probability .00002 including missing events, and .001 additional absolute bias on the first arm. Require a one-sided lower success bound above the conservative commuting ceiling, with .0005 allocated to each arm using Hoeffding and binomial inversion. No selection on secondary models. Report a zero-flag precision calculation and power for the stated pair. Seed 73003, five standard errors plus .0001. The coherent preparation, thermal input, complete isolation, inverse drive and readout are supplied physics.

## Search log

~~~text
site:arxiv.org "KMS states" Toeplitz Cuntz algebra quasi free dynamics nonuniform energies partition function Fock representation formula
site:arxiv.org Toeplitz-Cuntz KMS states isometries orthogonal ranges Gibbs "Fock space" inverse temperature log n
site:arxiv.org quantum thermodynamics cooling multiple degenerate excited states pure ground state thermal operations erasure bath dimension beta swap degenerate gap entropy
site:arxiv.org "thermal operations" cooling qudit sharp bound largest probability degenerate ground bath perfect reset subspace multilevel erasure
site:arxiv.org "Landauer" "Cuntz" memory quantum channel heat transfer erasure orthogonal isometries work cost infinite reservoir reversible memories
site:arxiv.org bosonic creation isometries noncommuting infinite statistics quantum Boltzmann thermal radiation orthogonal Cuntz equilibrium thermodynamic partition function
site:arxiv.org orthogonal isometries row isometry Wold decomposition full Fock space Popescu theorem left creation operators quantum dynamics
site:arxiv.org "erasure" "isometries" quantum Landauer heat transfer operators reset memory full rank entropy bath Aksak Turgut
"Heat transfer operators" "Turgut" Landauer Erasure isometries shift infinite product Gibbs thermal operation bath heat transfer operator
site:arxiv.org "erasure" "isometries" heat transfer operator thermodynamics Landauer Aksak Turgut operation Gibbs inequality
site:arxiv.org "Landauer erasure" "heat transfer" operator Aksak Turgut exponential finite bath Kraus
"Cuntz" "heat transfer" Landauer erasure "isometries" thermodynamics exponential trace quantum process implementation
site:arxiv.org quasi-free states KMS Toeplitz Cuntz unequal weights Laca Neshveyev Pimsner KMS Fock type finite critical
site:arxiv.org "KMS states" Toeplitz algebra finite graph KMS beta critical spectral radius graph elements equation
site:arxiv.org "Wold decomposition" row isometry Popescu Fock theorem wandering operator algebra dilation V1 V2
site:arxiv.org "infinite statistics" Gibbs Cuntz algebra counting entropy partition function temperature Boltzmann distinguishable quons
site:arxiv.org "Landauer erasure" KMS partition function Gibbs heat operator 2026 follow up Aksak Turgut
Turgut heat work information erasure sum of exponentials Kraft inequality individual inputs reversible multi-valued Landauer fluctuations logical states
site:arxiv.org "Thermalization" "Kraft inequality" information erasure each state work reservoir entropy Landauer worst case deterministic 2025
site:arxiv.org "heat transfer operators" erasure finite thermal bath approximate operation diamond trace norm lower bound efficient Landauer error correction
site:arxiv.org "thermal operations" multiple states to single state stochastic state erasure cooling qudit optimal ground population thermomajorization channel bound 2026
site:arxiv.org Landauer erasure work fluctuations conditional heat arbitrary channel subspace bounds heat exponential object quantum 2025
"orthogonal isometries" "Wold" Popescu Frazho Bunce dilation row contraction theorem noncommuting arxiv wandering subspace theorem
site:arxiv.org "Wold decomposition" "row isometry" wandering subspace isometric dilation Frazho free semigroup Popescu noncommutative
"finite graphs" KMS states gauge an huef Laca Sims 2013 critical "finite graphs" journal doi
site:arxiv.org "quantum coding" Kraft McMillan Gibbs inequality prefix code length quantum coding Schumacher Westmoreland
site:arxiv.org "thermal operations" "beta" "erasure" approximate extraction reverse record reversible information heat fluctuation theorem energy memory bound trace closure Landauer
site:arxiv.org "Drury-Arveson" commuting row contraction Gibbs thermal trace inequality dimension symmetric Fock vacuum defect operator number energy weighted
site:arxiv.org "commuting row contractions" universal shift curvature invariant defect operator Arveson iteration dimension symmetric Fock dilation theorem
site:arxiv.org subproduct systems KMS states symmetric Fock Hilbert polynomial Poincare series weighted thermal dimension defect projection equilibrium shifts Arveson
"commuting" "row contraction" thermal KMS Gibbs distance quantum channel Cuntz weighted trace defects symmetric Fock defect occupation
site:arxiv.org optimal photon addition probability bosonic stimulated emission arbitrary photon state Schwinger symmetrization isometry universal cloning fidelity thermodynamics indistinguishable photons
"probability" symmetrization optimal cloning projection symmetric subspace universal Werner stimulated emission probability linear optics bosons adding one qubit
site:arxiv.org absorbing unknown photon arbitrary polarization memory bosonic symmetric storage ordered sequences qubit Jaynes Cummings many-body unitarity recording information
site:arxiv.org bosonic interference memory photon absorption thermal operations degenerate basis thermal bath harmonic m oscillators optimal absorption reset qubit Gibbs bound
site:arxiv.org stimulated emission photon addition thermal probability of erasure Kribs annihilation Drury Arveson channel Bose enhancement information thermal machine
site:arxiv.org Gibbs subproduct system "KMS" subshift Fock spaces operator algebra defect "partition function" finite type creation operators
"Drury-Arveson" "KMS states" defect module Hilbert space Toeplitz partition function "trace" algebra
"Arveson" symmetric Fock space operator shift "KMS" state equilibrium quantum thermal state Bose ideal Toeplitz gauge
"commuting row contraction" "partition function" KMS GNS Gibbs trace symmetric shift operator algebra
site:arxiv.org "symmetric Fock" thermal quantum information self-testing tensor powers activation bosonic occupation probability Drury Arveson symmetric power projection Werner cloning
site:arxiv.org quantum indistinguishability bosonic coherent addition thermal occupancy universal clipping full fock statistics entropy channel capacity symmetric projection
site:arxiv.org thermodynamic erasure "Cuntz" bosonic encoding Gibbs trace entropy full Fock memory quantum Landauer
site:arxiv.org "quantum erasure" conditional heat Kraus heat transfer operator "Gibbs" 2025 2026
"Heat transfer operators associated" "Landauer" Aksak finite bath 2025 2026 entropy machine limitations heat quantum erasure
~~~
