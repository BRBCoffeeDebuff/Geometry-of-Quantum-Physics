# 63P · Can positive frequency replace the second phase plate, and at what delay cost?

31 December 2026 UTC · [Source 2a83684b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2a83684b590798e05f28b03855baeab7c34e56ae) · [Plan](../RESEARCH_PLAN.md)

## Check against known methods

The unexpected full ranks for zero-phase delay scans in [63O](coherence-rank.csv) suggest a simplification for physical positive frequencies. Test the product of real signed outputs as a function of the separate delays and differences of detection times. Compare full real-delay scans, any finite interval with a band limit, a finite interval without an upper frequency limit, and frequency-resolved detection. Demand exact uniqueness separately from stability.

* [Fourier transform spectroscopy, Eqs. 1–2](https://arxiv.org/pdf/1303.6331#page=2), [Canadian Journal of Physics](https://doi.org/10.1139/cjp-2012-0571), describes the ordinary cosine interferogram and its inversion. [Analytic signals, Eqs. 16–17](https://arxiv.org/pdf/1105.5402#page=3), [PRA](https://doi.org/10.1103/PhysRevA.84.013428), recover a missing quadrature from one-sided support. [Earlier use of spectral reflection](../OpticalStates/shortcomm-proof.md) and the [63O references](coherence-protocol.md) cover parts of the method. Check all joint harmonics, including nonzero ones, and do not import an unobserved optical phase.
* [Burnol, Lemma 2 and Theorem 4](https://arxiv.org/pdf/math/0208121#page=4), [Comptes Rendus](https://doi.org/10.1016/S1631-073X%2802%2902546-3), addresses even functions and Fourier transforms vanishing around the origin. [Super-resolution of near-colliding point sources, Theorem 2.8](https://arxiv.org/pdf/1904.09186), [Information and Inference](https://doi.org/10.1093/imaiai/iaaa005), addresses instability for spikes. Treat frequency gaps, finite differences, binomial cancellation and analytic continuation as standard.
* Remaining comparison is an explicit positive-frequency pulse construction bounding **all time and port data** of the finite-delay instrument, plus whether it is strictly blind without a cutoff. Public searches and references were selective. No priority claim.

## Predeclare

Separate a receiver that resolves optical fringes as a function of **true propagation delay** from a device that delays just the envelope. For a counterexample use disjoint carrier bands with the same real envelope, comparing opposite parts of a signed cosine series, then opposite parities of a binomial with ten steps. Carrier frequencies $1+j$ in angular units, uniform power in width $1/2$ about each, $j=0,\dots,10$. Scan from 0 to $\pi/3$, hold out $\pi$, compare frequency sorting. Include all detector arrival times rather than total counts alone. Test a two-arm time calculation, closed-form predictions, an independent recovery of the complex cross term from real data, real versus imaginary settings, series cutoff and timing refinement. Require $10^{-8}$ for exact finite identities and $10^{-3}$ for truncation checks. Save failures.

For both parities at $\pi/3$ and $\pi$ predeclare first-port rates, 10,000 independent launches per rate, absolute bias at most 0.01 including losses and unregistered events scored zero. Reject any discrepancy above 0.035. The four rates can challenge a large long-delay signal. Check whether short-delay differences are even resolvable.

## Search log

~~~text
site:arxiv.org analytic signal positive frequency Wolf coherence function on positive frequencies reconstruction interferogram real part Fourier transform spectroscopy Michelson complex degree of coherence
site:arxiv.org real interferogram analytic signal single quadrature self-referenced spectral shearing interferometry Fourier transform delay time resolved optical field temporal density matrix
site:arxiv.org real part mutual coherence function analytic signal positive frequency real stationary light pulse tomography holography delay interferogram
site:arxiv.org single quadrature complex spectral phase recovery optical coherence phase retrieval holography Hilbert transform off axis interferometry analytic representation
site:arxiv.org real positive frequency fields photodetection analytic signal quantum state temporal density matrix Fourier transform interferogram optical delay Michelson 2026
site:arxiv.org two-dimensional Fourier transform spectroscopy interferometer delays real data positive frequencies phase cycling reconstruction multidimensional quadrant folded
site:arxiv.org finite delay scan time-bandwidth concentration prolate spheroidal wave functions analytic continuation finite Fourier transform null space instability compact support frequency
site:arxiv.org tomography measurement group invariants real temporal phase single quadrature measurement time resolved photon spectral density matrix absolute carrier 2026
site:arxiv.org even functions gap time frequency gap Fourier gap explicit construction shifts periodic Fourier series compact support both gaps Sonine spaces
site:arxiv.org binomial even odd probabilities moment matching frequencies indistinguishable measurements Fourier superresolution lower bounds finite Fourier transform
site:arxiv.org superresolution lower bound binomial even odd point sources Fourier moments finite differences diffraction resolution near colliding spikes Donoho
site:arxiv.org Fourier transform spectroscopy real optical interferogram analytic complex spectrum positive frequency cosine transform Michelson optical coherence quantum light
site:arxiv.org analytic signal positive frequencies real part Mandel Wolf optical coherence analytic signal quadrature reconstruction Hilbert transform
site:arxiv.org quantum Fourier transform spectroscopy single photon spectral density matrix delay interferometer single quadrature phase optical mode measurement 2026
site:arxiv.org same characteristic function interval around zero probability characteristic functions positive distribution cosine real part nonnegative variable unique gaps
"super-resolution of near-colliding point sources" doi
"superresolution" binomial coefficients extremal measures positive spikes observed Fourier transform lower bounds moment matching equally spaced sources binomial
"binomial" spectral superresolution "finite differences" Donoho coefficients bandlimited super-resolution positive negative measures
site:arxiv.org "super-resolution" "binomial" super resolution clusters positive sources binomial coefficients Fourier resolution
~~~
