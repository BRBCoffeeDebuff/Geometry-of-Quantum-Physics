# 75Q · Can two measured delays replace a spectral calibration?

1 January 2027 UTC · [Source 2da94934](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2da949348498d8aa07ff58d31514e985e272bdca) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Keep the three stopped readings of [75M](thirdclock.md). Add reference runs on the first unswitched segment to measure real global overlaps for delays $h$ and $2h$, where $h=\arcsin(.30)/2$ in the old time units. Test any model with one fixed unitary step of length $h$ on the entire signal and partner, same step on the reference and during the three stops, allowing arbitrary mixtures sampled independently of the choice of test. Seek an inequality separating the four-step example without any bound on generator width or variance. Check what the two interferometric runs alone can do. Test a simpler direct comparison of the same delay at different starts.

* [Manos et al., timed measurements, Eqs. (43)–(47)](https://arxiv.org/pdf/2507.06912#page=9) and [our 75P variance test](rmsclock.md) address time records with spectral premises. Here the moments would be measured coherently instead. The invariance of global overlaps under a common time translation follows from unitarity. [70C](clocklift.md) studied the converse for a continuum of ray matches with finite rank. Keep the direct invariance test as established prior knowledge.
* [Mazzola, De Chiara and Paternostro, Fig. 1 and p. 2](https://arxiv.org/pdf/1301.7030#page=2), [Phys. Rev. Lett. 110, 230602](https://doi.org/10.1103/PhysRevLett.110.230602), describe an ancilla-assisted Ramsey measurement for a characteristic function of work. The controlled operations are different. The interferometric principle is standard. [Overlap certification, Fig. 1 and Theorem 1](https://arxiv.org/pdf/2003.01032), [Quantum 5, 424](https://doi.org/10.22331/q-2021-04-06-424), uses prepare-and-measure dimension assumptions. We would instead trust the overlap analyzer on the complete system and the Pauli relation on the visible part.
* Searches include equal-lag stationarity, Gram constraints, angle inequalities, survival amplitudes, finite spectral moments, time translation symmetry and clock aliases. Public papers and index results. Citation tracking incomplete. No priority claim for applying these tools to a chosen score.

## Checks fixed before computing

Predict the two reference overlaps and three signs for the switched wave. Seek a closed analytic robustness bound for the fixed-step model. Check high-frequency aliases, common timing offsets and uncompensated phase shifts. Use explicit propagation and a separate spectral or geometric calculation. Require agreement within $10^{-8}$, with tolerances and seeds recorded. Try removing one reference delay and test whether a direct two-run measurement is cheaper than the full score. Keep the simplest successful comparison and state what access it requires.

At $a=.30$ design a single prospective test with total one-sided risk .001. Use a fixed total bias allowance .0003 per sign mean including timing, phase and loss in either realization. Choose sample sizes before sampling to separate the ideal signals after calibration with at least .002 score margin if possible. Keep all trials, use seed 75017, 20,000 repetitions and adverse controls. Treat alternative comparisons as exploratory. Mean calibrations must involve the same distribution of devices at the same physical delay.

## Refinement before data generation

[Chruściński, below Eq. (1.1)](https://arxiv.org/pdf/2210.02770#page=1), [Scientific Reports](https://doi.org/10.1038/s41598-022-25694-1), discusses time homogeneity under a constant total Hamiltonian. [Gorin et al., Eqs. (6)–(7)](https://arxiv.org/pdf/quant-ph/0607050#page=7), [Physics Reports](https://doi.org/10.1016/j.physrep.2006.09.003), use the echo operator. The group identity and reversal principle are established. The practical question is whether an ordinary arm detector alone resolves this particular four-mode program once its first rotation can be inverted.

Select the two-arm return comparison as the one prospective test. Use the difference of **positive fractions** on the initial visible arm, 4096 independent launches per setting. Compare the first $2h$ of evolution against the evolution through the third stop followed by the complete inverse of the first segment. Use the conservative bias allowance .0003 per sign, one-sided risk .001. Test an incomplete inverse and independently drawn high frequencies as broken controls. Other comparisons are analytic or exploratory.

## Search log

~~~text
time translation invariance quantum wave packets autocorrelation function same time difference survival multiple times interferometry time independent Hamiltonian Gram matrix state trajectories
"Timed demolition measurements" Gram matrix measured overlaps unbounded energy constraints Vandermonde time labels
finite time states given Gram matrix time translation stationary realizability unitary group equidistant quantum snapshots Toeplitz moments
witness time dependent Hamiltonian compares survival amplitude different starting times dynamical quantum process interferometer Loschmidt echoes nonstationary overlap
time translation symmetry dimension witness multitime interference Gram matrix prepare measure quantum control detect driven dynamics stationary
Time independent Hamiltonian overlap Gram kernel path length conditions geodesic quantum time-independent direction Pancharatnam phase clocks
timed measurements unbounded spectrum almost periodic finite clock frequencies aliases energy variance spectral measure phase estimation interference
quantum speed limit saturation between three pure states equal time Gram cosine geodesic overlap projective angle stability Mandelstam Tamm
arxiv "overlaps" "prepare-and-measure" Gram matrix constraints probabilities semidefinite correlations pure states prepare measure overlap de Vicente
arxiv real part characteristic function Hamiltonian controlled unitary interferometer work probe overlap spectral distribution Hadamard test
"stationarity" "Leggett-Garg" same time difference correlation quantum time invariance witnesses coherent superpositions
arxiv equal-time-step overlaps quantum states Gram matrix generalized time translation energy witness fidelity time estimate dynamics clock ancillary
"three states" fidelity "triangle inequality" state overlaps Gram determinant inequalities quantum bound third interference temporal memory
quantum clock measure finite time autocorrelation survival phase energy spectrum aliasing interferometry overlap stability stationarity quantum speed limit time independent
Toeplitz matrix quantum time evolution identical real overlap finite differences positive definite measure autocorrelation "time" quantum speed limits
quantum time translation test time-independent Hamiltonian Loschmidt echo inverse forward start times same duration fixed unitary group quench fidelity
unitarity test time translation symmetry Hamiltonian inverse evolution echo fixed gate temporal drift repeated gates reverse pulse self consistency
"time dependence" "Loschmidt echo" Hamiltonian testing reciprocity forward backward identity input return projection time dependent quantum control
quantum dynamical map "time-homogeneity" witness quantum process stationarity inverse gate echo group dynamical map consistency test
arxiv Loschmidt echo review Gorin Eq 1 Peres fidelity inverse propagation perturbation dynamics
arxiv "Time inhomogeneous quantum dynamical maps" time translational invariance semigroup property
~~~
