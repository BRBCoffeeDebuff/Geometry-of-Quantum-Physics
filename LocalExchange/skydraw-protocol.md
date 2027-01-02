# 69U · Can randomly separated pairs measure the ordinary response directly?

31 December 2026 UTC · [Source 645bbe98](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/645bbe9893b43d9dc49c1f7446789148db79f2f3) · [Plan](../RESEARCH_PLAN.md)

## Goal

Keep the orientation-averaged coherent arms of [69T](rightsign.md). Compare a random separation drawn according to the overlap of two ordinary helicity states with the fixed right angle. Require a direct estimate of the fraction of mean squared response explained by the best fixed three-component linear fit. Test an elementary proof using only isotropy of the incident projectors. Include variable gain and count nonresponses. No upper angular index in the main statement.

## Closest results

* [Angular momentum projection, Eqs. (2)–(3)](https://arxiv.org/pdf/1808.05672#page=3), [J. Phys. G](https://doi.org/10.1088/1361-6471/aaee20), uses the matrix-element weighted group integral. [CMB polarization inversion, following Eqs. (13)–(14)](https://arxiv.org/pdf/astro-ph/0303414#page=3), [MNRAS](https://doi.org/10.1111/j.1365-2966.2004.07737.x), obtains power spectra by Wigner orthogonality. [Tessore, Eqs. (26), (29)–(30)](https://arxiv.org/pdf/1904.09973#page=9), manuscript, covers general spin. [69T's screen](rightsign-protocol.md) covers parallel transport operators in imaging. All projection formulas are prior work.
* Searched randomized measurement, symmetry projection, correlation functions, discrete direction sampling and coherent estimation through later citations and indexed texts. Assess whether a positive weighting of the pair distribution gives a single ordinary bright count, its sensitivity to unequal gains and calibration, and its actual statistical cost. No priority claim for importance sampling or an optical interpretation of an orthogonal projection.

## Comparison before running

Sample the first direction uniformly, the second with density $1+\cos\beta$ relative to uniform solid angle, where $\beta$ is their separation. Align by the minimal spatial rotation. Check directly against vector interferometry, independent spherical quadrature and harmonics through high order. Include varying phases, a one-dimensional dipole with isolated zeros, a nonuniform gain and a finite set of directions chosen to hide a defect. Hold out angular jitter, nonmatched frames and correlated selections. Algebra $10^{-9}$, seed 69021 and five standard errors for sampling.

Primary comparison as in 69T. No more than .8 of normalized squared response in the first angular sector. Mean gain .8 independently calibrated. Test for 3,200 or more bright reports in 5,000 independent trials. Nonbright includes all losses. Total absolute rate bias .0015. Require each error risk under the null and the ordinary alternative below .001. Report the same count for both methods if feasible and do not claim optimal sample size.

## Search log

~~~text
site:arxiv.org estimate angular power spectrum spin weighted field correlation function Wigner d integral cosmic microwave background CMB estimators inversion cosine beta
site:arxiv.org Monte Carlo randomized rotation autocorrelation matrix element estimate angular momentum projection power spin harmonic sampling Wigner D group projector
site:arxiv.org randomized measurements estimating symmetry sector weight projectors character Hadamard test angular momentum projection importance sampling group 2026
site:arxiv.org "angular momentum projection" Monte Carlo random Euler angles weights Wigner function norm overlap symmetry restoration integral
site:arxiv.org "importance sampling" Hadamard test linear combination unitaries randomized optimal weights l1 norm quantum expectation value estimators
site:arxiv.org correlation functions power spectrum spin weighted 2026 angular sampling CMB methods inverse estimates spherical angles PSF
randomized symmetry projection SU(2) angular momentum projector overlap averaging low cost sampled Euler angles quantum measurements Hadamard test Monte Carlo 2026
"spin" "power spectrum" random pairs angular distance sampling inverse correlation CMB Wigner d functions measurements Monte Carlo selection function 2025
"Schur orthogonality" "Monte Carlo" estimators compact group projection Hilbert space signature randomized symmetry angular momentum representation weights sampled quantum
"optimal" probability density random importance sampling kernel projection rank-one phase space interferometry spin Wigner d function Fourier l1 norm
"fringe visibility" estimate degree of coherence path overlap optical measurement detector coherent illumination angle correlations sky Green spectral decomposition 2026
~~~
