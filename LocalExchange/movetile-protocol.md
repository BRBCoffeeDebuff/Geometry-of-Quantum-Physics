# 72S · Which small loops control one large rectangle?

1 January 2027 UTC · [Source 2faa7c8e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2faa7c8e433826d1fb9c726a5ced2c26470c8e4e) · [Plan](../RESEARCH_PLAN.md)

## Smallest comparison

[72R](smallloops.md) ruled out inferring the large loop from tiny errors on the starting wave. Take two reversible pulses U,W and a phase reference z. Is there a sharp upper bound on the large dark probability from the **average** small probability on appropriately shifted inputs? Can an independent bound on the cost of preparing these states replace those extra readings? Assume no Weyl relation. Keep separate the dynamical energy, a density ratio and ordinary relative entropy. The thermal counterexample search below also prepares the next study if a cost bound proves too weak.

## Closest results located

* The expansion of a commutator into conjugates is elementary group algebra. See related [staircase expansions](https://www.ms.uky.edu/~jack/2013-06-21-Commutator.pdf), online notes, and [non-Abelian Stokes, Eq. (33)](https://arxiv.org/pdf/hep-lat/0309023#page=9), [PRD](https://doi.org/10.1103/PhysRevD.69.114502), on gauge transport with additional color variables. Our unitaries are group elements and the product order matters.
* [Zalka, Eqs. (17)–(19)](https://arxiv.org/pdf/quant-ph/9711070#page=7), [PRA](https://doi.org/10.1103/PhysRevA.60.2746), minimizes the sum of squared chords by equal arc spacing for a query path. That argument permits a phase convention for the endpoints. Here we retain the phase relative to a bypass through the entire real angle up to $\pi$. [Carignan-Dugas et al., Theorem 1 and Corollary 2](https://arxiv.org/pdf/1610.05296#page=4), [NJP](https://doi.org/10.1088/1367-2630/ab1800), bound channel composition by gate fidelities. The dark-port observable retains global phase and uses one specified ensemble of input states. Treat the arc idea and coherent error accumulation as established work.
* [Datta, Definition 1, Eq. (6)](https://arxiv.org/pdf/0803.2770#page=3), [IEEE TIT](https://doi.org/10.1109/TIT.2009.2018325), gives the operator domination cost. [Müller-Hermes and Reeb, Theorem 1](https://arxiv.org/pdf/1512.06117#page=2), [AHP](https://doi.org/10.1007/s00023-017-0550-9), gives data processing including the binary comparison. See also the [substate theorem](https://arxiv.org/abs/0705.2437), arXiv text. [A modular preparation bound, Prop. 1](https://arxiv.org/pdf/2605.18640#page=2), May 2026 preprint, gives a necessary norm cost. The question here requires a sufficient one.
* [Shirokov, Proposition 3](https://arxiv.org/pdf/1706.00361#page=6), [Problems of Information Transmission](https://doi.org/10.1134/S0032946018010027), concerns channel convergence under a discrete confining energy. [Van Luijk, Eq. (1.9) and Definition 2.5](https://arxiv.org/pdf/2405.10259#page=4), [CMP](https://doi.org/10.1007/s00220-025-05282-w), bounds compositions in an energy-constrained operator norm. One thermal input does not measure that supremum. See also [state-dependent Trotter limits](https://doi.org/10.1103/PhysRevA.107.L040201).
* The search included remote preparation, channel errors, subsequent work on energy-limited dynamics, quantum field entropy bounds, sharp geometric bounds, Haar localization and angular cuts. Some records were accessible only as abstracts or search extracts. I did not locate the precise comparison of a rectangular return with a uniformly chosen translated small loop. No priority claim.

## Registered tests

Use the two paths with the same reference as [72R](smallloops.md). Fix the large rectangle at translation .5 and slope $\pi$. Split into $m=n=2,4,8,16$ parts per coordinate. The primary grid is four by four. Translate the input by the inverse of the ordered transport to a uniformly selected tile, run only the small loop and compare to the phase of one tile. For the infinite line the prediction is zero everywhere. For the circle with density proportional to $\exp(-1/[x(1-x)])$, a translated packet can cross the seam, and the large probability is .5. Test the shortcut of using the first tile only. Include an extra scalar phase to test sharpness. The classical comparator is the same wave with spatial phase modulation. No click rule follows from the wave alone.

Implement independent pulse arrays and density integrals. Use grids of 256, 1,024 and 4,096 positions per unit. Require final absolute probability error below $10^{-6}$. Check the ordered identity to $10^{-10}$ on noncommuting random Hermitian drives of dimensions 3 and 7 with mixed input, and challenge it on held-out unequal sides and deliberately reversed transport. Check the density and entropy bounds against direct matrix calculations. Separate finite sampling from the grid. Seed 72019.

At 50,000 independent primary launches reject the calibrated line model if 20 or more dark records occur. Require each error below .001 allowing .0001 total absolute bias per predicted probability. A run of 500 is exploratory. Independently of that classification, compute a one-sided .999 bound on the large ideal probability if the primary scan gives no dark records, allowing the same bias. Target less than .10. Compare direct large-loop cost. Calibrate random starting offsets, pulse repetition and inverse errors, path phase, state drift, misses and detector noise without fitting to the held-out returns. Use five standard errors plus two counts for sampling checks.

## Search log

~~~text
faithful state approximation Reeh Schlieder energy bound remote state preparation quantitative commutant cost Tomita energy constrained
site:arxiv.org quantum field theory Bekenstein bound relative entropy local unitary finite energy region Longo wedge
site:arxiv.org quantum relative entropy two outcome data processing rare event bound substate theorem max relative entropy
site:arxiv.org state dependent commutation stability Weyl relation tracial error accumulation self testing local commutator telescoping
site:arxiv.org energy-constrained diamond norm convergence channel approximation trace class faithfulness thermal state estimate infinite dimensions
site:arxiv.org phase space commutator loop Weyl relations approximate propagation group composition state dependent operator norm compact
operator theory transition finite energy thermal density energy-constrained distinguishability entangled probe trace norm lower bounds faithfulness
operator growth control modular Hamiltonian energy bounds state dependent errors Weyl displaced thermal state Rényi entropy
quantum Gibbs relative entropy finite cost for translation with density flat at boundary angle position commutator phase discontinuity rotor piecewise intervals Haar wavelets
quantum "Weyl" relation CCR Gibbs state logarithmic energy finite entropy unbounded generator translation discontinuity finite phase space loop
site:arxiv.org operator estimates energy constrained diamond norms single faithful state entangled testing channels continuous variable tomography energy
site:arxiv.org quantum gates phase testing Weyl relation unitary stability state-dependent distance non tracial transport state
site:arxiv.org substate theorem relative entropy Jain Radhakrishnan Sen distinguishability rare event application
site:arxiv.org relative entropy bound probabilities of rare events D(p||q) binary hypothesis testing changes KL transport robustness
site:arxiv.org max relative entropy density operator domination unsmoothed Datta commutant purification
site:arxiv.org displaced thermal states Renyi divergences Petz formulas phase space Gaussian sandwiched relative entropy
site:arxiv.org approximate representations amenable groups Gowers Hatami state dependent distance approximate commuting unitaries state
state dependent errors propagation self-testing observables approximate commutation on state of remote entangled system consistency bipartite trick
telescoping group commutator rectangle product conjugates tiling non Abelian Stokes lattice plaquettes Wilson loops exact path ordering
site:arxiv.org Wilson loops lattice plaquette conjugation ordering non-Abelian Stokes theorem rectangular product gauge fields
site:arxiv.org quantum simulation state dependent product formula errors telescoping bound initial state circuit verification randomized local checks
site:arxiv.org quantum gate error telescope hybrid argument fidelity non-commutative union bound product of unitaries
site:arxiv.org energy limited quantum dynamics commutator bound Trotter Lie product state dependent propagation energy norms
site:arxiv.org operators domination Renyi sandwiched data processing infinite dimensions von Neumann algebras alpha
site:arxiv.org phase space displacement estimation geometric phase rectangle composition error hidden approximate Weyl relation
site:arxiv.org thermal modular Hamiltonian commutator response rare states finite entropy quantum rotor angle discontinuity finite fractional kinetic energy
dyadic intervals fractional sobolev norm localization sum hardy inequality zero extension s less than 1/2
fractional Poincare Hardy inequality interval s less than 1/2 dyadic decomposition periodic boundary weights Fourier equivalence fractional Sobolev
site:arxiv.org fractional hardy inequality zero extension interval sp<1 fractional Sobolev half-space 1D
site:arxiv.org multiplication indicators characteristic functions H^s less than 1/2 Sobolev functions uniform intervals
site:arxiv.org Haar wavelet basis H^s Sobolev 1/2 dyadic orthonormal equivalence
site:arxiv.org quantum rotor Weyl phase compact angle finite energy Fourier fractional Laplacian Gibbs state energy-limited
site:arxiv.org relative entropy monotonicity arbitrary trace class separable Hilbert space quantum positive maps
site:arxiv.org state dependent Trotter commutator error control telescoping orbit
"Haar" "Sobolev spaces" Seeger Ullrich unconditional basis fractional Sobolev arxiv Haar system
dyadic Haar Schrödinger operator Gibbs state ultrametric hierarchical Laplacian Haar dyadic heat kernel
energy limited quantum dynamics finite mean energy vs energy limited van Luijk definitions state dependent Trotter estimates Shirokov
site:arxiv.org non-abelian stokes theorem lattice plaquettes parallel transport ordered product Wilson loop formula rectangles identity
site:arxiv.org quantum field theory modular energy cost Reeh Schlieder test Bekenstein bound 2026 Longo
site:arxiv.org verification of bosonic channels displaced states trace-norm guarantee energy controlled coherent probes gate error
site:arxiv.org translating Haar wavelets matrices almost diagonal unconditional transform commutator localization bound
product of conjugates commutator [x^m,y^n] product mn [x,y] commutator expansion group theory
site:arxiv.org commutator identities product conjugates powers [a^n,b^m] commutator length group
site:arxiv.org lattice gauge theory non-abelian Wilson loop ordered product plaquette spanning tree group element connector lattice stokes theorem
site:arxiv.org operator norm approximate representations telescope error state local observables noncommutative union bound quantum Zeno
site:arxiv.org energy constrained diamond norm operator E-norm Shirokov Trotter finite energy states
site:arxiv.org relative entropy Reeh Schlieder energy cost preparable state follower 2605.18640
sharp composition bound coherent errors unitary infidelity arcsin square root error quantum gates Wallman Carignan Dugas optimal
site:arxiv.org bounding average fidelity composite channels unitary coherent error cos sum arccos triangle inequality
site:arxiv.org quantum algorithm hybrid argument angles Zalka optimal Grover arcsin square root average query angle Jensen inequality
site:arxiv.org quantum speed limit product unitaries triangle sum arcsin state norm controlled phase interference quantum gates
sum sin squared angles fixed pi/2 minimum smoothing convexity product gate error composition arccos optimal bound
site:arxiv.org operational distinguishability Bures angle composition entanglement fidelity polished distance telescoping bound quantum channel phase sensitive
site:arxiv.org rigorous sine squared bound Grover quantum searching tight angle averages nonuniform probability amplitude amplification
~~~
