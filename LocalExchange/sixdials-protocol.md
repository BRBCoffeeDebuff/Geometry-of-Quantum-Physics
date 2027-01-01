# 78E · How many possible positions of each optical dial suffice for the three-counter test?

1 January 2027 UTC · [Source d4554bf0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d4554bf05d0b86c9d418add4f6b9f8d263e5eed2) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Replace the Haar choice in [78D](dimonce.md) by a triangular three-port mixer with six independent random controls at finitely many values, with output phases irrelevant. Seek a worst-case bound on the change in the probabilities of events defined by the three flags. Include exact threshold ties, arbitrary precommitted action matrices and thresholds. Try counting switches along each control separately and comparing cumulative distributions. No source regularity. A nominal bit count without a tolerance on actual optics is insufficient.

## Closest work

* [Reck et al.](https://doi.org/10.1103/PhysRevLett.73.58), Phys. Rev. Lett. (1994), recursive optical decomposition, via [Russell et al.](https://doi.org/10.1088/1367-2630/aa60ed), New J. Phys. (2017), [Eqs. 20–23](https://arxiv.org/pdf/1506.06220#page=3). The triangular circuit, independent uniform phases and nonuniform reflectivities yielding continuous Haar measure are established. [Hardware error correction for programmable photonics](https://doi.org/10.1364/OPTICA.424052), Optica (2021), [Fig. 3 and reference 35](https://arxiv.org/pdf/2103.04993#page=5), follows this work and treats matrix error. Here the readout is discontinuous.
* [Wierichs et al.](https://doi.org/10.22331/q-2022-03-30-677), Quantum (2022), [Eqs. 1–3](https://arxiv.org/pdf/2107.12390#page=3), eigenvalue differences give the Fourier frequencies of a single gate expectation. The elementary root count is a consequence.
* [Blais, O'Donnell and Wimmer, author copy, Lemma 5.13 and proof](https://www.cs.cmu.edu/~odonnell/papers/product-dists.pdf#page=10), [published version](https://doi.org/10.1007/s10994-010-5179-6), Machine Learning (2010), already condition on all other coordinates to control discretization of functions of linear thresholds. Here count trigonometric crossings for a specified interferometer and allow errors in the individual control laws. [Random Quantum Circuits Beyond Moment Matching](https://arxiv.org/abs/2610.02135), preprint, abstract and §4, considers distributional approximation of an output for approximate designs. A single marginal does not specify the three flags.
* Searched optical synthesis, citing work on hardware errors, finite designs, quadrature and product-distribution threshold approximation. Open copies and search excerpts only. No priority claim for the method or the application.

## Registered comparison

Keep the 78D scheduled launches, allocation, photon, decision threshold and transmission bit unchanged. This is implementation analysis of the same decision, no new test. Try 14 independent fair bits per control with midpoint quantiles, reserve at most .0025 of the .005 wave budget for discretization and control calibration combined. Compare with 78D's ray error allowance. Require an explicit error bound allowing some nonzero calibration error or mark this choice insufficient.

Test the circuit by complex matrix propagation against direct coefficients, independent Gaussian QR projections with phases corrected, and a rank-one analytic marginal. Include diagonal, coherent complex and mixed inputs, a scalar equality, uneven thresholds, close ties, a shared setting error, a uniform angle error, and a single control tangency. Refine settings and sampling separately. Test arithmetic to $10^{-8}$ and flag Monte Carlo disagreements exceeding six individual standard errors plus any finite-grid allowance. Seed 78005. Treat other resolutions and deliberate errors as diagnostics.

## Search log

~~~text
site:arxiv.org Russell direct dialling Haar random optical circuits interferometers beamsplitters Reck triangular mesh phases
site:arxiv.org finite precision Haar random unitary optical quantum circuits discretization random angles sampling error thresholds event Haar total variation
site:arxiv.org Hurwitz Haar unitary matrix parametrize U(3) angular distribution matrix microinterferometer phase shifter Haar
site:arxiv.org optical mesh Haar controls finite bits precision fabrication rounding error unitary fidelities phase shifter resolution 2025
site:arxiv.org quantum unitary design threshold measurement anticoncentration discontinuous tests numerical shadow discrepancy finite rotations
site:arxiv.org approximate Haar measure sampling epsilon net random unitary threshold crossing coupling discrepancy projective space cap discrepancy designs approximate
Russell Chakhmakhchyan O'Brien Laing direct dialling Haar finite bits optical interferometer cited discretization photonic unitaries
site:arxiv.org 2026 compact random unitary sampling linear optical circuits Haar finite random bits photonic meshes Givens
site:arxiv.org citation Russell direct dialling Haar random circuits hardware fidelity errors calibration error correction photonic unitary matrix
site:arxiv.org discretization Haar measure quantum designs finite threshold geometric discrepancy projector caps unitary pseudorandomness
product quadrature tensor discontinuous indicator finitely many intervals sections bounded variation one dimensional discrepancy error midpoints integrals
discretization rounding product distributions events with bounded polynomial degree restricted line fooling polynomial threshold functions one coordinate at a time bounded independence
site:arxiv.org multidimensional integration indicator bounded variation along coordinate lines finite intervals discrepancy product grid quadrature
site:arxiv.org finite alphabet sampling Haar unitary via quantized angles trigonometric polynomial test quadrature threshold design spherical cap grid
site:arxiv.org quantum circuit Fourier dependence single parameter eigenvalue gaps trigonometric polynomial crossing parameter shift matrix probability
site:arxiv.org finite precision randomized optical measurement threshold events quadrature grid angle Haar unitary single photons
site:dl.acm.org product distributions odonnell learning functions k linear thresholds large concept classes 2007 discretization
site:aps.org Reck experimental realization any discrete unitary operator matrix optics 1994 doi
"Polynomial regression under arbitrary product distributions" Blais Wimmer doi conference 2009
"Polynomial regression under arbitrary product distributions" discretization lemma functions thresholds agnostic learning follow up halfspaces bounded independence product distributions
~~~
