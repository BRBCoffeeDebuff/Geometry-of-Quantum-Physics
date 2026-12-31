# 65C · How long must a causal clock wait?

31 December 2026 UTC · [Source 58e75ed0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/58e75ed04871d34789f3c97c651d06ff1d8407d5) · [Plan](../RESEARCH_PLAN.md)

## Scope, originality and comparison

Use [65B's](dialwidth.md) integer time shifts and require every pure date $j$ to be reported in $j,\ldots,j+L$. Use orthogonal input slots, free choice of a fixed common propagation baseline, and a genuine report time rather than a retroactive estimate. Test a passive network of nonnegative delays and a Fourier mixer against the histogram upper bound. Compute the sharp score for a finite deadline, the leading large-deadline constant and a certified first deadline for a four-position loss of at most .01. Distinguish slot causality from exact temporal support of a positive-frequency photon.

* [Bužek, Derka and Massar, optimal clock, Eq. (10)](https://arxiv.org/pdf/quant-ph/9808042#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.82.2207), already use a sine profile and inverse-square cost for a nearest-neighbor clock. [Serra, Linear Algebra and its Applications 270, pp. 109–129](https://doi.org/10.1016/S0024-3795(97)00231-0), indexed abstract, relates the rate for Toeplitz eigenvalues to the order of a spectral zero. Its block extension in the abstract concerns Toeplitz blocks from a bivariate function. Here there is a periodic potential and a triangular convolution. Treat the spectral method and exponent as established. Check the coefficient and the finite integer threshold directly.
* [Time-bin qudit supplement, p. 8](https://arxiv.org/pdf/1306.1250#page=8), [PRL](https://doi.org/10.1103/PhysRevLett.111.153602), and [Widomski et al., Fig. 1](https://arxiv.org/pdf/2308.05523#page=2), [Optica](https://doi.org/10.1364/Optica.503095), address superpositions in actual temporal modes with other optical transformations. [65B's screen](dialwidth-protocol.md) covers sliding Fourier measurements. Searched also temporal multiplexing, localization, deadline costs and later spectral work. No claim to a new optical component or priority.

## Before testing

Use four positions, a primary deadline of eight slots and a held-out search for loss .01. Compare the normalized intensity of a delayed multiport with the ideal one-excitation measurement and a deliberate bypass using an extra signal about the family. Include a uniform delay bank and a limit of no delay. Check input orthogonality, causal zeros, norm and all pair means to $10^{-9}$ with explicit wave propagation. Compare the coefficient on independently increased deadlines and other dial sizes. Verify the first four-position threshold by integer arithmetic.

Test the sum of the date and phase scores against the deadline upper bound. Use 100,000 independent launches for each family, seed 65003. Reject for excess .06 with adverse calibration allowance .015 and assess power. Retain invalid and missed events. Include clock drift, path and gain errors, source timing, output loss, detector recovery and late reports.

## Search log

~~~text
site:arxiv.org causal delay network time bin joint time frequency Fourier interferometer single photon time resolved spectroscopy pulse train unbalanced high dimensional temporal qudits time-of-arrival phase analyzer delay multiplex
site:arxiv.org optical discrete short time Fourier transform passive optical delay lines waveform analysis causal FIR polyphase filterbank tight Gabor frame time optics
site:arxiv.org time bin phase basis Fourier passive interferometer optical multiport delay qudit time slots success probability temporal modes frequency complementarity
site:arxiv.org Toeplitz block band maximum eigenvalue asymptotics maximum eigenvalue Parter Tilli quadratic extremum eigenvalue Dirichlet spectral edge
site:arxiv.org eigenvalue asymptotics block Toeplitz extremal largest Hermitian banded block Toeplitz matrix symbol eigenvalue first order parter 2026
site:arxiv.org optimal clock sine state finite size temporal delay storage number phase minimum uncertainty visibility Holevo sharp score qudit phase estimation
"extreme eigenvalues" "block Toeplitz" Parter Serra-Capizzano theorem asymptotic smallest eigenvalue matrix valued limiting constant Hermitian quadratic zero
"On the extreme eigenvalues" block Toeplitz matrices minimum eigenvalue asymptotic Serra Tilli 1996 order spectral symbol
site:arxiv.org discrete time bin modes passive delayed Fourier interferometer time phase bases "Talbot" detection high dimensional qudits deterministic delay 2026
site:arxiv.org "time-bin" discrete Fourier conjugate measurement phase states "interferometers" d time bins experimental temporal modes Fourier network phase
site:arxiv.org positive frequency photons temporal localization strict causality wave packet precursor detection exponential localization single photon causal wave 2026
~~~
