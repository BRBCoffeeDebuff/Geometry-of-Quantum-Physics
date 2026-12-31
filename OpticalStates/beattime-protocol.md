# 56B · Can a spread of reading times hide a common phase and keep relative interference?

31 December 2026 UTC · [Source 885d6ea](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/885d6ea71adceec1bbbaa2bcf72b947004e5d42b) · [Plan](../RESEARCH_PLAN.md)

## Claim to attack

Take two real rotating pairs at angular frequencies $k\omega,(k+1)\omega$, integer $k\ge1$. Resolve instantaneous squared real projections, then average readings with one fixed nonnegative causal timing distribution of finite span. Can that alone remove every signature of a simultaneous rotation of both pairs while retaining interference at $\omega$? Which instrument would distinguish a geometric phase convention from limited timing? Measure required span and retained beat amplitude. Try first the octave $k=1$, then adjacent high lines. Check also a continuous frequency band. A common time translation and a common angle are different transformations.

## Nearest work

* Ordinary cycle averaging appears e.g. in [Eq. (1), §2.1.1](https://arxiv.org/pdf/1502.07316#page=3) ([published](https://doi.org/10.1016/j.jlumin.2015.03.020)). [Jirauschek et al., p. 5](https://arxiv.org/pdf/1106.3501#page=5) ([JOSA B](https://doi.org/10.1364/JOSAB.22.002065)) distinguish carrier-envelope phase response and the rotating wave approximation in two-level inversion. That matter dynamics does not reduce generally to sampling a squared field. [Marvian and Spekkens, Proposition 1](https://arxiv.org/pdf/1312.0680#page=6) ([PRA](https://doi.org/10.1103/PhysRevA.90.062110)) restrict which symmetry modes a covariant operation can generate. Here there is one scalar time distribution and a specific test of attenuation of an existing mode.
* [Kozma and Oravecz, Theorem 2](https://arxiv.org/pdf/math/0601021#page=2) ([Real Analysis Exchange](https://doi.org/10.14321/realanalexch.28.2.0447)) give the supremum $(K+1)/(2N+K)$ for a zero-free interval in cycles for a real polynomial with frequencies $\pm[N,N+K]$. By convex separation this is already the shortest interval carrying a probability measure annihilating the same consecutive frequencies. Count duration for exact consecutive nulls as prior. [Cantor et al., Theorem 2.2](https://arxiv.org/pdf/2503.19729#page=5) ([published](https://doi.org/10.1007/s40879-025-00870-5)) follow the general gap theorem.
* [Yang and Xie, Theorems 1 and 2](https://arxiv.org/pdf/1605.02431) ([Signal Processing](https://www.sciencedirect.com/science/article/pii/S0165168417302700)) characterize positive Fourier moments on a circle or interval via Toeplitz positivity, including uniqueness in the singular case. [§2.4 after (20)](https://arxiv.org/pdf/1906.01881#page=10) ([published](https://doi.org/10.1007/s11005-020-01263-3)) gives the classical tridiagonal eigenvalues. Treat the octave extremum from standard matrix positivity as a specialization. Search also covered harmonic rejection, positive filters, extremal first coefficients and optical heterodyne. Remaining comparison concerns the joint time and interference costs of this proposed explanation of phase blindness, including finite leakage. Publicly indexed material only. No priority claim.

## Before calculation

Fix total input power, mode frequencies, real analyzer, time kernel independent of the input and instrument settings, and a separate timing reference. Compare a classical sampled real field to an ideal complex intensity measurement with the *same* timing kernel, and to a reader already insensitive to the common angle. Keep gains calibrated at zero delay. Estimate individual Fourier components by phase scans, including empty outputs. No claim that a standard photon counter implements instantaneous real projections.

Check analytic inequalities by direct real wave averages, frequency moments, and grid linear programs independent of the proposed maximizing law. Resolve the octave at multiple grid spacings. Try a narrow adjacent pair, rectangular integration, small residual response at the unwanted frequencies, and a broken assumption such as signed filtering or an already invariant reader. Use $10^{-8}$ for deterministic identities and $10^{-6}$ for resolved optimization checks. Include a finite precision rejection criterion with independent timing and amplitude calibrations.

## Queries

~~~text
1 Caratheodory Fejer extremal problem first Fourier moment zero consecutive moments positive definite sequence trigonometric polynomial circle maximum
2 site:arxiv.org Kolountzakis Revesz Caratheodory Fejer positive definite problem pointwise extremum finite interval
3 site:arxiv.org Kozma Oravecz longest interval trigonometric polynomial consecutive frequencies positive zero gap
4 site:arxiv.org shortest interval Fourier transform vanishing frequencies positive measure zero spacing trigonometric moment problem Toeplitz bound
5 site:arxiv.org photodetection time averaged square law detector sum frequencies difference frequency beat rotating wave finite detector response phase sensitive
6 finite integration time photodetection square law sum difference frequencies optical beat heterodyne response function sum frequency
7 site:arxiv.org absence time reference U(1) twirling phase coherences two frequencies time translation covariant operations
8 site:arxiv.org optical phase common phase carrier envelope pulse intensity subcycle detector homodyne time averaging rotating wave approximation
9 "Kozma" "Oravecz" gaps trigonometric polynomials longest interval zeros consecutive frequencies Gilbert Smyth
10 "Kozma" "Oravecz" trigonometric polynomials longest positive interval "Gilbert" site:arxiv.org
11 "first moment" "Toeplitz" trigonometric moments vanishing higher Fourier coefficients tridiagonal Caratheodory Fejer bound 1/2cos
12 "vanishing" "consecutive" "minimum" roots trigonometric polynomials nonnegative measures convex hull Fourier interval design
13 "phase shifting" phase step algorithms filter "harmonic rejection" four samples sinusoidal phase shift demodulation maximization filter harmonic
14 "first harmonic" "elimination" PWM zero harmonics second third fourth trigonometric moment distribution optical phase filter
15 site:arxiv.org time translations modes of asymmetry Marvian Spekkens mode frequency twirling clock
16 site:arxiv.org photodetection time averaging normally ordered intensity square E(t) Glauber rotating wave approximation detector electric field squared homodyne
17 "On the gaps between zeros" Kozma "DOI" 2003 consecutive frequencies positive trigonometric polynomials Gilbert Smyth
18 "On the gaps between zeros of trigonometric polynomials" "consecutive" 2025 2026 gaps eigenfunctions positive interval cited
19 site:arxiv.org "truncated trigonometric moment problem" Toeplitz positive measure Caratheodory Fejer Vandermonde representation frequencies
20 site:arxiv.org positive definite Toeplitz tridiagonal 2 cos eigenvalues regular tridiagonal matrix explicit
21 "maximizing" "first Fourier coefficient" "moments" circle positive measure vanishing coefficients higher harmonics trigonometric problem
22 positive degree circle design Chebyshev quadrature missing moments 2 3 4 spherical design first moment harmonic index 2 3 4
23 site:arxiv.org longest time intervals trigonometric polynomial missing frequencies positive gaps recent Kozma Oravecz
24 site:arxiv.org optimal windows Fourier window nulls beat loss two tone frequencies low pass FIR discrete positive filter taps
25 site:arxiv.org harmonic analysis phase averaging optical coherence 2026 two tone photodetection heterodyne
26 site:arxiv.org "Vandermonde decomposition" Toeplitz Yang Xie theorem frequencies support intervals FSD
27 "fourier coefficients" "positive" extremal measure zeros first moment missing frequencies Turan positive definite "gap"
28 "trigonometric polynomials" consecutive harmonics first coefficient bound generalized Fejer positive "vanishing" Dimitrov Ruscheweyh
29 site:arxiv.org roots real valued zero mean maps trigonometric polynomials Kozma Oravecz interval
30 "Frequency-Selective Vandermonde Decomposition of Toeplitz Matrices with Applications" DOI Xie Yang SIAM
31 "positive measure" "harmonic rejection" two frequencies carrier phase positive time averaging beat preservation quantum phase insensitive detector subcycle
~~~
