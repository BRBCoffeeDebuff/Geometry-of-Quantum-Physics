# 42D · Is the cubic penalty intrinsic to one chamber?

29 December 2026 UTC · [Source 0c08266](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0c08266af586386900590afef8a9bb8013303434) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[42C](spread-proof.md) guarantees order $(DW)^{-3}$ for identical rows acting on an unknown symmetric pair. Can any other choice of a **static** single-pole cavity, even with advance knowledge of the wave, improve the exponent uniformly? Allow all stop times, positive pitches and positive constant decays. The observable is actual occupation two on a pure pair. Inference from other records or coherent combinations of several poles is a different question.

* [Yamamoto and James, §3 and Eq. (20)](https://arxiv.org/pdf/1403.1698#page=13) give the time-reversed single-mode memory profile. [Rohde et al., Eqs. (15)–(17) and variance discussion](https://arxiv.org/pdf/quant-ph/0505139#page=4) optimize photons for other optical tasks. [Temporal modes, pp. 10 and 14](https://arxiv.org/pdf/1504.06251#page=10) discuss orthogonality and timing. [Two-photon interference of temporally separated photons](https://doi.org/10.1038/srep34805) concerns a different receiver. The question here concerns simultaneous capture into the same exponential mode, uniformly in its three parameters.
* [Van der Corput lemma, Vitturi and Wright, p. 10](https://www.pure.ed.ac.uk/ws/files/224370569/1808.10368.pdf#page=11) supplies the standard second derivative bound on oscillatory integrals. A chirp can reduce the Fourier peak of a long pulse. [42B](randtime-proof.md) and [42C](spread-proof.md) concern rank and conditioning for the same physical receiver. Neither gives the matching upper bound at constrained spread.
* Searched pulse shaping, cavity memory, detuning, tunable bandwidth, temporal modes, Schmidt projection and frequency-resolved coincidences, including the related work above via public papers and indexed summaries. No completeness of citation tracking or priority claim. The specific target is an example respecting strictly positive frequency and both registered second moments, not just a two-sided envelope model.

## Frozen comparison

1. Set $D=1$, $\Lambda=DW$ and carrier $\Omega\ge8\Lambda$. Put two packets in disjoint time slots centered at −.5 and .5 with half-duration .25. Test an early upward linear chirp around $\Omega+\Lambda/2$ with chirp rate $\Lambda$, and a late constant note at $\Omega-\Lambda/2$. Test removing the chirp and reversing the order. Bound the entire parameter family, including the cases of zero or arbitrarily high decay. Start with a raised cosine and quantify the correction needed to keep only positive frequencies with finite time moment. Allow a mixed-state construction only if a pure state fails.
2. Compare time quadrature with an independent causal differential equation, and bound or test the physical low-frequency modification separately. Survey $\Lambda=32,64,128,256,512,1024$ and higher held-out values if numerically sound. Record feasible settings, never label grid extrema as proofs. Compare a common setting and retuning, repeat at finer resolution, and keep controls. Absolute amplitude tolerance $10^{-7}$ in the refined check. No independence of grid points.
3. For a numerical receiver comparison take $\Lambda=256$, carrier $10\Lambda$, pitch $\Omega+\Lambda/2$, decay .5, stop time .5. Compare two stored photons from the chirped input with the matched single-photon marginal at a fixed deadline, counting every trigger. Use [42C's release model](spread-check.md) and score, residual bias $10^{-5}$ and one-sided risk .01. The incident source here sends a pair on each pair trial. Account for clipping errors before drawing a conclusion. The asymptotic result and numerical controls are separate from this proposed test.

## Queries

~~~text
1 time bandwidth scaling sharp minimax two photon coincidence same filter spectral Lorentzian single cavity bunched detection worst case two photon state temporal overlap
2 time frequency filter two photon absorption maximum efficiency temporal correlations entangled photons separated pulses scaling bandwidth optimized single-mode filter detection
3 quantitative time frequency observability lower bounds wave packet transform short time Fourier rank symmetric tensor products continuous frame diagonal reproducing kernels
4 minimax optical detection multimode photon single mode filter selectivity Schmidt number spectral width coincidence Schmidt modes detector time frequency resource number modes
5 two photon entangled state opposite frequencies separated times photon bunching optimized identical temporal mode projection multimode same filter anti-correlated temporal mode statistics
6 Lorentzian sensor same cavity two photon time coincidence product two wave packet probability scaling temporal separation photon filtering bandwidth distinguishable wave packets
7 two single photons separated pulses frequency detuning temporal filtering coincidence Gaussian Lorentzian detection time entanglement distinguishability Hong Ou Mandel Lorentzian probability equation
8 two photon absorption upper bound pulse duration time bandwidth uncertainty two independent photons common one pole filter optimized unequal frequencies temporal separation cavity
9 twice same mode pair photon detection temporal quantum mode sorting identical input antibunching effect of filter bandwidth time-bin separated different colors storage single mode cavity
10 two photon mode function amplitude projection symmetric entangled photons maximum achievable overlap Takagi decomposition photon absorption single mode
11 swept frequency chirp single photon spectral phase pulse storage cavity capture bounds stationary phase optical detuning two time bins linear chirp interference minimax
12 van der Corput second derivative bound oscillatory integrals uniform amplitude bounded variation quadratic phase chirp spectral leakage endpoint energy estimates
13 pulse bounds linear chirp maximum projection adjustable resonator cavity passive temporal capture two-photon absorption delay anti-correlated chirped photons
14 biphoton joint mode entangled absorption separable temporal profiles identical single cavity optimal photons nonlinear conversion counterpropagating frequency separation
~~~
