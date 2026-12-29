# 33T · Does one unique lowest state work for a translating pulse?

29 December 2026 UTC · [Source 605763c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/605763c1f488e3c01e31323be91e30a6fd41304d)

**Claim to break.** Replace the plane and its rotation in [33S](ground.md) by the real time history $x\in L^2(\mathbb R)$ and $R_tx(s)=x(s+t)$. Keep pure rays, common-offset probabilities, continuity and a unique ground of the nonnegative advancing generator. Do all the probabilities still have quadratic log cost? If possible preserve injectivity, finite mean energy for smooth pulses, and the calibrated weak response along every direction. Check whether a nonlinear example has stronger differentiability or fails to be uniformly linear near silence.

## Earlier results

* Fageot, Unser and Ward, [On the Besov regularity of periodic Lévy noises](https://www.sciencedirect.com/science/article/pii/S1063520315000962), [§4.2 Eq. 41](https://arxiv.org/pdf/1506.05740#page=16) gives the characteristic functional for compound Poisson noise on a torus. The symmetric two-jump case gives a cosine exponent. The real-line form is covered by Fageot and Humeau, [Stochastic Processes and their Applications 135, 75–102 (2021)](https://www.sciencedirect.com/science/article/pii/S0304414921000132), [Def. 2.3 and preceding Lévy–Khintchine decomposition](https://arxiv.org/pdf/1708.02500#page=4). Adding a Gaussian part is standard. The probability kernel alone is old.
* [33Q](rigid-proof.md) gives the advancing positive-frequency coherent geometry for linear labels and [33S](ground-protocol.md) reviews the extra Weyl law in Weinless' theorem. Test a nonlinear pointwise embedding followed by a positive-frequency construction. The issue is the pure-ray realization and uniqueness of its energy minimum under **physical time translations**.
* Screened characteristic functionals, ground representations, nonlinear embeddings, periodic and full-line cases and follow-up indexed work. Selected text and abstracts, incomplete citation coverage. No originality claim.

## Fixed challenge and falsifiers

Try pointwise linear and circular coordinates with candidate cost density $d^2/2+(1-\cos\pi d)/\pi^2$ in fixed units of time and amplitude. Use a unit tent $b(s)=(1-|s|)_+$ against silence at amplitudes 1 and 2. Compare $p(0,2b)$ with $p(0,b)^4$ using [33S](ground.md)'s signed swap design, per aggregate mean bias .005, risk .01. Other amplitudes .5 and 3, a common offset and pulse compression are descriptive. Test the translation of the coherent kernel and its clock sign and separately show a finite-period failure where a zero frequency survives.

Use independent analytic integrals, direct numerical quadrature and discrete Fourier projection. Separate mesh, box length, high frequencies, stationarity and normalization. Target $10^{-8}$ on smooth quadrature and check convergence on the time grid explicitly. Keep the measured contrast separate from spectral diagnostics. Compare conventional coherent input, classical wave response and the nonlinear quantum preparation. If the claim fails, identify a minimal extra physical condition to investigate next.

## Search ledger

~~~text
n7354  translation invariant kernel L2 functions cosine characteristic functional generalized Poisson white noise Schoenberg negative type metric Hilbert space
n7355  positive energy ground state representations coherent Fock space nonlinear embedding function space translation covariant amplitude nonlinear map vacuum coherent states CCR
n7356  continuous tensor product coherent states Fock space logarithm of overlap characteristic functionals Poisson process exponential vectors time translation ground state
n7357  stationary infinitely divisible generalized random processes L2 characteristic functional symmetric Poisson cosine Minlos Levy white noise
n7358  covariant transition probabilities invariant displacement nonlinear translations pulse coherent fields chirality positive generator Fock positive frequencies Hilbert transform
n7359  site:arxiv.org symmetric compound Poisson white noise characteristic functional cos continuous Schwartz tempered distribution Levy exponent Fageot
n7360  site:arxiv.org positive energy ground states coherent displacement Heisenberg chiral boson Fock translation unique vacuum current algebra U(1) Fock
n7361  site:arxiv.org nonlinear Nemytskii Lipschitz operators L2 norm preserving sine cosine embedding shift invariant kernels random Fourier features Schoenberg
n7362  site:arxiv.org generalized white noise characteristic functional Lévy exponent Fageot extension Lp compound Poisson moments recent 2024
n7363  site:arxiv.org fractional Sobolev energy nonlinear ripples Lipschitz composition H 1/2 circle distance lifts sine cosine Bourgain Brezis Mironescu
n7364  Fageot Unser Besov regularity periodic Levy noises journal doi equation compound Poisson
n7365  The Domain of Definition of the Lévy White Noise Fageot Humeau published 2021 bibliographic article general theory linear processes
~~~
