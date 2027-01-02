# 68U · If a second coherent reading equals a copy of the first, how close is the device to a projection?

31 December 2026 UTC · [Source 08c69b1f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/08c69b1fcaff77cd8a245c2f520398709e1fb454) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Use a finite lossless splitter with two labeled outputs, one fixed matrix per output, unchanged between uses. Compare applying it a second time with writing the first label into a fresh path register while leaving the wave alone. Give the copies a common calibrated phase and interfere the complete outputs. Test whether the difference port bounds the distance of both matrices together to a complementary pair of projections. Seek a sharp constant and an equal-rank version when mean single-channel throughput is half. Uniform input over all modes, no inaccessible record. Compare to repeating a recorded label without comparing the residual waves.

## Prior work

* [Coecke and Pavlovic, §1.5.1, Theorems 1.5–1.6](https://arxiv.org/pdf/quant-ph/0608035#page=26), book chapter manuscript, already use idempotence with copying, completeness and self-adjointness to characterize sharp measurements. [Buscemi, D'Ariano and Perinotti, Eqs. (6), (8) and (13)–(14)](https://arxiv.org/pdf/quant-ph/0310041#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.92.070403), treat repeatable labels in the pure-instrument case and exhibit infinite-dimensional exceptions to orthogonality. Recorded repeatability does not determine the coherent action within an accepted space.
* [Oi, Eqs. (2)–(5)](https://arxiv.org/pdf/quant-ph/0303178#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.91.067902), relates interference to Hilbert–Schmidt distance. [de la Salle, Theorem 1.2](https://arxiv.org/pdf/2103.14126#page=2), [C. R. Math.](https://doi.org/10.5802/crmath.326), rounds positive measurement effects to projections in a state norm when almost sharp. We need control of the transmitted amplitudes including phases. [Lei and Vu §2.3, Lemma 1](https://arxiv.org/pdf/1401.6978#page=8), [Annals of Statistics](https://doi.org/10.1214/14-AOS1273), give the trace-constrained variational principle for the convex hull of rank-k projections. [Tian et al.](https://arxiv.org/abs/2312.01233) address a related distance starting at an exact idempotent. Earlier and later indexed literature searched under matrix approximation, coherent copying, temporal measurements, categorical quantum mechanics and positive measurement rounding. Accessible versions only, no priority claim.

## Before the calculation

Treat the full interference as a norm between two isometries. Try expanding in terms of each effect $K_i^\dagger K_i$, then averaging over projections with this mean. Check whether a single controlled comparison suffices to certify a fixed nearest projection with the correct rank and useful bounds for several stages. Try to break it with scalar phase errors, a split of constant strength, deliberate loss, and biased input. Test general complex isometries, known projection structures, basis changes and a nontrivial internal turn. Independently compute port powers by propagating labeled inputs, compare to best projections by spectral optimization and a two-mode grid. Include a held-out sequence. Trial design for a variable internal phase with perfect bit repetition, absolute bias .001, one primary cutoff, .001 risks. Set counts before drawing. Seed 68021, algebra $10^{-9}$, sampling five standard errors.

## Search log

~~~text
approximate contractive idempotent distance to orthogonal projection Hilbert Schmidt norm Frobenius matrix stability almost projection
almost idempotent contraction stability nearby projection operator norm square root k theory constructive approximate idempotents
site:arxiv.org "idempotent" "matched projection" Hilbert Schmidt Frobenius norm nearest projection Tian Xu
site:arxiv.org "almost idempotent" contractions operators stability orthogonal projection Hilbert Schmidt norm matrices
site:arxiv.org approximate projections idempotence contraction normalized Frobenius distance square root polar estimate
quantum ideal measurement Lüders instrument repeatability nondisturbance passivity minimal disturbance coherent implementation interferometer Kraus calibration
site:arxiv.org repeatability projective instrument unitary freedom measure fidelity ideal Lüders channel interferometry coherent control bypass
site:arxiv.org idempotent contraction orthogonal projection approximate bounded Hilbert space non self adjoint defect norm
site:arxiv.org self testing Lüders instrument sequential measurement projective ideal repeatability certification disturbance
site:arxiv.org coherent measurements interferometric visibility average gate fidelity trace Kraus operator channel Pauli double pass calibration
site:arxiv.org projection criteria near idempotent contraction normalized Hilbert Schmidt functional calculus approximate representation stability
"closest orthogonal projector" Frobenius norm arbitrary matrix Hermitian part fixed rank Fan maximum approximation
"distance" "nearest orthogonal projection" Frobenius norm matrix non hermitian best rank orthogonal projection eigenvalue
"Fantope" trace r convex hull "projection matrices" Vu lemma spectral rounding
"repeatability" "Kraus" distance to Lüders operator approximate single measurement strength second pass repeatability polar decomposition interferometry
"coherent" "idempotence" nearest projection passive repeatability two pass quantum measurement disturbance signal contraction
site:arxiv.org "repeatable" "Lüders" minimally disturbing measurement entropy extremal operations contraction
site:arxiv.org approximate repeatable generalized measurements close to projection sharp measurement quantitative measure disturbing
site:arxiv.org "Fantope" extremal points convex hull rank projector trace Vu projection random rounding
site:arxiv.org robustness "repeatability" self testing projective Lüders instruments ideal sequential measurement approximate idempotent contractions
site:arxiv.org "coherent" "repeatability" quantum measurement test compare two measurements unitary copy second pointer repeatability coherent outcomes CNOT
site:arxiv.org von Neumann measurement coherent copied record isometry Lüders repeatability controlled-NOT copying quantum nondemolition testing apparatus
site:arxiv.org approximate "Frobenius" repeatability quantum instruments measurement ideality coherent premeasurement minimal disturbance contraction
site:arxiv.org self testing quantum instrument certification sequential Lüders measurements ancilla interference channel distance
site:arxiv.org idempotent structures dagger category measurement copying coalgebra coassociativity orthogonal projections categorical quantum mechanics projective measurements
site:arxiv.org approximate coassociativity dagger special Frobenius measurement quantum mechanics projections robustness category Hilbert spaces
"quantum measurements" "coassociativity" projectors comodule copying categorical quantum mechanics dagger Hilbert spaces
site:arxiv.org comparison copied readout and second measurement coherent nondemolition repeatability self testing error Kraus unitary perturbation Lüders projection instrument
"Quantum measurements without sums" theorem coalgebra self adjoint delta completeness von Neumann Coecke Pavlovic journal arxiv
site:arxiv.org "Quantum measurements without sums" "Theorem" measurements coalgebras PVM copy equation
site:arxiv.org "projector-valued" spectrum coalgebra measurement coassociativity theorem categorical copy Coecke Pavlovic
site:arxiv.org orthogonalization almost projective measurements tracial states de la Salle measurement Lüders quantum correlations projective POVM closeness
site:arxiv.org POVM almost orthogonal rounding distance trace norm synchrony state-dependent robust projective measurements 2025 2026
"quantum measurements without sums" chapman hall doi 2007 Coecke chapter 1
"Orthogonalization of Positive Operator Valued Measures" de la salle doi publication
~~~
