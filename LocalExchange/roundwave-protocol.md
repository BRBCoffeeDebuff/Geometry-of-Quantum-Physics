# 70G · Does an isotropic match require a spherically symmetric wave spectrum?

31 December 2026 UTC · [Source 808d661d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/808d661de9ada3f928c52476e284df16b288bf95) · [Plan](../RESEARCH_PLAN.md)

## Question

Use the compact joint frequency law from [70F](bandtime.md) for spatial coordinates and a time coordinate. Assume the squared match is invariant under simultaneous rotations of the spatial displacement, for every time delay. Can the underlying distribution of wave vector and temporal frequency be chosen invariant about a single spatial center, including at each frequency? Can the radial marginal be recovered? Compare the spatial slice alone and remove compact support.

## Screen

* [Lawton, JOSA 71, pp. 1519–1522](https://doi.org/10.1364/JOSA.71.001519), abstract only, gives a representation theorem for band-limited functions of several variables with radial modulus. [Ehm, Gneiting and Richards, Theorem 3.1(b,c)](https://doi.org/10.1090/S0002-9947-04-03502-0), Trans. AMS, explicitly establish radiality up to translation for real Boas–Kac roots in dimension at least two. Read the theorem through indexed full-text excerpts. Their assumptions include a compactly supported radial autocorrelation function and function roots with support constraints. Treat spatial radiality as established prior art. Seek the application to a positive joint measure (possibly a singular measure) with only a spatial subgroup rotating.
* [Hadamard and zero flipping](bandtime-protocol.md) are standard. Use one-dimensional projections and continuity of rotations. The odd part of a jump law in the classical compound Poisson characteristic exponent affects phase without changing the real part. Treat this as known probability theory and construct an explicit optical counterexample. [70B](cloudloop.md) already shows how an oscillator can hide orientation on a sphere with a different geometry.
* Checked original, earlier and later literature on covariograms, convolution roots, complex phase retrieval, stochastic symmetrization, isotropic wave fields and correlations. Excerpts where full papers were not accessible. No priority claim.

## Checks before calculation

Compare direct angular quadrature, spherical Bessel formulas, the equal-time analytic square root and independent joint samples. Shift all wave vectors by a carrier. Couple time frequency to the north/south sign to hide anisotropy at zero delay only. Remove compact support using a Poisson number of independent unit wave vectors with density proportional to $1+n_x$ on the sphere, mean number .5. Check a finite cutoff and a symmetric control. Seed 70007, deterministic tolerance $10^{-9}$ for refined quadrature, five standard errors for samples.

Primary directional test — compare oriented triples at positions $0,2.5 e,5e$ for e along x or minus x, equal times. Randomize orientation and reverse the imaginary cycle sign for minus x. Calibrated joint efficiency .8, replace absences by unbiased signs, absolute mean bias at most .005. Reject zero mean sign at 6,240 positives in 12,000 independent triples. Require both risks below .001 against the asymmetric Poisson example. All other comparisons diagnostic.

## Search log

~~~text
"isotropic" "characteristic function" modulus spherically symmetric distribution of difference independent copies symmetric up to shift rotationally symmetric random vectors
"radial" "autocorrelation" radial compact support implies radial up to translation phase retrieval rotation invariant Fourier magnitude entire function covariogram
"isotropic covariogram" is disk ball autocorrelation implies radial function rotation Fourier magnitude convex bodies Matheron nonconvex distributions
"radial modulus" Fourier transform compact support "radial" translations phase retrieval Paley Wiener rotations
"radial" Fourier phase retrieval "zero flipping" entire functions compactly supported multidimensional rotational symmetry autocorrelation uniqueness
"spherical" "characteristic function" spherical symmetry X-Y independent identically distributed spherically symmetric difference modulus Cramer Marcinkiewicz
site:arxiv.org compactly supported distribution radial autocorrelation spherical Fourier magnitude phase retrieval rotational symmetries
site:arxiv.org uniqueness positive compactly supported Fourier phase retrieval magnitude multivariate entire functions nonuniqueness factorization Bruck Sodin Walther rotationally
site:arxiv.org isotropic scattering function radial symmetry intensity same under all rotations detector phase reconstruction rotational degeneracy translation power spectrum real density Patterson
site:arxiv.org dynamic structure factor rotational invariant power spectrum time space scattering radial symmetry dispersion infer support isotropic phase retrieval
"Bargmann" geometric phase isotropic stationary wave translation invariant rotation difference spectrum characteristic compact support positive measure symmetry autocorrelation
site:arxiv.org characteristic function absolute value radial elliptically symmetric random variables symmetrization independent copies isotropy shifts
site:arxiv.org wave field isotropic autocorrelation cross-spectral density angular spectrum spherical Bessel coherence intensity interferometry van Cittert Zernike phase retrieval radial
"Uniqueness results for the phase-retrieval problem for radial functions" non radial other solutions radial shift theorem Fourier
"convolution roots of radial positive definite" compactly supported radial non-radial convolution roots Gneiting Ehm Rudin uniqueness
"radial" "autocorrelation" convolution square roots necessarily radial compact support Ehm Gneiting Richards rotational invariance Bessel
"radial" "phase retrieval" Paley Wiener radial Fourier modulus function compact support translations factorization uniqueness non-radial roots
"radial" time limited functions "specified autocorrelation" phase factor translations convolution roots compact support nonradial
"phase retrieval" "radial functions" Fourier modulus zero flipping root continuity ambiguity equal radial symmetry 2026
"modulus" "radial" Fourier transform of compactly supported distribution then radial up to translation Hermitian symmetric real
site:arxiv.org covariogram equal radial distribution autocorrelation compact positive measures convolution root rotationally symmetric non-radial
"symmetrization" "spherically symmetric" measure determining probability autocorrelation Norvidas recovery radial compact support symmetry theorem
"О восстановлении меры по ее симметризации" радиально теорема симметричная мера сферически
"convolution roots of radial" "necessarily" radial positive definite Boas Kac any real root translation theorem 4.1 doi
"Uniqueness results for the phase-retrieval problem for radial functions" doi JOSA 1981 abstract real even radial
"isotropic" "symmetrization" "Lévy measure" skew angular symmetric isotropic real part rotationally invariant characteristic function odd component alpha-stable processes compound Poisson
site:arxiv.org Levy measure symmetric part real exponent imaginary asymmetric jump spherical harmonics isotropic angular stable skew distribution spectral
site:arxiv.org Fourier phase retrieval infinitely divisible characteristic function difference compound Poisson probability distributions same autocorrelation asymmetry characteristic magnitude
"convolution roots" "radial positive definite" invariance subgroup "translation" compactly supported distributions generalization rotation factorization Cramer-Wold theorem 2026
~~~
