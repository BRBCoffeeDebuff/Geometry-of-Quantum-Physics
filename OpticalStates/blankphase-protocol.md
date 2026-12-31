# 56C · What must an optical device spend to reveal a common turn?

31 December 2026 UTC · [Source d862aca](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d862acaf4b4123b7b5cea042724e2c7a8ea59471) · [Plan](../RESEARCH_PLAN.md)

## Question and fixed comparisons

Take a lossless real canonical linear map on finitely many rotating pairs in equal-frequency action units. Allow active pumping and extra blank inputs, require complete readings of the outgoing modes in whole pairs. For the same unit input launched with phases zero and a quarter-cycle apart, compare the **normalized** outgoing power lists. Does unequal routing imply a sharp lower bound on the mean total outgoing action relative to the input? In the corresponding ordinary bosonic Gaussian unitary, what minimum total blank photon number is compatible with the two lists? Keep power and individual counts distinct. Test whether two output distributions suffice even when no output phases are recorded.

## Prior results

* [Arvind et al., Eqs. (2.14–15)](https://arxiv.org/pdf/quant-ph/9412011#page=9) ([PRA](https://doi.org/10.1103/PhysRevA.52.1609)) identify passive canonical optics with the unitary subgroup. [Note 07](../LocalPhase/README.md) supplies the classical phase for a free light mode. [55X](twotimes.md) uses a different route through measured partners. Preserve the standard passive result as prior.
* [Braunstein, Bloch–Messiah theorem, Eqs. (5–7)](https://arxiv.org/pdf/quant-ph/9904002#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.71.055801)) gives ordinary linear bosonic transformation and passive and squeezing factors. [Phase-sensitive amplifier noise figures, Eqs. (6–8)](https://arxiv.org/pdf/2012.09031#page=3) ([Journal of Optics](https://doi.org/10.1088/2040-8986/abd3e8)) concern mean photons and fluctuations. [Stimulated emission tomography, p. 1](https://arxiv.org/pdf/1412.4134) uses a seed to probe a pair source.
* [Eisert et al., Theorem 1 and Corollary 1, Eqs. (8–10)](https://arxiv.org/pdf/quant-ph/0703225#page=4) ([published](https://doi.org/10.1007/s00220-008-0442-4)) bound symplectic diagonal entries by marginal compatibility. In particular one pure-state marginal's excess over vacuum cannot exceed the combined excess of the others. [Botero and Reznik, Theorem 1](https://arxiv.org/pdf/quant-ph/0209026#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.67.052311)) give the corresponding mode pairing. Treat that compensation as prior. [Fuchs and Caves, §I](https://arxiv.org/pdf/quant-ph/9604001) discuss the Bhattacharyya overlap of measurement statistics. Use its elementary Cauchy bound in a classical amplitude space.

These results cover much of the proposed argument. Check what remains when optimizing over all unrecorded output phases, gains and canonical completions with just two normalized profiles. The search is limited to public indexes and available full text. No priority claim.

## Controls before calculation

For a classical wave, record absolute total gains and the profiles. For a coherent probe with a fixed undepleted pump in quantum optics, record the change of mean photons relative to blanks at every exit. Normalize those changes. Separately sum blank photons. Do not postselect responding sites. Use actual power only at equal frequencies. Work from a Hamiltonian simulation independent of the proposed optimum, direct real canonical checks, and an independent calculation of the vacuum cost. Compare an exactly passive mixer, a two-path contrast, held-out multiport profiles, and an apparent violation due to missed modes or noncanonical evolution. Use deterministic tolerance $10^{-8}$. Separate the cost forced by changing the overall gain from that forced by changing relative routing. Include a precision target.

## Queries

~~~text
1 symplectic completion two columns minimum Frobenius norm real symplectic matrix symplectic inverse dilation singular values Kahler angle Gaussian noise
2 site:arxiv.org symplectic Stiefel matrix minimum Frobenius norm symplectic completion extend partial symplectic frame two columns squeezing
3 site:arxiv.org pure Gaussian states entanglement two mode normal form minimum number photons global gaussian purity symplectic eigenvalue reduced complementary mode
4 site:arxiv.org optical phase conjugation cost phase sensitive amplifier vacuum spontaneous classical phase dependence Gaussian Bogoliubov gain photon noise
5 site:arxiv.org Gaussian unitaries energy cost squeezing minimum photon number vacuum for quadrature transformation phase sensitive amplifier
6 classical phase dependent output power symplectic transformation Gaussian optics fidelity Bhattacharyya coefficient photon number spontaneous emission vacuum lower bound
7 site:arxiv.org real symplectic orthogonal group U(n) optical systems passive quantum optics Simon Mukunda two mode squeezing
8 site:arxiv.org gaussian quantum optics photon number lower bound trace symplectic eigenvalues minimum photons Williamson Bogoliubov
9 site:arxiv.org Gaussian marginal problem pure Gaussian states symplectic eigenvalues inequalities local mixedness Eisert Tyc theorem
10 site:arxiv.org modewise decomposition pure gaussian Botero Reznik Theorem one mode squeezed state pairs
11 site:arxiv.org Gaussian unitary channel Bogoliubov unitary matrices UV creation vacuum photon number trace VV polar passive classical gains Bloch Messiah
12 site:arxiv.org "symplectic" "trace minimization" symplectic eigenvalue trace lower bound inequality theorem 2025
13 site:arxiv.org phase sensitive amplification vacuum spontaneous emission power phase-dependent amplitude signal noise figure phase sensitive four wave mixing Caves
14 "minimum" "vacuum noise" phase conjugation input phase sensitivity Gaussian channel fidelity phase sensitive output power gain constraints
15 site:arxiv.org minimum energy "phase sensitive" squeezing multimode output relative intensities quadrature classical energy coherent light vacuum noise
16 site:arxiv.org classical fidelity measurement Bhattacharyya distribution pure state overlap Fuchs Caves theorem
17 site:arxiv.org Gaussian unitary resource theory squeezing cost Bogoliubov active minimum symplectic trace energy gaussian pure state 2026
18 site:arxiv.org Fuchs Caves mathematical techniques studying quantum information Bhattacharyya coefficient minimum fidelity measurement quantum 1996
19 site:arxiv.org coherent probes stimulated emission spontaneous emission tomography squeezing optical phase difference experiment number photons nonlinear optics stimulated emission
20 "phase sensitive" "two-mode" amplifier "spontaneous" phase dependence total output power coherent seeds minimum quantum noise quadrature
21 site:arxiv.org power gain spontaneous photon number multi-mode parametric amplifiers number photons output quadrature gains quantum limit Caves vacuum input
22 site:arxiv.org vacuum photon production Hilbert Schmidt norm Bogoliubov coefficient trace number expectation squeezing multimode parametric creation
~~~
