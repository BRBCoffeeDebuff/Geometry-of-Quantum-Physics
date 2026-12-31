# 70H · Does the largest possible change in time select the wave law of light?

31 December 2026 UTC · [Source e7e546e3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e7e546e30e023e6897ff2d8a25b3cb84eec874da) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Within [70G](roundwave.md), take the recovered spatial distribution of centered radial wave number R and the measured Fourier support of all squared matches. Impose a known finite upper speed c on **beat patterns**, $|\Delta\omega|\le c|\Delta k|$ throughout that support. This is a physical hypothesis, not a synonym for causality. Ask whether maximizing the ray angle at a single short delay forces $\omega=b\pm cR$ on all occupied radii. Seek a stable bound on rms distance from an affine law using only a short-delay intensity discrepancy, fixed radial law and this support constraint. Try to disprove by folding the spectrum, reversing sign, including zero bandwidth, removing isotropy, or waiting too long.

## Closest results

* [Andrews, Eqs. (5)–(7)](https://arxiv.org/pdf/0705.1823#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.75.062112), expresses survival probability as the cosine transform of frequency differences. Standard speed limits often bound evolution for a given energy spread. The present comparison fixes a radial spatial law and a joint constraint on differences, without assuming energy has been measured. Variance contraction for Lipschitz maps is standard, e.g. [Lemma A.3, arXiv version](https://arxiv.org/pdf/2312.13130#page=26).
* [Arias-Castro et al., Theorem 1 and § on classical scaling](https://arxiv.org/pdf/1810.09569#page=3), arXiv version, relate errors of Gram matrices and alignments. Try double centering for the scalar stability question. [Space-time wave packets, abstract](https://arxiv.org/abs/2201.08297), review preprint, discusses engineered correlations. [Dispersion relations alone cannot guarantee causality, abstract](https://arxiv.org/pdf/2307.05987), [PRL](https://doi.org/10.1103/PhysRevLett.132.162301), warns against interpreting a dispersion constraint as a signal front. [26B](../Fields/light.md) uses Maxwell modes with the dispersion already supplied.
* Checked literature on spectral support, isotropic correlations, variance, shape reconstruction, optical velocities, earlier and subsequent speed limits, through accessible full papers and abstracts. Claim no priority. Compare the simplest conventional free-wave plane-wave solution and allow classical as well as quantum amplitudes.

## Before calculation

Independent reference test in a programmable matched-filter analogue. Three isotropic shells of radii 1,2,3 in inverse length units, calibrated weights .25,.50,.25, c one length per time unit. Delay $\pi/4$ in time units. Test the extremal law versus frequencies 1,2,2. Joint gain .8 and total absolute per-launch bias .006. Reject extremality at 1,040 or more matches in 1,600 independent launches retaining every miss. Require each directional risk below .001. Calibrate shells independently of the held-out delay. Other variants diagnostic.

Compute directly by time evolution, compare the double integral and a projected radial wave synthesized by angular quadrature, validate the stability inequality with randomized discrete and continuous spectra. Refine radial and angular sampling. Test wrong-time aliasing and directionally biased input. Seed 70008, deterministic error $10^{-9}$ for algebra and refined integrals, five standard errors for sampling.

## Search log

~~~text
site:arxiv.org dispersion relation isotropic light cone difference spectrum support spacelike joint energy momentum differences group velocity bound photon linear wave
site:arxiv.org "dispersion" "spacelike" momentum differences Lipschitz energy momentum spectrum mass shell speed of light group velocity support subluminal
site:arxiv.org particle energy dispersion subadditivity Lipschitz light cone energy momentum spectrum massless upper bound Cherenkov wave velocity secant Lipschitz
site:arxiv.org temporal coherence time frequency variance quantum speed limit dispersion massless wave speed position overlap detector angular aperture radial momentum spread
"variance" equality "Lipschitz" 1-Lipschitz function of random variable isometry concentration variance contraction extremizer real line
site:arxiv.org "wave" "dispersion relation" power spectral density spatial temporal autocorrelation intensity correlations reconstruct velocity dynamic light scattering phase retrieval
site:arxiv.org photon dispersion reconstruction band-limited autocorrelation power spectrum angular isotropy structure function dispersion relation Bessel velocity light pulse temporal spatial coherence
site:arxiv.org non-dispersive wave coherence angular spectrum transverse spatial frequency variance spectral width pulse group velocity space time wave packets speed
site:arxiv.org derive "speed of light" quantum speed limit massless wave relativistic energy fluctuations geometric time dispersion free wave angular spatial rotation
"spatial coherence" "temporal coherence" dispersion group velocity speed of light isotropic wave autocorrelation intensity matched filtering inverse problem Fourier spectroscopy
site:arxiv.org spectral support two point function energy momentum differences spacelike support mass shell Minkowski massless condition correlation wavelength dispersion inverse
site:arxiv.org group velocity causal structure dispersion relations causality counterexamples superluminal front velocity phase group velocity photons 2026
comonotone random variables covariance lower bound "variance" "range" Cov(X,Y) Var(X)Var(Y) Gruss reverse Chebyshev monotone same variable sharp
"covariance" "comonotone" "lower bound" product of variances reverse Cauchy Schwarz inequality positively correlated monotonic functions diameter
site:arxiv.org lower covariance bound comonotonic monotone functions Chebyshev reverse inequality Cuadras Hoeffding representation variance product
"variance of Lipschitz functions" "Lemma" variance contraction one dimensional equality extremal Poincare Lipschitz bound iid difference random variable
site:arxiv.org Mandelstam Tamm quantum speed limit survival probability bound orthogonal variance cosine unitary evolution energy gap Fleming endpoint
site:arxiv.org "speed limit" "survival probability" cosine variance spectral width generalized quantum overlap time energy lower bound equal states dynamics
site:arxiv.org dispersion "velocity" "causality" relativistic theories group velocity bounds stable modes real dispersion relation Gavassino positivity
site:arxiv.org physical wave packet dispersion relation energy momentum shell velocity determines implicit support light cone wave equation scalar massless frequency magnitude speed light linear dispersion
"dispersion relation" angular frequency radial spectral density "coherence" diffraction field "intensity" interferometry group velocity bound angular averaging light
site:arxiv.org random massless scalar wave spherical mean coherence function dispersion correlation time spatial wave number spectrum power omega support space-time direction
site:arxiv.org quantitative stability isometry real line Lipschitz variance deficit distance distortion metric measure rigidity Poincare covariance Wasserstein
site:arxiv.org perturbation bounds procrustes analysis classical scaling Arias-Castro Javanmard Pelletier squared distances matrices continuum stability orthogonal approximation
site:arxiv.org procrustes perturbation bounds square root gram distance factorization Schatten distance shape analysis Bures stability reconstruct coordinates
site:arxiv.org wave propagation speed bound group velocity "dispersion" causal real velocity Brillouin work light pulses Gavassino
site:arxiv.org "dispersion" time domain coherent random wave field isotropic van Cittert Zernike theorem intensity correlation mass shell support Lorentz spreading speed limit
~~~
