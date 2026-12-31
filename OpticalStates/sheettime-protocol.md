# 40Q · Can a clock measure the stretch of a sheet?

29 December 2026 UTC · [Source 301bb8e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/301bb8eac7f7075c4147e860c8782c18ee66e374) · [Plan](../RESEARCH_PLAN.md)

## Smallest question

For [40P](pairtime.md) check whether a finite coincidence score also controls the average absolute delay. Can the same boundary construction as [33G](../ActionScale/boundary.md) give both the mean and a family of bounded readings at finite observation time? Test whether those readings can exclude a hidden perfect label distinguishing the two halves of the target share interval even when the detailed spectrum inside each half is unknown.

## Screen and limits on originality

* [Caffarelli and Silvestre, Eq. (3.7)](https://arxiv.org/pdf/math/0608640#page=5) gives the extension energy identity. Its ordinary half-order case predates the paper. See also the [earlier review](../ActionScale/boundary-protocol.md). Here the edge carries a complex pair amplitude in a **fraction** coordinate. The earlier action calculation uses the time integral of a power-normalized classical field. Their units differ.
* [Busch, Lahti and Werner, Proposition 12, Eqs. (33)–(35), Table I and the Airy computation](https://arxiv.org/pdf/1312.4392#page=13) give the sharp moment uncertainty constants including the box construction. [Kulczycki et al., §11](https://arxiv.org/pdf/0906.3113#page=27) numerically treat the Cauchy generator on a length-two interval. [Dyda, Kuznetsov and Kwaśnicki, Theorem 1](https://arxiv.org/pdf/1509.08533#page=3) give bounds for balls including that interval. Take these inequalities and constants as prior. Inspect the zero extension outside the physical band.
* [Temporal shaping of entangled photons, Fig. 2](https://arxiv.org/pdf/quant-ph/0411146#page=2) already shows the effect of a phase step in a two-photon spectrum. [Amplitude and phase modulation, Fig. 3](https://arxiv.org/pdf/0901.3510#page=6) measures coincidence signals with varied phase. [Quantum beat of two single photons, Fig. 1](https://arxiv.org/pdf/quant-ph/0406096#page=1) uses fourth-order interference. [Van Dam et al., discussion around Eq. (21)](https://wordpress.qubit.it/wp-content/uploads/publications-dariano/phase-shift-iop-v2.pdf#page=6) give the sign condition for optimal phase estimation with Holevo costs. Positive kernels, phase alignment and timing as a coherence test are established ideas. See [40P's screen](pairtime-protocol.md) for newer spectral and time measurements.
* The remaining comparison concerns the exact mean of the best fixed-window profiles, then a bounded delay score robust to arbitrary **within-half** coherence, total bandwidth and limited observation. The support and clock are calibrated. No claim to priority, an entanglement measure or a new propagator. Public author manuscripts, arXiv versions of published work and selected search snippets. The searches cover neighboring mathematics and experimental antecedents, with incomplete forward citations and no systematic paywalled review.

## Freeze the comparison

1. Use the Fourier arrival measurement and reference cuts in 40P. Decide whether an exact shared maximizer can have finite mean absolute delay. Compare smooth approximations or a smooth reference. Separate a divergence of the mathematical mean from any lower bound on a finite gate. Use known sharp constants where applicable.
2. For an experimentally bounded alternative take the high input band alone, positive total angular frequency in $[13.986,14.014]$ in inverse time units. Assume one outgoing pair per ideal trial, with target share $r\in[0.35,0.45]$. Compare any mixture tagged by lower or upper half of this interval, allowing arbitrary waves within a half, against a flat coherent amplitude over the full interval. A tagged state has no coherence between halves after the tag is ignored. A constant relative $\pi$ phase and erasing the tag are controls. For a classical comparator propagate the same coherent joint amplitude or take an incoherent intensity sum. No constraints on arbitrary classical timestamps.
3. Score every launch by $\exp(-\gamma |t_y-t_x|)$ with $\gamma=0.05(14.014)$, set the score to zero beyond $10/\gamma$ or on any invalid event. Seek a rigorous upper limit for tagged outputs even with probability at most 0.0004 outside joint support, and a conservative lower limit for ideal coherent outputs. Allow 0.005 absolute probability bias per comparison, including independent calibration and detection. Give a one-sided 1% Hoeffding decision with at most 1% miss at the specified alternative if possible. Fix the midpoint between the conservative limits. No other confirmatory tests.
4. Compare direct integration of propagated fields, the harmonic filling and an analytic integral to $10^{-7}$ where finite. Refine frequency, delay and spatial discretization separately. Check a second depth and a withheld unequal phase $\pi/3$, deliberately omit the outer region of the sheet, and compare a phase flip with a true loss of cross terms. Keep scale, support, detection and truncation errors separate. No adaptation after looking at the outcomes.

## Queries

~~~text
1 site:arxiv.org interval Cauchy process spectral properties interval halfline harmonic extension Kulczycki asymptotic eigenvalues fractional laplacian first eigenvalue
1 site:arxiv.org restricted fractional Laplacian first eigenvalue interval sharp estimates Rayleigh Ritz Kwaśnicki Dyda ball numerical bounds half order
2 site:arxiv.org sharp moment uncertainty relation average absolute deviation standard deviation momentum Airy function quantum uncertainty Busch Werner position momentum p=1 q=2
2 site:arxiv.org sharp uncertainty mean absolute momentum position second moment Airy optimal constant fractional oscillator variance
3 site:arxiv.org mean absolute delay quantum clock arrival time mean deviation photon uncertainty principle time frequency sharp constants duration relativistic positive energy photon time of arrival wavefunction
3 site:arxiv.org uncertainty relation mean absolute time frequency covariance time operators positive Hamiltonian entangled photons relative time absolute deviation photon pair mean difference
4 site:arxiv.org harmonic extension H 1/2 seminorm Fourier transform energy Caffarelli Silvestre Dirichlet to Neumann half Laplacian uncertainty principle Heisenberg
4 site:arxiv.org optimal pulse positive bandwidth uncertainty mean absolute autocorrelation arrival time fractional Laplacian interval Dirichlet
5 site:arxiv.org normalized Airy function minimum mean phase error Berry Hall phase absolute Heisenberg measurement 1.01879
5 site:arxiv.org sharp preparation uncertainty mean absolute deviation standard deviation monomial potential ground state Airy zero inequality Busch Werner 1.01879
6 site:arxiv.org uncertainty optimal phase measurement phase estimation finite support cutoff mean absolute error fractional Laplacian Cauchy quantum estimation Hayashi
6 site:arxiv.org phase estimation absolute cost mean absolute error covariant states clock optimal eigenvalues Airy finite number standard deviation
7 site:arxiv.org entangled photons frequency difference variance mean absolute arrival delay relative time probability tails time band concentration spectral rectangular phase matching
7 site:arxiv.org sharp inequality uncertainty fractional Laplacian interval eigenvalue harmonic extension moment optimization positive energy photon preparation error
8 site:arxiv.org fractional Laplacian interval half Chebyshev polynomials eigenvalues sharp bounds Dyda 1.15777
8 site:arxiv.org Cauchy operator interval eigenvalues polynomial approximation enclosure half-laplacian variational Schur complement spectral bounds 2026
9 site:arxiv.org two photon spectral phase transform limited frequency entangled pair shortest correlation time amplitude phase shaping sum frequency generation temporal correlations triangle inequality
9 site:arxiv.org optical pulses bandwidth transform limited phase shortest pulse constant spectral phase Lorentzian kernel temporal concentration phase only counterexample
10 site:arxiv.org Lorentzian kernel interval largest eigenvalue Love integral equation capacitance norm positive Poisson kernel nonlocal Cauchy spectral fractional Laplace semigroup truncated
10 site:arxiv.org finite Poisson integral operator interval top eigenvalue bounds Love equation near one disks Fredholm
11 site:arxiv.org uncertainty principle positive definite functions majorant Fourier rearrangement absolute value diamagnetic inequality fractional Laplacian equality constant phase operators kernel
11 site:arxiv.org frequency spectrum fixed coherent pulse maximizing exponential weighted intensity time domain transform-limited pulse phase optimization
12 site:arxiv.org time frequency entangled photons spectral intensity single photon timing probability temporal coherence relative delay mean exponential transform limited pulses phase sensitivity arrival time difference
12 site:arxiv.org positive kernel quantum time covariant observable confidence cost phase estimation zero phase optimal Holevo cost matrix phase shift characteristic functions nonnegative
13 optimal covariant phase measurement Fourier coefficients cost sign Holevo class phase cost Holevo canonical phase bounded loss fidelity pure quantum states reference
13 positive definite window function quantum arrival time probability positive energy optimal shape Poisson integral kernel characteristic function time observable e exponential phase spectral coherence
14 time frequency entangled photons distinguishability decoherence spectral phase randomization two photon correlation time temporal shaping biphoton mean absolute time difference finite coincidence
14 diamagentic inequality fractional Laplacian absolute values equality phase nonlocal fractional Sobolev complex equality constant phase operator
15 site:arxiv.org two photon spectral coherence frequency bins time histogram interference quantum beats decoherence frequency bin entanglement verification without phase measurements time of arrival difference
15 site:arxiv.org time resolved single photons frequency bin coherence temporal beating pulse characterization witness experimentally spectral dephasing biphoton histogram
16 site:arxiv.org time bandwidth photon coherence witness spectral bins quantum coherence concentration uncertainty support interval operator norm output time distribution partial coherence bound
16 site:arxiv.org energy time entanglement high dimension certification joint spectral temporal intensities frequency difference coarse graining prolate concentration time of arrival coincidence uncertainty bins
~~~
