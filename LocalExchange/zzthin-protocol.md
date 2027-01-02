# 88J · Can twelve live modes replace the full tree of silent paths?

2 January 2027 UTC · [Source 7078e69b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7078e69bd1eb597dce2362503ada974495320979) · [Plan](../RESEARCH_PLAN.md)

## Prior and remaining question

[Laneve, Theorem 3 and following paragraph](https://arxiv.org/pdf/2311.03949#page=3), arXiv version, already implements an arbitrary normalized polynomial state by a sequence of phase queries. The proof accommodates different ranks of the delayed subspace. Earlier results include [Haah, Theorem 2](https://doi.org/10.22331/q-2019-10-07-190) on periodic products and [Motlagh and Wiebe, Theorem 3](https://doi.org/10.1103/PRXQuantum.5.020368) on generalized quantum signal processing. For nonnegative trigonometric polynomials use classical Fejér–Riesz factorization. See [Berntson and Sünderhauf, Theorem 2 and Algorithm 1](https://arxiv.org/pdf/2406.04246), [CMP](https://doi.org/10.1007/s00220-025-05302-9), for the logarithmic Fourier approach to complementary factors. The phase synthesis and factorization are prior work. Searches included lossless filter banks, spectral projectors, follow-on signal processing work and confidence windows. Public sources only. No general originality claim.

Apply these tools to the entire [88I](zzsilent.md) stopping law. Once the photon has been used in a stage, the surviving state may have changed. Can we preserve the conditional law of the next decision while keeping **all** internal labels on the erasable carrier? Try one three-mode stage filter and the four-mode dilation of a binary vote. Compare actual pass counts, number of different settings, live dimension, number of destructive outputs and structural failures on phase erasure. Do not claim identical loss probabilities if the schedule changes.

## Registered test

Synthesize the two-stage and six-stage primary controls numerically if stable. Save implementable coefficients, not only a pass bound. Compare synthesized three-way probabilities to the vote law both on a dense phase grid and shifted held-out phases, tolerance $10^{-6}$. Test preservation on the two eigenphases. Include full signal propagation at representative launches using explicit complex matrices, erasure without a click, arbitrary intervening phases in the signal eigenbasis, a deliberately reset or dephased control and the actual lossless stopping law. Use a numerical positivity floor only with the induced error recorded. Use independent quadrature on both halves of the 70/30 prior and hold out 50/50 at 4 and 25/75 at 2. Compare fixed per-visit loss with suitably recalculated timing. Verify state norms and total probability to $10^{-8}$. Retain synthesis failures and avoid extrapolating numerical stability to untested degrees.

## Search log

~~~text
site:arxiv.org quantum signal processing multi-outcome POVM polynomials phase estimation Fejer Riesz generalized single qubit covariant finite measurements amplitudes multiple outcomes
site:arxiv.org generalized quantum signal processing multichannel vector valued unitary polynomial completion Fejer Riesz rank one projections factorization Haah
site:arxiv.org arbitrary trigonometric polynomial probabilities multiple outcomes quantum query phases block encoding spectral projectors signal processing QSP unit circle
multi-band paraunitary filter bank factorization FIR column vector finite polynomial unit norm lossless lattice rank one projectors Vaidyanathan lossless filters
site:arxiv.org multichannel quantum signal processing simultaneous polynomial approximation measurement outcomes phase quantum transducers unitary
site:arxiv.org phase estimation with a single ancilla quantum phase processing function sign multiple outcome tester quantum phase discrimination QSP
site:arxiv.org 2026 general quantum query algorithm for phase estimation Holevo realization trigonometric polynomial nonnegative outcomes probability phases sum one
site:arxiv.org QSP higher dimensional quantum signal processing qudit multiple polynomials GQSP three dimensions multichannel filter
site:arxiv.org finite impulse response passive linear optics spectral factorization paraunitary polynomial vector Schur lossless transfer matrices optical waveguide
site:arxiv.org optimal quantum phase estimation constant ancilla phase threshold many outcomes trigonometric polynomial query characterization 2026
site:arxiv.org generalized QSP single photon optimal pulse shape polynomial phase classifier instrument abstention error filter
"quantum signal processing" "vector-valued" unitary polynomial arbitrary number polynomials qudit multiple outcome 2025 2026 synthesis
"generalized quantum signal processing" qudit polynomial multiple polynomials rank one higher dimension multi-outcome generalized eigenvalue transformation
site:arxiv.org generalized quantum signal processing "multiple polynomials" "qudit" complementary polynomial 2026
site:arxiv.org "quantum signal processing" "multiple output" vector signal processing quantum Fourier sampling generalized phase estimation Laurent polynomials
site:arxiv.org QSP "polynomial vector" unit vector unit circle phase channel balanced qudit synthesis paraunitary
"lossless FIR" transfer vector degree factorization rank-one Vaidyanathan building blocks theorem discrete filters vectors
site:arxiv.org QSP variants expressive power multiple polynomials characterization higher dimension signal processing polynomial feasibility
"Quantum Signal Processing over SU(N)" Laneve publication DOI subsequent work 2026
site:arxiv.org "Quantum signal processing over SU" Laneve unitary polynomial measurements exact multi-outcome spectral phase detection
site:arxiv.org generalized complementary polynomials stable computation quantum signal processing Fejer Riesz 2025 2026 fast Wilson FFT
site:arxiv.org signal processing unitary eigenvalue transformations positive trigonometric polynomial measurements quantum phase estimation qudit output multiple theorem Laneve
~~~
