# 48D · Does keeping the sum in one oscillator remove the cost of erasing time?

30 December 2026 UTC · [Source f9f21bc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f9f21bc7ae29788207783ce2eba2c6a183b933aa) · [Plan](../RESEARCH_PLAN.md)

## Smallest comparison

Replace [48C's many displaced modes](sumchannel.md) with one oscillator reused at $M$ times. In each gap it passes through a beam splitter with known power survival $\eta_j\in(0,1]$ and a fresh independent vacuum. The lost fields never return. A real controlled displacement from a definite source label $q_j$ at time $j$ is calibrated to add $q_j$ to the **final** coherent amplitude. No subsequent attenuation after time $M$. No intervening operation except those fixed displacements and loss. Any independent initial oscillator and protected partner, any final joint readout of those two only, optional outcome-dependent history phases on the source. No outcome discarded.

Ask for the maximum all-start fringe between any histories of equal total while also discriminating two totals one apart (equal priors). Compare the lossless oscillator, an ordinary coherent seed, the same survival concentrated in one gap, and a squeezed pair plus erasure. The shortest conventional model propagates amplitudes and vacuum through the splitters, then computes overlaps. The geometric candidate removes the direction in the lost field that a different initial pulse can supply. Is the remaining record unavoidable and can one preparation reach the bound for all histories?

## Prior work

* [Louis et al., §III, Eqs. (19)–(20)](https://doi.org/10.1103/PhysRevA.78.022326) explicitly multiply lost coherent overlaps between probe interactions and compensate attenuation in a conditional gate. [Roch et al.](https://doi.org/10.1103/PhysRevLett.112.170501), [Dickel et al., Eq. (1), discussion after Fig. 3 and Appendix D](https://doi.org/10.1103/PhysRevB.97.064508) address cascaded measurements, indistinguishability, propagation loss and compensating pulses. Dephasing even with matched outputs is known.
* [Lupo et al., Eq. (18), Fig. 4](https://doi.org/10.1103/PhysRevA.82.032312) reduce bosonic memory channels to collective modes. [Andersen et al., Fig. 1](https://doi.org/10.1103/PhysRevLett.93.100403) demonstrate continuous variable erasure. Use [47U §3 and its references](lostdial-proof.md) for the retained-partner decoder. Compare the standard [bridge covariance, footnote 2 by Foster et al.](https://arxiv.org/pdf/1904.06998#page=5), [published version](https://doi.org/10.1137/19M1261912).
* These are precedents for the operations and kernels. I did not locate the joint optimum with unrestricted initial probe, compensated real kicks, independent unused taps and only the input partner protected. Index and selected text search with related papers and references. No priority inference.

## Frozen checks

Primary three interactions, survivals $(3/4,2/3)$, total two concentrated at one time, compare first versus middle and first versus last. Binary display uses labels zero and one. Test by explicit splitter propagation and joint quadrature conditioning independently of the projection formula. Check no loss, a single leak, no erasure, reverse correction sign, unequal gains and held-out gaps including irregular five-slot cases. Test identities to $10^{-8}$. For a blind dark-fringe test compare a high energy squeezed pair ($n=50$ per mode) with loss concentrated in the first gap at the same overall survival. One primary pair first versus middle. All-start error allowance .003 and two risks at most .01. No apparatus data.

## Queries

~~~text
1 quantum optics ancilla bus travelling probe QND measurement sum time bins parity sequential displacements loss photon which information geometric dephasing compensating pulse
2 site:arxiv.org measurement induced entanglement remote qubits compensating loss parity which-qubit information indistinguishable fields partial measurement cascade resonator dephasing
3 site:arxiv.org sequential controlled displacements qubus loss coherent state induced dephasing ancilla dephasing Kraus geometric phase gates
4 site:arxiv.org quantum nondemolition measurement sum variable displacement continuous variable losses entangled probes decoherence quantum eraser sequential qubits
5 site:arxiv.org multiple sequential beam splitters pure loss Gaussian shift probe squeezed quantum displacement sensing inaccessible outputs parallel direction environment Gram matrix
6 site:arxiv.org Brownian bridge reproducing kernel pulse displacements decoherence dephasing environment Gaussian process ancilla interactions Brownian bridge
7 site:arxiv.org "Loss in hybrid qubit-bus couplings" qubus transmission loss qubus dephasing gate bus Tavis
8 site:arxiv.org continuous variable quantum erasure measurement feed forward position momentum displacement wave squeezing complementarity recovery Mach Zehnder
9 site:arxiv.org cascaded cavity joint measurement loss entangled probe distinguishability time compensation cavity environment leakage parity exact coherent states amplitudes coherent displacements
10 site:arxiv.org bosonic memory attenuator correlated noises singular modes Lupo Giovannetti memory environment energy loss multiple use mode decomposition
11 site:arxiv.org "Brownian bridge" covariance projection Brownian motion univariate kernel K(s,t) centered indicators
12 site:arxiv.org "dephasing" "Louis" qubus hybrid gates coherent bus controlled displacements qubit environment losses sequential controlled addition total parity probe
13 site:arxiv.org sequential displacement measurement ancilla QND sum partial sums nondestructive erasing information collective observable loss by entangled mode bus "qubus"
14 site:arxiv.org "measurement-induced entanglement" cascaded stochastic master equation compensating pulses losses theory irreversible dephasing Roch Motzoi
~~~
