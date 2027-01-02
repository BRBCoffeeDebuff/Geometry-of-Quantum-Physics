# 69T · Can a signed right-angle fringe replace minimization?

31 December 2026 UTC · [Source 1698d985](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1698d985a3301435854ff5699b87c53a523009b8) · [Plan](../RESEARCH_PLAN.md)

## Target

On [69S's helicity sphere](slowbend.md), assume calibrated elliptical phase references for a circular input, equalized nonzero gain and access to coherent comparisons of the complete success response. First test rotationally covariant responses under an ordinary unitary SO(3) representation. Then drop symmetry by averaging uniformly oriented **ordered** orthogonal pairs with frames related by the short rotation. Ask whether the largest signed mean fringe forces the ordinary three-component ray, and how much mean squared response lies outside the electric dipole sector for an imperfect fringe. Challenge intensity-only readings and angular miscalibration. This seeks an operational replacement for an optimization rule.

## Prior work

* [Spin weighted random fields, Eqs. (26), (29)–(30)](https://arxiv.org/pdf/1904.09973#page=9), Tessore manuscript, publication status not verified (a search result for DOI 10.1090/tpms/1175 was a different paper), express the isotropic kernel by nonnegative angular powers and Wigner matrices. For arbitrary fixed responses one can apply this to randomly rotated copies. [Photon multipoles, Appendix A](https://arxiv.org/pdf/nucl-th/0512063#page=34), [Eur. Phys. J. A](https://doi.org/10.1140/epja/i2010-11024-y), provide physical background.
* The closest comparison is in image reconstruction. [Hadani and Singer, Theorems 3–4](https://arxiv.org/pdf/1104.1131#page=11), [Found. Comput. Math.](https://doi.org/10.1007/s10208-011-9095-3), identify the leading three-dimensional subspace of a transport operator averaged over spherical **caps**. [Fan, Gao and Zhao, Theorem 2 and discussion following Remark 2](https://arxiv.org/pdf/1906.01082#page=9), [Information and Inference](https://doi.org/10.1093/imaiai/iaab012), extend the integral formula to other spins. Our comparison fixes the separation at a right angle, uses the signed fringe of a receiver and asks for a sharp stability bound. Treat the diagonalization as known. [Haagerup and Schlichtkrull, Theorem 1.1](https://arxiv.org/pdf/1201.0495#page=1), [Ramanujan J.](https://doi.org/10.1007/s11139-013-9472-4), give general Jacobi bounds. Here check the special midpoint directly.
* Screened multipoles, homogeneous kernels, angular momentum matrix elements, class averaging, earlier and subsequent work via accessible papers and indexed records. No priority claim. Distinguish known representation theory from the value of an apparatus test.

## Tests before calculation

Compute the fixed-angle coefficient both from the symmetric-power polynomial and a direct exponential of the spin generator. Challenge with higher integer angular momentum, equal squared overlap with opposite sign, a sharp mixture, unequal gains, an anisotropic response and concentrated angular errors. Compare a random rotation average with harmonic weights or exact quadrature. Verify algebra to $10^{-9}$, orientation sampling and trial means to five standard errors. Seed 69020.

One primary null — at least 20% of mean squared normalized amplitude is outside the ordinary first angular sector. Equal sign-interference arms, .8 total efficiency, count missing signals as nonbright. Reject at 178,500 or more bright reports in 300,000 independently drawn orientations and launches. Allow .0015 absolute bias including calibration. Require the upper tail under the null and the lower tail for the ideal alternative with adverse bias below .001. State exactly what control of the angle and phase is required, and what a fixed grid could miss.

## Search log

~~~text
site:arxiv.org photon single helicity spherical harmonics angular momentum total j multipole decomposition helicity Wigner D photon states rotation matrix
site:arxiv.org spin weighted isotropic covariance kernels sphere spin one positive definite expansion Wigner d functions harmonic analysis homogeneous vector bundles random polarization
site:arxiv.org positive definite kernel spin sections sphere isotropic random field Wigner matrix coefficients covariance angular power spectrum spin needlets
site:arxiv.org helicity partial wave analysis Jacob Wick d11 bounds small angle one helicity expansion crossing amplitude Jacobi polynomial spin angular correlations
site:arxiv.org fixed angle bounds matrix elements Wigner d functions Jacobi polynomials inequalities max representation d11 pi/2
site:arxiv.org photon polarization distinguishability directions overlap d matrices helicity multipolar isotropic scattering spin 1 angular momentum amplitudes d_{11}
site:arxiv.org robust self testing spin representations "Wigner" interference angular momentum SO(3) optimal single angular separation massless particles 2026
site:arxiv.org 2026 helicity rotation-covariant quantum measurements angle response photon multipoles direction covariance distinguish spin weights
"Wigner" "π/2" d_{11} Jacobi at zero angular momentum interference amplitude explicit formula Legendre rotation Wigner small d
"spin" "covariance function" sphere "Wigner" diagonal isotropic spin positive definite theorem random fields Baldi Rossi matrix D
"one photon" "Wigner" "multipole states" expansion helicity j quantum angular momentum direction photon measurement
photon helicity "angular momentum" Wigner D covariance spin expansion multipole light scattering optical theorem scattering angle 2026
d^J_11(θ) Legendre polynomial P_J derivative partial wave expansion helicity 1 formula photon scattering
"direction" "helicity" optimal covariant coherent spin estimation fidelity opposite directions angular momentum spin 1 quantum reference frame
rotation group Gram matrix "self-testing" angular momentum spin measurements direction overlap rotation 90 degrees isotropic Hilbert space 2025
"rotation matrix elements" angular momentum half pi expressions special values Krawtchouk d(p/2) Jacobi DLMF Wigner d integer
site:arxiv.org "Wigner d" "π/2" rotation Jacobi combinatorial spin j Wigner d functions special rotations exact formula numerical
site:arxiv.org "spin-weighted" "covariance function" sphere 2026 aliasing power spectrum covariance angular Rossi isotropic spin
site:arxiv.org "Spin-bounded correlations" rotations boxes theorem rotation ambiguity maximal spin direction
site:arxiv.org spin bundle integral transform comparing tangent vectors by parallel transport circle fixed angle eigenvalues Singer Wu vector diffusion maps common lines SO(3)
site:arxiv.org "parallel transport" "eigenvalues" fixed angle sphere operator cryo-EM Hadani Singer synchronization invariant vector fields spherical mean
site:arxiv.org interaction "invariant" parallel transport operator SO(3) eigenvalues Legendre Jacobi polynomials local frame synchronization high frequencies cryo EM angular reconstitution
site:arxiv.org parallel transport circle Funk Radon transform spin fields sphere fixed distance eigenvalues tangent vector hemispherical transport first harmonic
site:arxiv.org spherical convolution "spin" eigenvalue fields Funk transform spin weighted Radon SO(3) operator great circles 2026
"parallel transport" "cryo" generalized localization operator Jacobi polynomial spectral gap unit tangent bundle references Singer 2025
Hadani Singer representation theoretic patterns multi frequency class averaging three dimensional cryo spectral gap arxiv
"Representation theoretic patterns" "parallel transport" Singer Hadani eigenvalues intrinsic classification cryo-EM arxiv
"Representation theoretic patterns" cryo electron microscopy 2026 local parallel transport operators eigenvalue special angles Wigner
"Monte Carlo" spin-weighted spherical harmonics expansion homogeneous random fields Boyle correlation functions journal DOI
"inequalities for Jacobi polynomials" Haagerup Schlichtkrull DOI
"Representation Theoretic Patterns in Multi-Frequency" DOI Gao eigenvalues operators mathematical imaging
"Representation of Homogeneous Spin-Weighted Random Fields on the Sphere" DOI Boyle 2019 journal
"spin-weighted" spherical harmonics field angular momentum "parallel transport" CMB multipole correlator right angle pi/2 power spectrum covariance
"representation theoretic patterns" "class averaging" extension 2026 finite orientation signs gap Wigner D
~~~
