# 46Z · What changes if one arm of a clock can bypass the local perturbation?

30 December 2026 UTC · [Source 5567ca5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5567ca58307675a4234489afe1e082b10585973c) · [Plan](../RESEARCH_PLAN.md)

## Screen the instrument first

Take the [46Y moving device](finiteclock-proof.md), keeping its invariant total sectors and independently calibrated mean. Replace the optical reference, unknown readout and multiple strengths by a single ancillary two-level system controlling either a baseline or the selected perturbation. Stay at one target quarter turn and the same two circular profiles. Can the dark probability quantify **both** total error and misplaced energy, even when the motion is ordered?

* [Dorner et al., Eqs. (2)–(4)](https://arxiv.org/pdf/1301.7021#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.110.230601), and [Mazzola et al., Eqs. (3)–(7)](https://arxiv.org/pdf/1301.7030#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.110.230602), recover characteristic functions through a Ramsey probe. The overlap measurement itself is standard. [46R](averageclock-proof.md) uses it for a stationary total. The present control is local and relative to the intended input label. Its ordered amplitude need not describe any classical random dwell time.
* [Araújo et al., p. 2](https://arxiv.org/pdf/1309.7976#page=2), [NJP](https://doi.org/10.1088/1367-2630/16/9/093026), show the obstruction to controlling an unknown operation as a black box. [Sector-preserving control, Theorem 2](https://arxiv.org/pdf/2106.12463#page=10), [QIC](https://doi.org/10.26421/QIC21.15-16-5) concerns a choice of physical coherent realization. The bypass here is an added physical interaction and fixes an otherwise hidden relative phase.
* [46Q's shortest arcs](during-proof.md), [46T's rotating frame](movingmean-proof.md) and [46Y's prior studies](finiteclock-protocol.md) supply the speed inequalities. Also checked [a 2026 mean-energy preprint, §IV](https://arxiv.org/abs/2608.22658) on time-independent observable change. The question is a joint estimate for two ordered controls and only a uniform mean budget. Search included excerpts and preprints. No priority claim.

## Frozen comparison

1. Randomize the input label and row uniformly. Use a calibrated coherent switch and read its dark outcome after compensating for the intended phase. No optical retrieval for this test. Derive total and location bounds directly from the length of two curves, allowing arbitrary motion at conserved total. Track resolution near a neighboring label and check whether the scaling is needed. Include missing energy, unknown phase drift and a switch that leaves a path mark.
2. Independently evolve a joint switch and storage state, compare to the amplitude calculation and a rotated-arc inequality to $10^{-9}$ for two, three and held-out seven levels, zero and large sectors and ordered reversals. Check stationary controls and loss of the reference. Compare with a classical interferometer.
3. Predict sample counts against the [46V](shortmask-proof.md) matched 49-path device at a quarter turn, and against a whole class with mean absolute total error at least .20 under an independently known mean at most 1.01. Also test .20 mean misplaced energy at two paths with exact mean cap one. Split .01 per direction equally among three tests. Allow .0002 absolute probability bias, or report required precision if it fails. Count losses and possible setting flags. No physical trial.

## Queries

~~~text
1 Ramsey interferometry ancilla characteristic function work distribution quantum energy measurement controlled unitary Dorner Mazzola Jarzynski
2 site:arxiv.org controlled unknown unitary no go interferometer coherent control of quantum channels vacuum extensions relative phases Araújo
3 site:arxiv.org distributed quantum sensing Ramsey interferometry local energy density dwell time Larmor clock integrated noncommuting generator reconstruction
4 site:arxiv.org robust quantum speed limits shortest path saturation stability fidelity variance energy time dependent near geodesic reverse inequality
5 site:arxiv.org ancilla only verification Hamiltonian energy estimator Hadamard test pure energy eigenvalue witness bounded mean average Hamiltonian variable time positive
6 site:arxiv.org Mazzola Dorner work distribution ancilla single qubit characteristic function Ramsey 2013
7 site:arxiv.org quantum wave Ramsey ancilla characteristic functions noncommuting dwell time clock interferometry time integrated observable Keldysh
8 site:arxiv.org time-dependent quantum speed limit curves phase center rotating frame operator norm variance mean overlap 2025 2026
~~~
