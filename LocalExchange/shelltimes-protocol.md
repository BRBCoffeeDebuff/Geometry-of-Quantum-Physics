# 70K · Can finitely many delays replace an infinite boundary scan?

31 December 2026 UTC · [Source 0dc28627](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0dc286273cc254b88bce7468fb4234f61f7d7589) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Take [70J](fronttrace.md) with known finitely many distinct positive radial scales X but unknown temporal frequencies, including arbitrary splitting within a shell. Test whether a finite set of nonnegative delays chosen from the radial scales gives a sharp extremum with the same equality set. Try an average at differences of independent random times, Bessel's inequality and an incommensurate offset. Challenge it by coincidences, temporal aliases and timing errors. Treat exact uniqueness separately from uniform stability.

## Screen

* [Boixo, Knill and Somma, QIC 9 (2009), §2.3 example 1, Eq. (7) and following paragraph on p. 839](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=901135#page=6) explicitly cancel any finite list of known nonzero gaps using sums of independent two-point delays. Credit this construction. They simulate dephasing at given temporal gaps. In this inverse test only spatial radii are supplied. Unknown frequencies need not lie on a grid.
* Orthogonal exponentials for convolutions are standard, e.g. [Lemma 3.3](https://arxiv.org/pdf/1603.07656#page=7), [JFA](https://doi.org/10.1016/j.jfa.2016.10.011), as is Bessel's inequality. Reviewed Fourier frames, spectral measures, subsequent random convolutions, phase randomization, optical and inverse wave problems. [70J](fronttrace-protocol.md) covers infinite averages. No equivalent finite boundary comparison located in available texts, abstracts and citation trails. No priority claim.

## Before calculation

For the same three shells and weights as 70J take an auxiliary time uniform on $0,v,2v,3v$ plus an independent fair offset either zero or $v/\sqrt2$, where $v=\pi/4$. Draw the absolute difference of two auxiliary times reweighted by its square. At that delay measure K on $r=ct$, c one. Compare frequencies 1,2,3 and 1,4,1. With gain .8 and absolute rate bias .0006 reject the straight law below 72 matches in 3,000 independent launches. Require false alarm and miss probabilities each below .001 for this one test. Verify angular isotropy, prepared shell weights, delays, loss and dark response independently. Retain missed launches.

Compare direct spherical quadrature with a finite Fourier sum and sampled delays. Challenge arbitrary radii and spectra, a dropped offset, unbounded high frequencies and clock rounding. Refine angle resolution and Monte Carlo size separately. Seed 70011, exact checks $10^{-9}$, sampling checks five standard errors. Other comparisons diagnostic.

## Search log

~~~text
site:arxiv.org Bessel inequality orthogonal exponential frequencies characteristic function spectral measures sum squares orthonormal sets Jorgensen Pedersen
site:arxiv.org prescribed zeros Fourier transforms probability measures convolution compact support finite orthogonal exponentials spectral sets zeros
site:arxiv.org "orthogonal exponentials" prescribed frequencies convolution discrete probability measure construction finite spectrum Fourier measures
site:arxiv.org "time averaging" arbitrary eigenvalues perfect dephasing exact finite time randomization quantum evolution Boixo Knill
site:arxiv.org "randomization" "eigenpath" exact finite time dephasing uniform convolutions minimum evolution time
"finite time" "dispersion relation" orthogonal spherical waves frequencies window intensity spectral shell reconstruction inverse light cone null field
"finite time" wave dispersion spherical wavefront interference "Bessel inequality" spectrum linear equality speed coherence frequency support
site:arxiv.org time-limited spectral leakage Ingham inequality frequency selectivity positive definite weights finite time spectral concentration
site:arxiv.org Jorgensen Pedersen orthogonal "Bessel" "if and only if" Hadamard Fourier probability measure orthogonal sets Q function
site:arxiv.org Boixo "Eigenpath traversal by phase randomization" random time distribution exact characteristic functions minimum time
site:arxiv.org "zeros" finite sum convolution characteristic function orthogonal exponentials spectral measures zeros admissible pairs 2025
site:arxiv.org "randomization" "dephasing" phase randomization eigenstate projection adiabatic 2026
"Jorgensen-Pedersen" "Lemma" "orthonormal" Fourier transform Q spectral measure orthogonal inequality if and only if Bessel
"sinc" "squared" "integer" maximum sum of sinc squared translates Bessel identity interpolation
"Eigenpath traversal by phase randomization" Boixo 2009 arxiv
"Spectrality of Infinite Convolutions" Jorgensen Pedersen criterion Theorem Fourier spectral orthonormal exponentials
site:arxiv.org "Jorgensen" "Pedersen" spectral Bessel "orthogonal set" measure Fourier sum squared spectrality criterion
~~~
