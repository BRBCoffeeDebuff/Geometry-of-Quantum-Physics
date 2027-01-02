# 84C · Can a reference beam distinguish arbitrarily fine binary gates from uniform attenuation?

2 January 2027 UTC · [Source ef5811c1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ef5811c13b22f3039cb0135f67cc137b1aa04492) · [Plan](../RESEARCH_PLAN.md)

## What is known and what to test

Use a normalized incident mode on an interval. Compare a uniform one-half **amplitude** with arbitrary pointwise transmission zero or one. Test a reference arranged to cancel the uniform field. Separate an energy collector seeing all modes from a receiver limited to an arbitrary finite list of modes and then from a compact positive detection operator. Check the extension to arbitrary states of finitely many input modes in passive linear optics with vacuum environmental inputs.

* [84B screen](shutterpair-protocol.md) credits neutron absorption, especially the single-loop [Eqs. 10–13](https://arxiv.org/pdf/quant-ph/0405091#page=6). Field cancellation and the amplitude versus power distinction are known.
* [61A](shutters.md) treats a finite list of intensity masks. Its [literature](shutters-protocol.md) includes Alon's Theorem 1.2 on equal division and [Dai and Feinberg §1](https://arxiv.org/pdf/1006.0371#page=1) on Lyapunov convexity. This is the prior mathematical result for simultaneously bisecting real and imaginary field overlaps. Here constrain the full complex transfer matrix and allow arbitrary readout within the accessible output modes.
* [Martinez et al. §3.1](https://arxiv.org/pdf/0810.5678#page=3), [A&A](https://doi.org/10.1051/0004-6361%3A200810918), discuss diffracted light from binary microdots at high spatial frequencies. Also [random binary screens](https://doi.org/10.1364/AO.33.007569) and [temporal projection tomography](https://arxiv.org/abs/1702.03336). Earlier diffraction and single mode projection work is background. The question is the worst-case residual at a matched reference port for a local collection term plus a positive compact response. Searched later apodization and binary holography papers, channel descriptions and convexity applications. Some sources available only as abstracts. No priority claim.

## Protocol

Use the time or pupil coordinate in $[0,1]$, a 4:1 power splitter, a balanced recombiner and a coherent reference from the same input. Try half-open binary strip patterns, changing their spatial or temporal rate and numerical mesh separately. Compare full collection, powers in Fourier modes $|k|\le 4$, a decaying response $1/(1+k^2)$ and a response bounded below by .20. Check mode transfer through order 2, a smooth nonuniform input, a changed phase and a periodic grid alias. Check exact formulas against numerical sums within $10^{-9}$ where the grid represents complete periods, and show convergence separately for the decaying response. For a single excitation use a certified response floor .20, 2,000 independent keyed launches and .002 event bias. Specify a 1% one-sided rejection rule and test with six-standard-error checks. Treat the response floor as a physical hypothesis and price missed modes.

## Search log

~~~text
binary amplitude mask diffraction efficiency zero order intensity square duty cycle random aperture coherent light original spatial mode fraction transmission Strehl
optical amplitude gating pulse original temporal mode overlap photon photon number second moment intensity transmission mask discrimination coherent attenuation random shutter
site:arxiv.org quantum pulse gate temporal mode projection overlap single photon efficiency selectivity sum frequency measurement
site:arxiv.org fluctuating attenuation optical transmission single mode coherent transmission collection aperture homodyne moments two photon coincidence bounds random turbulence
"binary amplitude" mask "zero order" intensity duty cycle diffraction grating holography transmittance square Fourier coherent filtering
frequency modes shutter chopper interference attenuation deterministic stochastic neutron temporal mode loss source pulse filter reference comparison
binary aperture homogenization weak star convergence transmission coefficients approximate grayscale finite bandwidth optical masks halftone microdot apodizer diffraction Lyot
site:arxiv.org "microdots" "apodizer" halftone low pass binary amplitude fill factor optical
site:arxiv.org "binary" grey transmission masks halftone diffraction apodization binary errors scattering high frequencies
"deterministic absorption" "stochastic" neutron interference minimum intensity unequal splitting dark port chopper visibility
site:arxiv.org Dvoretzky Wald Wolfowitz purification Lyapunov vector measure exact match finite moments nonatomic binary action
binary amplitude hologram zero order carrier high frequency effective transmission unequal arm interferometer visibility absorber single photon which way
compact operators weak convergence binary apertures optical masks Lyapunov range convex theorem finite dimensional field coronagraph optimization shaped pupil apodizer binary transmission exact
site:arxiv.org Lyapunov convexity theorem compact operators indicator function weak convergence purification continuous finite rank optical phase masks
site:arxiv.org "binary" "apodization" shaped pupil coronagraph exact optimization "bang-bang" Vanderbei Kasdin
site:arxiv.org passive bosonic channel transmission matrix characteristic function vacuum attenuation multimode frequency dependent loss detected modes operator
~~~
