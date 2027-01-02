# 84S · Is the eventual winner visible in the analog deposits before the sweep crosses even the lowest frequency?

2 January 2027 UTC · [Source df294520](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/df294520b984547f9d14a524dfb13781f4dede8d) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior work

Use the [original star](../PhaseRouting/README.md) before its first resonance. Test whether smaller leaf frequency implies strictly larger signal at a common early time for **all** frequency lists and any finite number of leaves, including arbitrarily close leaves. The earlier [finite-time obstruction](../PhaseRouting/FollowUp/deposits.md) concerns a large transfer. An ordered but small signal could be enough to seed a separate amplifier. No assumption about such a detector is made in this step.

* [Many-level Rabi pulse design](https://arxiv.org/pdf/quant-ph/0503197#page=1), preprint Eq. (1) and surrounding discussion, optimizes transfer to a preselected level. Weak driving and the Fourier line shape of a pulse are standard. [Exact star walk](https://doi.org/10.1088/1751-8113/42/11/115205), [Eq. (1)](https://arxiv.org/pdf/0903.1149#page=2), uses a graph Laplacian, with symmetric leaves. Our specific question is strict ordering with nonidentical frequencies after including depletion and phase feedback from every leaf.
* [Quantum speed limits for leakage and decoherence](https://doi.org/10.1103/PhysRevLett.115.210402), [Eqs. (6)–(7)](https://arxiv.org/pdf/1505.07850), address leakage bounds. We use an elementary two-subspace angle bound with time-varying couplings. [Note 12 §3](../PhaseRouting/README.md) identifies partial column populations with rotor action changes. Sorting these ideal readings is distinct from creating a physical bit.
* Searched short-pulse spectroscopy, multistate control, star walks, mode selection and amplifier models. Selected manuscripts, thesis passages and abstracts only. No priority claim.

## Fixed comparison

Use dimensionless elapsed time 1 of the original duration 8 sweep, held-out time 2 of 16, and a simpler constant center at −.2 with total link .40 for 1.5. Compare with the undepleted drive prediction. Check whether $m(q_i-q_j)/(d_j-d_i)$ has bounds independent of all other frequencies. Compare direct DOP853, a separate time mesh, direct diagonalization for constant pulses and a fixed-history Fourier integral to $10^{-9}$ on reference trajectories. Include 2, 3, 4, 8 branches, equality, small gains and unequal links. Try long pulses and a center above the leaves. For 60/30/10, compare the calibrated precision needed to distinguish the two highest deposits for these drives. Retain every unresolved draw. No stopping rule or irreversible transfer inferred.

## Search log

~~~text
star Hamiltonian quantum transition probability ordering short time detuning nearest resonance brightest Rabi pulse multiple upper excited levels common state off resonant spectroscopy
site:arxiv.org multistate coherent "star" multilevel Morris Shore common ground detuning short pulse transfer probability nearest resonance degenerate
site:arxiv.org quantum short time selective population transfer pulse Rabi sinc off resonant side lobes finite time detuning monotonicity multiple energy levels
"transition probability" "detuning" "monotonic" finite rectangular pulse Rabi frequency response first lobe line broadening
"winner-take-all" "mode competition" initial intensities laser mode selection strongest seed saturable competing amplifiers
site:arxiv.org winner take all photonic competitive laser modes initial seed coupled mode competition saturable gain mode selection
site:arxiv.org nonlinear competition "Born rule" amplifier detector spontaneous symmetry breaking bifurcation measurement competing detectors random quantum probabilities
optical comparator weak field resonant mode competition quantum measurement Born rule detectors winner take all initial amplitude threshold amplifier
"short time" quantum star Hamiltonian detuning monotonic comparison driven transition moving central oscillator multilevel almost degenerate excited states
site:arxiv.org population transfer short time quantum speed limit overlap survival amplitude Mandelstam Tamm time-dependent norm Fubini Study leakage subspace
site:arxiv.org Schroedinger coupled "star graph" detuning transition amplitude probability dominant vertex ranking continuous quantum walk
site:arxiv.org measurement symmetry breaking Curie Weiss initial measurement bias detector amplifier sign of order parameter quantum apparatus tiny signal phase transition
"sinc" Rabi pulse off-resonant line shape square pulse transition probability spectroscopy weak excitation Fourier transform atomic frequencies
"ordering" monotonicity central spin detuning peripheral spin transition probabilities inhomogeneous star first excitation short time
site:arxiv.org speed limit leakage population transfer off-diagonal norm Hamiltonian subspace Marvian Lidar leakage
~~~
