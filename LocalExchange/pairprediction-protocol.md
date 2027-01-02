# 73D · Can a single-input calibration force two blanks for an antisymmetric pair?

1 January 2027 UTC · [Source fede940f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fede940fb6e7cecb8059a5ccd125cfdbe66fe84a) · [Plan](../RESEARCH_PLAN.md)

## Question and prior results

Use the labels, receiver and common blank of [73C](keeporder.md). Remove the inverse calibration. With just two distinguishable time slots, hold back the state $(|12\rangle-|21\rangle)/\sqrt2$. On a fresh thermal receiver apply the same U at each time and measure whether both probes leave blank. No energy measurement in between. Seek a quantitative lower bound using only single-input failure and the rate of excessive positive work on successful shots. Test whether a commuting mechanism at higher accuracy can be excluded by the same one-way readings. Check both exact and finite energy resolution.

* [Zavatta et al., p. 2, discussion of the adjustable relative phase](https://arxiv.org/pdf/0909.4450#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.103.140406), implement a commutator by erasing information about operator order. [Kraus commutator analysis](https://arxiv.org/abs/2609.21310), 2026 preprint, treats the quantum switch. [68X](oddlevels.md) uses unitary route-preserving rotations and an antisymmetric **output**. Here time order is fixed and a common blank on each output is required. [Barium two-photon test](https://doi.org/10.1103/PhysRevLett.104.253604) concerns particle exchange symmetry, a different question.
* [Quantum union bound, Theorem 1](https://arxiv.org/pdf/1804.08144#page=2), [Proc. R. Soc. A](https://doi.org/10.1098/rspa.2018.0612), controls successive projections with known errors on a common initial state. A successful interaction here can move the receiver to a very different region, even with probability one. [Thermal reuse, Eq. (5)](https://arxiv.org/pdf/1807.07974#page=4) and [73A](unknownreceiver.md) describe special repeated transfers. The [wrap](upward.md) already rules out an unrestricted inverse prediction.
* [Gilyén et al., § on matrix-entry multipliers around Theorems 18–19](https://arxiv.org/pdf/2405.20322#page=46), arXiv version revised 2026, analyze filtering by energy differences. Compare [quantum Metropolis](https://arxiv.org/pdf/0911.3635#page=16). Treat Fourier averaging, the Cauchy characteristic function, conditional thermal weights and the elementary matrix norm estimates as established tools. The open step in this comparison is controlling a second forward contact from a one-sided energy **probability**, with no bound on large downward work. Some literature accessible only as indexed excerpts. No priority inference.

## Comparison before testing

Use the depth-eight ordered receiver and symmetric control of [73C](keeporder.md), $s=\log4$, no intermediate resets. Prepare labels 1 and 2 with equal frequency in a calibration ensemble. Flag any nonblank and any blank for which the **signed** joint work in thermal units exceeds .02. Use the upper tolerance .025 and .00002 exceptional probability. Treat this signed choice as fixed. Compare an adversarial high-cost first step and an idle contact, wrong phase, one cold setting, upper boundary, coherent rotations of hidden levels and arbitrary unitary matrices. Preserve all failures. Compare the singlet, plus pair and the two orders without coherence. Keep ordered classical memory and a symmetric receiver as separate comparators. Establish if the result really witnesses quantum coherence.

Compare full unitary evolution on two slots with the single-probe block calculation at small cutoffs and exact sector sums at depth eight. Independently check a smooth spectral filter and a broken sharp cutoff for operator norm. Require agreement and all inequalities within $10^{-9}$. Use 5,000 and 100,000 fresh runs per arm, seed 73004 and five standard errors plus .0001 for simulation checks. Use exact one-sided binomial bounds, .0005 to the calibration and .0005 to the held-out upper limit on two blanks, with .001 additional absolute bias in the pair including source error. Reject the shared model only when the upper limit is strictly below the predicted lower limit. Require a design with predicted lower limit above .90 for ordered storage or report the shortfall. Estimate sensitivity to an independent reset or altered interaction on the second shot. Secondary diagnostics cannot set this threshold.

## Search log

~~~text
antisymmetric two temporal probes witness non commuting measurement operations chronological order identical final blank photon absorption amplitudes commutator memory physics
site:arxiv.org coherent quantum switch antisymmetric projection commutator time ordered channels noncommutation witness success probability sequential
site:arxiv.org "antisymmetric" two qubit sequential absorption quantum memory symmetric entangled photons temporal modes cavity two-photon absorption singlet cancellation selection rule
site:arxiv.org quantum thermodynamics antisymmetric probe qubit pulses collision model absorption single photon photon pair coherence memory measurement Kraus commutator witness temporal interactions
site:arxiv.org "commutator" sequential bosonic absorption indistinguishability quantum switch two photon decoherence storage photon addition order labels
site:arxiv.org antisymmetric projection "row contraction" commutator curvature inequality almost commuting Drury Arveson shift dimension defect trace
site:arxiv.org stimulated absorption antisymmetric "two-photon" Hong Ou Mandel absorption polarization Bell symmetric selection quantum memory temporal entanglement
site:arxiv.org qubit memory witness swap test commutator repeated channel quantum jump antisymmetric trajectory measurement ordered Kraus operators
"singlet" unable to absorb two-photon process identical photons Bose symmetry photon statistics excitation forbidden transition experiment
site:arxiv.org commutator phase operations "two-photon" interferometric experimental sequential creation annihilation photon addition operator bosonic commutation
"commuting row contractions" "koszul" curvature invariant Fredholm index Drury Arveson normalized commutator Hilbert trace
"almost commuting" row contraction "Drury" commutator approximate von Neumann inequality quantitative bounds
"bosonic" "subproduct" Arveson curvature invariant Fock space commutators Hilbert Series Golod Shafarevich inequality defect trace
site:arxiv.org "Kraus" "commutator" quantum switch success channels interference witness noncommutativity measurement optical experiment Procopio
site:arxiv.org two photon absorption photons Bose Einstein statistics forbidden transitions atomic selection rule English Budker exchange symmetry
site:arxiv.org pair anti symmetric ordered two photon temporal modes polarization NOON absorption time reversed state quantum memory photons common ground
site:arxiv.org "antisymmetric" component "two-photon absorption" temporal exchange reversal entangled photons light matter intermediate pathways destructive interference
site:arxiv.org thermal memory "Kraus operators" repeated collision models commutator two steps stationary bound non commuting output witness
site:arxiv.org "commutation relations" photonic operations creation annihilation superposition subtraction addition Kim Bellini experiment
site:arxiv.org two-step success contraction repeated measurement trajectories quantum union bound thermal state domination Kraus measurement repeated acceptance entangled probes
site:arxiv.org "thermal operations" collision consecutive interactions input entanglement sequential bound cooling excitation memory keeping thermal Gibbs state channel distance
site:arxiv.org "noncommutative union bound" sequential joint probability high success postselection state max relative entropy Berta gentle measurement repeated
site:arxiv.org "quantum union bound" sequential trace non increasing post selection operations projectors gentle measurement Gao Sen
site:arxiv.org thermodynamic resource theory max relative entropy substate Gibbs input cooling thermomajorization probability trace non increasing thermal operations beta swap successive battery
site:arxiv.org "commutator" "Kraus" quantum switch experiment commutation photonic Procopio quantum superposition orders
site:arxiv.org "commutation relation" coherent superposition subtraction addition photon Zavatta Kim direct experiment
site:arxiv.org harmonic oscillator catalysis thermodynamics coherent non-Markovian collision channels resource consumption heat bath algorithmic cooling repeated use
site:arxiv.org "Gibbs" "channel" "postselection" "two" thermal operations Gibbs subpreserving map heat fluctuation Crooks conditional no signalling
"Metropolis" "Schur multiplier" energy filter exp absolute value quantum detailed balance KMS contraction Fourier Cauchy Lindblad algorithms
site:arxiv.org Gibbs sampler energy filtering quantum Metropolis transition function e absolute Bohr frequencies Metropolis filter operator norm completely positive
site:arxiv.org "Cauchy distribution" Gibbs filter quantum Hamiltonian evolution energy differences low operator norm exp absolute value quantum simulated annealing
site:arxiv.org filtered jump operators KMS symmetric quantum Gibbs energy differences rejection-free Metropolis Chen Gilyén error bounded operator
site:arxiv.org Gibbs detailed balance operator monotone min probability e exponent quantum Markov dynamics time filter thermal state metastability approximate energy
site:arxiv.org "quantum Metropolis" amplitude transition min(1 exponential) coherent acceptance energy errors time averaging observable
site:arxiv.org physically implementable Gibbs sampling filter operator norm contraction Schur multipliers frequency Cauchy 2026
site:arxiv.org "postselection" sequential quantum channels noncommutative union bound CP maps multiple probes Kraus Bell thermal error accumulation
~~~
