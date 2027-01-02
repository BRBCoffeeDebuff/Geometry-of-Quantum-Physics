# 90A · Can one receiver test all frequency sums?

2 January 2027 UTC · [Source 3deda185](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3deda185245cad14afe54d1a376ef9bbdb767e35) · [Plan](../RESEARCH_PLAN.md)

## Receiver to test

Use [89T](pairarrival.md) and [89Z](cappedpairs.md). Start with exactly one photon in each of two distinguishable inputs and a vacuum output. Each way to make a given frequency sum couples with the same real angular rate $g>0$ to a single stored output for that sum. Different sums are orthogonal and resonant, with no other pair interactions. This is a finite-mode rotating-wave model with the input already loaded. Compare reading the output population after one closed evolution with continuously draining each output at one common population rate $\gamma$ to an initially empty detection channel. A detected emission counts as a pass. The target is the projector onto the equal pair direction in each sum. No adjustment by sum or by input. Compare ordinary amplitude dynamics and a quantum jump model for the same accepted record.

## Prior results

* [Merkouche, Thiel and Smith, Phys. Rev. A 103, 043711 (2021), equations (18)–(22) and the null element](https://arxiv.org/pdf/2101.06360#page=4), [DOI](https://doi.org/10.1103/PhysRevA.103.043711), already derive the weighted two-photon measurement. [Liu and Helmy, npj Quantum Information (2020), equations (1)–(4) in the manuscript](https://arxiv.org/pdf/1912.11505#page=2), [DOI](https://doi.org/10.1038/s41534-020-00293-y), give the coherent sum over alternatives in the broadband limit. These are precedents for the input direction and observable.
* [Solntsev et al., New J. Phys. (2022), manuscript equations (5) and (7), Fig. 2](https://arxiv.org/pdf/2110.03110#page=5), [DOI](https://doi.org/10.1088/1367-2630/ac7348), analyze complete coherent conversion with engineered dispersion for a narrow pump. [Strong coupling between a single photon and a photon pair, manuscript equation (3)](https://arxiv.org/pdf/2401.02738#page=3) treats a two-mode circuit. Neither by itself licenses many equal resonances loaded on demand. The earlier [89N review](joinpair-protocol.md) addresses reverse tests and mode counting.
* [Cavazzoni et al., manuscript equations (4)–(8)](https://arxiv.org/pdf/2205.09408#page=3) give the non-Hermitian trap and eventual efficiency as the projection on the space generated from the trap. [Thiel et al., 2019 manuscript, equations (1)–(2)](https://arxiv.org/pdf/1906.08112#page=2) discuss dark states and symmetry breaking for repeated measurements. [Thiel, Kessler and Barkai](https://arxiv.org/pdf/1912.08649) discuss late tails near degeneracies for decay from the lossy state. The asymptotic bright projection and its instability are prior phenomena. Here the occupied initial state is in the **pair** space and the trap is the **converted** mode.
* Checked public manuscripts, journal links, earlier cited work and later indexed results. No priority claim for damped oscillations, the dark subspace, or the use of a photon counter. Compare the common finite exposure across all multiplicities and the applicability to the full-run bound. Laboratory realizability remains open.

## Falsification plan

1. Evaluate the best possible uniform response with a single closed exposure. Test the ceiling 3/4 from multiplicities one and four. Distinguish finite exact and limiting approximation for two and three frequencies. Try a different loss scale as a control.
2. With $\gamma=4g$, seek a band-independent upper limit below $0.00002$ on the operator error after $gt=8$. Use full matrices on the pair and output states. Cross-check with direct density evolution including an absorbing record and with explicit flux integration. Reserve multiplicity 37 and a coherent state over different sums as checks. Tolerance $10^{-9}$ on exact identities and $10^{-7}$ on converged integrated probabilities. Refine the time grid independently. Include zero coupling, one altered sign, a dark input, slight differential line shifts, and a long observation. Test whether waiting always helps.
3. Use two prepared directions for a sum with two splits, equal and opposite signs. At $gt=8$, assume calibrated efficiency 0.70, independent accidental tag on a missed signal with probability 0.001 per gate, and simultaneous residual bias at most 0.005 per setting. Use 4,000 independent triggers per sign, split total false rejection 0.01 equally across the two rates. Keep every trigger. Simulated records with seed 90001 are a readout illustration. Compare the size of this uncertainty with that required for [89Z](cappedpairs.md). No claim about a low-efficiency full-run test from a visible contrast alone.

## Follow-up on the closed control

After observing the collapse at nine splits in the registered closed control, check the supremum of the minimum closed response across all multiplicities. This additional analysis uses the classical consecutive-speed bound discussed by [Tao, text preceding (1.1)](https://arxiv.org/pdf/1701.02048#page=2), [Besicovitch's independence theorem, quoted as Theorem 3.4](https://arxiv.org/pdf/2006.11644#page=13), and [Kronecker's approximation theorem, Theorem 4 of Banchi et al.](https://arxiv.org/pdf/1608.04722#page=7). These are established tools. Only the consecutive speeds are needed in each squarefree group. Search terms below. Predict the squared sine of $\pi/(1+\lfloor\sqrt d\rfloor)$ and test samples through 64 frequencies, including a direct fixed-time witness when $d$ is a square. The finite controls cannot establish a supremum over unbounded time.

## Search log

~~~text
"lonely runner" consecutive integers 1/(n+1) Kronecker square roots rational independent quantum state transfer simultaneous approximation
site:arxiv.org simultaneous Rabi oscillations incommensurate "Kronecker" square roots number photon perfect transfer Jaynes Cummings nonlinear photon interaction number selective perfect approximation
site:arxiv.org square roots integers simultaneous quantum state transfer pretty good fractional revival Kronecker theorem rational linearly independent squarefree pretty good state transfer
site:arxiv.org "lonely runner" consecutive integers proof elementary gap 1/n speeds largest separation tight
site:arxiv.org "square roots" squarefree linear independence Besicovitch exact theorem square roots distinct square-free integers over rationals Kronecker density approximation
"linear independence" "square roots of distinct squarefree" integers theorem Besicovitch site:arxiv.org OR site:math.uchicago.edu OR site:cambridge.org
two-photon detection joint spectral projection sum frequency conversion unit efficiency bright state quantum state measurement entangled photons SFG two photon detector
single photon pairs upconversion sum frequency generation coherent oscillation perfect conversion two photons collective bright superposition nonlinear optics cavity sum frequency detection dark modes
site:arxiv.org sum frequency generation measurement temporal modes projection nonlinear coupling two photons energy conservation single pass rabi frequency perfect 2026
two photons upconversion conversion to one sum frequency mode complete absorption uniform coupling detector bright states SFG Schmidt time reverse
sum frequency generation two photon measurement joint spectral mode projector Herzchen Merkouche loss resonator detector Rabi bright dark
"sum-frequency" single photon pair damped conversion driven two photons cavity output decay deterministic upconversion waveguide irreversible detection sum frequency time reverse
two photon absorption "sum-frequency" entangled photons dissipative detector nonlinear jump operator Hamiltonian waveguide resonator detection sum-frequency photon pair projection
site:arxiv.org bright dark reservoir quantum first detection absorbing boundary multiple modes detector no-click exact efficiency Zeno critical damping sink
site:arxiv.org exact sum frequency generation deterministic single photons two photon frequency upconversion second harmonic coherent oscillations Rabi photon blockade perfect conversion 2026
site:arxiv.org "Complete conversion between one and two photons" nonlinear waveguide Rabi dispersion mode conversion
site:arxiv.org "two-photon" "sum-frequency" nonlinear optical cavity efficiency single pairs unitary detection photon fusion in resonator Lindblad
site:arxiv.org detection probability bright subspace quantum walk continuous monitoring non-Hermitian sink decay trapped states dark overlap theorem absorption Lindblad
site:arxiv.org dark states trapping survival absorption sink complete graph lower bound efficiency quantum transport continuous non hermitian subspace symmetry noise
site:arxiv.org effective non-Hermitian two level spontaneous emission damped Rabi no jump waiting time distribution mean detection first arrival
site:arxiv.org "trapping" quantum transport Krylov space subspace efficiency dark states non-Hermitian graph invariant Razzoli Novo symmetry continuous time
"absorption" continuous time quantum walk Krylov projector efficiency dark states non-Hermitian sink energy transfer
site:arxiv.org detection time continuous monitoring non-Hermitian channel two level decay instantaneous detection probability decay distribution weak energy splitting quantization mean dwell
"sum frequency generation" "Lindblad" pair input irreversible sum frequency generation two quantum photons dark state single channel unit efficiency multimode resonator
site:arxiv.org single photon upconversion photon pair dissipative cavity irreversible pair detection quantum Zeno Rabi conversion damped sum frequency generation 2025 2026
site:arxiv.org nonlinear dissipation entangled sum frequency generation paired photons spectral coherent two-photon loss reservoir dark states cavity quantum pulse gate joint measurement energy-time bin pairs
~~~
