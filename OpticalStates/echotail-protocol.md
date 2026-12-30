# 42Y · Can a single finite response tail fix the field?

30 December 2026 UTC · [Source 0d3565c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0d3565c14c30cf3f5fa34bd49b29c46f00bf395a) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[42X](samefield-proof.md) used disjoint-support locality for every drive and readout. Reduce the requirement to one real compact pulse and the same pulse at all sufficiently late delays. Examine sharpness, stability and whether a finite instrument memory changes the inference.

* [Fourier syllabus, Theorem 4.3.2, pp. 36–37](https://staff.fnwi.uva.nl/j.j.o.o.wiegerinck/edu/Fourier/syllabusFourier/Fouriersyl.pdf#page=41) states the Paley–Wiener–Schwartz theorem. The Fourier transform of a compactly supported distribution is entire. An exactly limited bandwidth also prevents an exact late-time cutoff for a nonzero response. The theorem does not impose discrete scaling or classify invisible response bands.
* [Tao, Lecture Notes 8, Lemma 2.5](https://www.math.ucla.edu/~tao/247b.1.07w/notes8.pdf#page=5) and [Rogers](https://arxiv.org/abs/math/0311013) cover van der Corput estimates. Look for rapid variation in logarithmic frequency that makes measurements small even after choosing a long delay. Treat inverse square-root decay at a nondegenerate stationary point as standard.
* [Álvarez and Suter, Eqs. (1)–(2)](https://arxiv.org/pdf/1106.3463#page=2) and the [later review, Eqs. (13)–(15)](https://arxiv.org/pdf/1705.02262#page=5) address noise spectroscopy through chosen filters in a different experiment. [Greenhall](samefield-protocol.md) already gives the Allan variance ambiguity. Searched time-limited response, oscillatory integrals, filter inversion and noise spectroscopy including follow-up citations. Open coverage is incomplete. The remaining combination is the truly late-time response and uniform stability under the discrete scale symmetry of 42X.

## Frozen comparison

1. Test exact vanishing of the signed response at all lags past some finite bound, with no assumed bound on its size. Allow a real compact nonzero pulse, with smoothing as necessary, and an identical readout. Try a zero integral, a common compact linear instrument filter, finite bandwidth, unknown gain and unequal drive/readout. State the premise needed for any result involving all delays or positive delays only.
2. For finite accuracy use the 42X normalized triangular probe and a real-time density modulation of .8 times a cosine at integer log harmonics $n$ of the octave. Seek a counterexample uniformly over delays and widths. Determine the best decay power if possible. Use $n=1,2,4,8,16,32$ and held out 64, 128. Compare the delayed transform with direct quadrature or an independent time integral at delays above 2 to $10^{-6}$ absolute, including growing delays. Separate a sampled maximum from a theorem. Include a zero detector control.
3. As a precision diagnostic preassign $n=64$, choose the log phase by scaling the width within one octave for maximal response at delay $q_n/\pi$ in units of that half-width, where $q_n=2\pi n/\log 2$. Use the 42X random-sign sine score, .005 mean bias, .01 directional error and the midpoint. Compare a smooth current and a conventional reservoir with the same spectrum. Check packet size and path calibration. No fitted phase in a putative data run.

## Queries

~~~text
1 Paley Wiener theorem compact support temporal response Fourier transform entire distribution band limited exact time supported theorem Schwartz
2 Fourier transform log chirp x^ia stationary phase van der Corput uniform decay oscillatory integral spectral density band inverse problem stability
3 non uniqueness bath spectral density identification from measured response finite time Fourier transform inverse problems quantum noise spectroscopy dynamical decoupling
4 spectral density log periodic harmonics Fourier uniformly small autocorrelation large spectral differences stationary processes discrete scale invariance
5 site:math.ucla.edu van der Corput lemma second derivative stationary phase Tao  oscillatory integral 1 dimensional notes
6 site:arxiv.org van der Corput lemma second derivative oscillatory integral sharp constant Rogers sublevel set estimates
7 finite time identifiability spectral density open quantum systems inverse problem reconstruct noise spectroscopy stability transfer functions narrow frequencies recent
~~~
