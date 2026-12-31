# 70L · Can a bounded random delay give a stable line test?

31 December 2026 UTC · [Source 332f4c5b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/332f4c5b0a85ba6730a18018e155d4673cd1a0b7) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

In [70K](shelltimes.md) add independent continuous timing variation to the auxiliary design. Can a near-maximal score at finite duration place most spectral weight near one line, without any temporal cutoff? Seek a version for a continuum of radial scales. Try to break it with endpoint ambiguity, small shell separations, extreme outliers, clock rounding or ordinary finite counting error.

## Closest results

* [Boixo, Knill and Somma, §2.3 examples 2–3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=901135#page=7), QIC 2009, discuss continuous and repeated discrete phase randomization to suppress unknown temporal gaps. [70K](shelltimes-protocol.md) uses their exact zeros for known spatial scales. Randomizing times to suppress aliases is standard. [Sampling theory, §8.1](https://www.pbr-book.org/4ed/Sampling_and_Reconstruction/Sampling_Theory) is a pedagogical comparison.
* [Tao, Theorem 1.11](https://arxiv.org/pdf/0904.2880#page=6), arXiv version, gives a wave profile decomposition under wave dynamics. Our unknown is the law of the temporal frequency, which need not solve that equation. Compared characteristic-function concentration inequalities, later phase-randomization methods, near-extremizers and wave inverse problems. Limited to accessible text, abstracts and citation trails. No priority assertion for the endpoint concentration estimate.

## Before calculation

Use 70K shells with c one. Select Z uniform on $[0,\pi]$, equivalent to the four grid points plus uniform variation through one grid spacing. Use the square-weighted absolute difference of independent copies for the actual delay. Compare the straight frequencies with the old exact grid alias 1,2,11. At gain .8 and absolute rate error .0005 reject the straight line below 400 matches in 12,000 independent launches. Include all misses. Require both exact errors below .001 for this one registered pair, not for arbitrary spectra. Independently calibrate the distribution of delays, angular response, synchronization, shell law, background and loss.

Check the frequency calculation against angular and temporal integration and direct sampling. Vary numerical quadrature and statistical size separately. Test mixed endpoint alignments, a continuous law, high-frequency shifts and timing discretization. Seed 70012, algebra and refined quadrature $10^{-9}$, stochastic checks five standard errors. Other variants diagnostic.

## Search log

~~~text
site:arxiv.org randomized sampling continuous jitter nonuniform sampling frequency alias suppression high frequency characteristic function signal processing 2025
"alias free" sampling jitter random delays Shapiro Silverman characteristic function spectral windows continuous spectrum
site:arxiv.org "phase randomization" eigenstate preparation random time uniform characteristic function gap dephasing sinc approximation Boixo 2025
site:arxiv.org "Wiener" quantitative lemma concentration function Fourier measure Fejer kernel squared characteristic function small ball probability
site:arxiv.org "concentration function" "characteristic function" triangular kernel Esséen probability maximal inequality interval sums random variables
site:arxiv.org inverse stability autocorrelation spherically symmetric light cone restriction dispersion estimates rigidity finite time Fourier intensity phaseless
site:arxiv.org "inverse theorem" sharp wave estimates bilinear near extremizers half wave cone restriction quantitative stability
"jittered sampling" spectral alias random sampling nonuniform aliasing jitter uniform sinc squared Fourier alias-free sampling
site:arxiv.org "characteristic function" quantum eigenstate dephasing uniform time energy gap projection tails discrete randomized evolution Boixo 2026
site:arxiv.org "concentration" large Fourier coefficient probability measure inverse characteristic near one sinc interval lower bound
site:arxiv.org optical inverse dispersion "spectral" "radiation field" concentration light cone endpoint propagation waves expansion intensity
~~~
