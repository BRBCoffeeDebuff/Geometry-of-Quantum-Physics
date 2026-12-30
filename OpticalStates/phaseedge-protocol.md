# 43Q · Does a shortest loop force two adjacent readings?

30 December 2026 UTC · [Source a7e90e9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a7e90e91ee9837952f6a5410f22d0457b365e0dd) · [Plan](../RESEARCH_PLAN.md)

## Screen

Fix the phase around a loop of pure states. Compare three costs in an explicitly controlled phase register. Use the [43P](phasebill-proof.md) harmonic cost, the squared Fubini–Study speed and the nearest-neighbor overlap in a finite register. Extract a bound on **the distribution of the actual Fourier readout**, with conventions for phase and sampling. Try to break any inference from a shortest curve in the wrong clock or from a scalar lift with extra phase.

* [Hörnedal and Sönnerborn, Eq. (41) and Appendix B on shortest length](https://arxiv.org/pdf/2305.12156#page=9), [published 2023](https://doi.org/10.1088/1402-4896/acf8a2), [Sönnerborn, Eq. (1)](https://arxiv.org/pdf/2506.10215#page=1), manuscript, and [tight implementations](https://doi.org/10.1103/PhysRevA.111.052430) establish the geometric bound and examples. Take the isoholonomic inequality as known. The variance floor for a distribution on consecutive integers is elementary.
* [Xu, Theorems 1–3](https://arxiv.org/pdf/2506.13266#page=3), [published](https://doi.org/10.1016/j.physleta.2025.131091), and [An Elementary Characterization of Bargmann Invariants, Theorems 1, 5 and 7](https://arxiv.org/pdf/2506.17132#page=3), [published version](https://doi.org/10.1103/hsnv-wpt3), cover the regular polygon for invariant roots, phase alignment and low-dimensional realizations. [29R](../LoopPhase/patch-proof.md) treats simultaneous recovery on a cycle. Seek explicit leakage and total variation estimates for the measured probabilities.
* [Makhlin and Mirlin, Eqs. (18)–(21) and applications](https://arxiv.org/pdf/cond-mat/0105414#page=3), [published 2001](https://doi.org/10.1103/PhysRevLett.87.276803), derive a harmonic cost for a **scattering projector**, minimum pump noise and examples of optimal binomial statistics under conformal time changes. The pure vector and single control register are different physical objects. Keep the filled channel as a separate comparison. Earlier [43P screen](phasebill-protocol.md). Public manuscripts and search index with incomplete citation chains. No priority inference.

## Fixed checks

1. Use cycles with a continuous phase fraction .30 and a controlled meter coherent over the whole cycle. Compare constant rate and a degree-one disk automorphism with real parameter .6. Separate the original lift and one with constant phase connection. Try a high harmonic, arbitrary scalar phase, a full turn and zero phase. Check all trials including negative and oversized shifts. Derive the dependence on time sampling.
2. For finite registers derive an operational bound with known neighbor overlaps and a stated calibration of controlled path phases. Test 3, 4, 5, 8 and larger path counts, a near-edge case and a held-out noncircular family. Use independent coherent path recombination versus geometric estimates. Test sharpness or record slack. Refine angle resolution and integration independently. Target $10^{-8}$ absolute error in resolved examples. Keep failed coarse grids.
3. Primary test compares the .30 uniform circle with the warped .6 circle in their original lifts. Use an eight-path discrete meter and the event outside the two target residues. Determine the required shots at .01 size and miss with total systematic probability bias below a tenth of the contrast. This is a test of the purported invariance of readings under retiming. Both models are conventional coherent waves. Include the effect of a wrong reference or mistaking a residue for a unique momentum.

## Queries

~~~text
1 site:arxiv.org isoholonomic inequality geometric phase shortest path pure states qubits Sönnerborn Aharonov Anandan
2 site:arxiv.org geometric phase length tight quantum speed limit cyclic evolution geometric phase minimal uncertainty Hörnedal Sönnerborn pure state
3 site:arxiv.org isoholonomic inequality stability near saturation small leakage holonomic gates geometric phase
4 site:arxiv.org circle Berry phase quantum metric lower bound integrated metric Zak phase localization Fourier Wannier tight bound
5 site:arxiv.org harmonic maps Berry phase Fourier series minimal energy Dirichlet expectation generator circle holonomy
6 site:arxiv.org fractional charge counting geometric phase quantum pump noise minimum charge per cycle optimal pump Bernoulli distribution Ivanov Levitov
7 site:arxiv.org moments integer random variables variance lower bound given mean floor fractional Bernoulli adjacent values
8 site:arxiv.org isoperimetric inequality complex projective space Berry phase Fourier proof horizontal lift shortest curve Hopf fibration
9 geometric phase quantum metric lower bounds length cyclic evolution saturation pure states isoholonomic inequality Fourier transforms
10 site:arxiv.org full counting statistics noise optimal quantum pump binomial geometric phase Makhlin Mirlin minimum noise sphere
11 site:arxiv.org Fourier Bohr frequency quantum clock variance bound geometric phase tight shortest length charge eigenstates
12 site:arxiv.org pump Makhlin Mirlin minimal noise fraction charge (1-g) binomial conformal
13 site:arxiv.org optimal quantum pump minimum noise charge FCS Bernoulli Blaschke scalar Ivanov Abanov fractional part lower bound
14 site:arxiv.org isoholonomic inequality Fourier proof holonomy geometric phase integer spectrum Sönnerborn Berry variance fourier
15 site:arxiv.org quantum metric lower bound Berry phase Wilson loop minimal quantum distance 2026 Wannier
16 site:arxiv.org Fubini study length geometric phase isoperimetric inequality 2026 mixed states geometric phase Uhlmann
17 site:arxiv.org Bargmann invariants boundary polygon nth roots circulant Gram matrix numerical range 2025 modulus bound phase
18 site:arxiv.org Bargmann invariant circulant Gram matrix region phase regular polygon 2026 boundary pure qubits phase modulus
19 site:arxiv.org geometric phase polygon overlap maximum visibility orthogonal states product fixed phase Gram cycle circulant optimal saturation robustness
~~~
