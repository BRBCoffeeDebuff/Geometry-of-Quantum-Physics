# 88N · How long is one uninterrupted drift optimal against arbitrary subdivisions?

2 January 2027 UTC · [Source a9454e3e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a9454e3e4939887a838a96c610f8465f9d405d8c) · [Plan](../RESEARCH_PLAN.md)

## Comparison fixed before the calculation

Use [the same binary difference](twodrifts.md) in every exposure. A relative phase $b(p-x)$ costs $|b|$ in units of inverse angular frequency. Limit the *sum* to $L$ in every trial, allow known controls, extra modes, finite histories and a binary readout with no discarded trials. Compare the worst gain bias of one uninterrupted quadrature drift with the best receiver of arbitrary finite depth. Seek an exact initial interval of optimality and characterize where it ends, or retain bounds and a counterexample. Predict each design using the ordinary coherent amplitudes or single-photon transition probabilities. This is a comparison of instruments. The direct analyzer, given the gain otherwise, has zero bias.

## Originality screen

* [Aharonov, Massar and Popescu, Phys. Rev. A 66, 052107 (2002)](https://doi.org/10.1103/PhysRevA.66.052107), [§II A, Eqs. (2)–(3)](https://arxiv.org/pdf/quant-ph/0110004#page=3), give the time for certain discrimination of a known pair using the spectral spread including the zero reference. They build on Childs, Preskill and Renes. [Basilewitsch, Yuan and Koch, Phys. Rev. Research 2, 033396 (2020)](https://doi.org/10.1103/PhysRevResearch.2.033396), [Eqs. (3)–(4)](https://arxiv.org/pdf/2007.09729#page=2), optimize trace distance for binary tests under controlled dynamics. Pairwise discrimination does not require the same readout to work for every magnitude with either sign.
* The [Riesz interpolation formula](https://encyclopediaofmath.org/wiki/Riesz_interpolation_formula) samples at displaced phase nodes to recover derivatives. [Theis, Quantum 7, 1052 (2023)](https://doi.org/10.22331/q-2023-07-11-1052), [Eq. (5), Corollaries 2.15–16 and §6](https://arxiv.org/pdf/2207.01587), treats the Nyquist shift rule for bandlimited evolutions, including optimality using a bounded extremal function. See also [the earlier finite shift-rule preprint, §8](https://arxiv.org/abs/2112.14669). Here the functional is the difference of adjacent interval averages. Check the signs of its weights rather than assume the derivative formula still works.
* Searched control, subsequent metrology, bounded exponential sums, integral inequalities, differences of Steklov averages and multiplier norms. The [Fourier–Dunkl lead](https://doi.org/10.4213/sm9724e) was accessible in search extracts only, with a redirected full-text link. Numerical and analytic work uses the [88L synthesis screen](halffringe-protocol.md) as well. Public sources, selected texts and citation leads, no comprehensive citation index or priority claim.

## Tests

Compare any proposed threshold with separate bounded sine polynomial optimizations as the number of short visits increases. Check zero, the pairwise orthogonality onset, the [two-visit transition](twinphase.md), the best single duration, and at least one longer held-out duration. Compare quadrature, an independent finite grid of probability inequalities and analytic values to $10^{-5}$ for the short-time regime. Keep any proposed receiver exceeding unit contrast as a broken control. Require global feasibility for an actual counterexample. A finite sampled improvement alone is insufficient. Record time units, control resources and opportunities for disproof.

## Search log

~~~text
site:arxiv.org optimal sign of frequency binary discrimination average success common unknown uniform prior quantum interrogation total time control phase binary query
site:arxiv.org discrimination two Hamiltonians perfect optimal time controlled unknown phase discrimination Acin Childs Preskill Renes quantum speed limit
site:arxiv.org quantum binary hypothesis integral unknown field bounded time sign amplitude inversion binary deciding sign phase detection composite pulse
extremal "Bernstein space" integral over interval odd bounded entire function exponential type sine sharp Duffin Schaeffer inequality
"Bernstein" "Riesz" interpolation formula sharp integral inequality for bandlimited functions bounded derivative finite differences translated
site:arxiv.org best approximation sign bandlimited integral truncated finite interval bounded entire functions extremal exponential type signum bounded by 1
site:arxiv.org optimal control frequency sign Ramsey discrimination "time" prior Bayesian uniform quantum channel discrimination composite
site:arxiv.org one-shot quantum phase estimation minimax sign frequency total time binary error loss number discrimination gap 2026
"Bernstein" "entire functions" sharp inequalities for linear functionals Boas operators trigonometric polynomials maxima integral bounded quadrature formula sine kernels Bernstein spaces
Arestov inequality bounded trigonometric polynomial odd integral subinterval maximum linear functional Bernstein operators extremal sine function
"trigonometric polynomials" inequality sharp integral polynomial over an interval maximal Favard derivative finite difference Akhiezer Stechkin operator Potapov
"Riesz" interpolation formula entire functions exponential type zero cosine partial fractions Bernstein sine series sharp quadrature Boas
site:arxiv.org "Optimally controlled quantum discrimination" minimum error control total interrogation time Ramsey distinguish two Hamiltonians noise sequel
site:arxiv.org total interrogation time phase estimation threshold testing sign Hamiltonian inference phase discrimination quantum algorithm uniform prior two intervals 2026
"Bernstein" "optimal measures" sharp linear combination bounded exponential polynomials linear functional translation invariant maximization Fourier phase parameter shift Wierichs Theis
trigonometric polynomials multiplier operator sharp Bernstein inequality norm of Fourier multiplier Arestov positive criterion discrete Fourier transform difference of Steklov averages
extrema Bernstein spaces optimal quadrature linear functional bounded entire functions exponential type sharp multiplier odd linear functional Vaaler formula Boas trigonometric polynomials differentiation
site:arxiv.org "shift rules" Theis perturbed quantum evolution Nyquist optimality Fourier derivative convolution theorem optimal signed measures
site:arxiv.org "time-energy" "Aharonov" Massar Popescu Hamiltonian discrimination Hamiltonian sensing optimal control trace distance 2025 2026 Ramsey
sharp inequalities for difference of Steklov averages of entire functions exponential type bounded functions Bernstein integral of finite differences sharp sinusoid
site:arxiv.org after:2023-07-01 Theis parameter shift Nyquist finite band Hamiltonian estimation evolution circuits sharp shift rules generalized
site:arxiv.org "Ramsey" "discrimination" "frequency" sign detuning discrimination total sensing time 2026 two uniform distributions prior
~~~
