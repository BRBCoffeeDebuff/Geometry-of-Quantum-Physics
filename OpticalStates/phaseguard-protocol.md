# 53B · Can finite phase controls make path accuracy independent of the array size?

30 December 2026 UTC · [Source 767289c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/767289c1905f9f9442461211e151bad8a8054868) · [Plan](../RESEARCH_PLAN.md)

## Question

Use the [53A model](softmark-proof.md), with calibration error $e$, excess uniform mean surface cost $\epsilon$ and arbitrary signed spectra. Place phase controls at the end of the mixer. Try another set before the mixer if necessary. Preserve the common phase against the reference. Seek a bound on the **averaged path distribution** uniform in $m$, first of order $\sqrt{e+\epsilon}$ and if possible linear. Include errors that interfere coherently outside the two desired rotation types. Dropping their amplitude without checking the cross terms is insufficient. Quantify the number of settings per plate. Compare with phase-insensitive single-excitation optics at the identical settings. Allow misses.

## Established methods

* [Detecting and Eliminating Quantum Noise of Quantum Measurements, § on IZ dephasing, Eq. 24 onward](https://arxiv.org/pdf/2206.13743#page=7), [published](https://doi.org/10.1088/1402-4896/ad7a2a), diagonalizes a reader by random phase flips. [Randomized compiling for subsystem measurements, Thm. 2](https://arxiv.org/pdf/2304.06599#page=8) and [coherence-sensitive noise preprint](https://arxiv.org/abs/2512.13949) represent related efforts. We take phase averaging as prior art.
* [Buscemi on the number of unitaries](https://doi.org/10.1016/j.physleta.2006.08.038), [arXiv](https://arxiv.org/abs/quant-ph/0607034), discusses random-unitary decompositions. Rank bounds and orthogonal characters are standard. The comparison here must respect both winding signs and the unwrapped determinant. Only the fundamental and conjugate sectors need exact removal of mutual coherences. The apparatus may contain other, unbounded representations. No claim of priority from a selective search.

## Comparisons and failure conditions

Test exact finite orthogonality through $m=256$, including odd sizes. Propagate coherent orientations, wrong input paths and extra components through full matrices, and compare explicit averaging with an independent channel calculation. Use seed 5302, $10^{-9}$ tolerance and hold out 17 and 128 paths for wave checks. Challenge shared or missing masks. Reuse the [53A](softmark-check.md) held-out group fault, with a separate prospective measurement of the second group over 2,000 launches. Allow .005 absolute residual bias in each prediction, .025 one-sided size plus .025 calibration, and require .9 power for distinguishing the uncorrected fault from the proposed correction.

## Queries

~~~text
1 twirling independent diagonal phase readout quantum measurements detector tomography convert coherent errors classical noise probabilities optical many port interferometer POVM
2 site:arxiv.org measurement randomized compiling phase twirling Z quantum detectors measurement POVM classical assignment noise coherent readout effects 2026
3 site:arxiv.org dephasing coherent measurement noise twirling Z rotations removes coherent errors computational basis readout POVM quantum
4 site:arxiv.org optical multimode detector tomography randomized phases photon measurement coherent imperfections phase insensitivity detection
5 site:arxiv.org statistical distance measurement errors quantum state overlap coherent interference assignment errors random basis twirl quantum readout
6 site:arxiv.org robust simultaneous state and measurement certification dimension independent average energy source detector path probabilities group randomization
7 site:arxiv.org optimal diagonal unitary ensemble dephasing minimum number random unitaries quantum channel diagonal dephasing pairwise independent characters Hadamard matrix
8 site:arxiv.org twirling qudit dephasing channel generalized Pauli Z average removal coherence measurement readout noise randomized compiling 2026
9 site:arxiv.org minimal cardinality circle symmetric real complex phases unitary 1 design commuting dephasing random signs orthogonal phase sequences
~~~
