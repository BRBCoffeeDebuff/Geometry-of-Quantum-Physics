# 39S · Test the cost of the task itself

29 December 2026 UTC · [Source 93c9b9d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/93c9b9d33ad5cead447b96e80c00dcb1704ee383) · [Precision bound](effort-proof.md)

## Before computing

Can a less precise pointer still choose an adequate reply? Fix the 39R interaction, pulse interval with no margins, known reversal with signed strength in $[-1,1]$, one mean photon per full-strength preparation, a fixed 32-message decoder and the 39P mean excess limit $10^{-4}$ at every strength. Compare 15, 16 and 20 signals. A single verified implementation below the lower energy for the old precision breaks the inference of a necessary task cost. The other direction requires a lower bound on every decision. Distinguish an unrestricted quantum measurement on the coupled probe bank from a Gaussian position reading followed by arbitrary processing.

## Prior work and search limits

* The [39P protocol](pilot-protocol.md) covers the bounded normal mean, cosine prior, Personick and van Trees. [Doubchak et al., §II and Lemma 1, manuscript](https://arxiv.org/pdf/2409.06839#page=3) develop threshold-constrained indirect quantization and credit Wolf and Ziv with the conditional-mean reduction. This is known under a prior. Here a table must work uniformly, in a particular field norm, with a charged sensor. [Recent review of the single-shot optimization, Eqs. (11)–(13)](https://arxiv.org/pdf/2611.31230#page=3) uses the posterior mean observable.
* [Lu and Tsang, published](https://doi.org/10.1088/2058-9565/1/1/015002), [Eqs. (14)–(17) and following pure-state formulas](https://arxiv.org/pdf/1511.08974#page=3), give nonlocal quantum estimation bounds using characteristic functions of a unitary family. [Escher et al., Eqs. (8) and (15)](https://arxiv.org/pdf/1207.3307#page=4) and the [earlier screen](effort-protocol.md) cover optimizing a purification for precision. Try combining a trial purification with a finite prior and the actual distribution of a conserved generator. The derivative bound alone leaves a gap. Treat Bayesian estimation, testing families and indirect quantization as prior art. No general priority claim.
* Searched bounded normal mean, Bayesian measurement optimization, quantum bounds using finite separations and indirect quantization. Followed the Wolf–Ziv and Personick trails into more recent algorithmic work. Citation coverage limited to accessible indexed results. Some queries returned empty results or unrelated parameters.

## Frozen checks

1. Try the existing staircase and trial return at lower energy. Then try an optimized finite lookup table and a finer trial return if warranted. Keep the raw linear estimate as a failure control. For any successful construction, bound all amplitudes and compare to a separate numerical integration on intermediate points. Do not select the estimator using the unknown amplitude.
2. For arbitrary probes and reports first use van Trees. Try a stronger bound by simulating the same apparatus at finitely separated parameter values. Keep the same physical coupling and charge only mean free line energy, including blank launches. For Gaussian meters also try a direct prior lower bound on all downstream processing. Retain gaps and failed estimates. Compare any claimed cost savings with the additional energy in the prepared signals.
3. Prefer deterministic inequalities with an independent check. Freeze a scalar design and then validate on all strengths. Report an instrument signature with a failure rule and its precision. Distinguish a usefully sufficient construction from a proof of minimality.

## Queries

~~~text
1 site:arxiv.org Bayesian phase estimation global quantum metrology minimax bounded prior cost optimal probe generator energy variance fixed dephasing non-Gaussian mean squared error
1 site:arxiv.org quantum estimation lower bound characteristic function variance mean square error quantum Weiss Weinstein bound Gram matrix quantum Bayesian
2 site:arxiv.org optimal quantized minimax estimation Gaussian location bounded interval Gaussian mean Bayes risk quantizer one sample bits minimax prior
2 minimax deterministic scalar quantizer bounded normal mean Bayes squared loss estimation threshold optimization Gaussian worst case finite levels
3 site:arxiv.org optimal quantum parameter estimation finite grid minimax risk Gram matrix arbitrary phase estimation probe energy semidefinite programming Hioe
4 site:arxiv.org quantum Fisher information Bayesian minimax mean-square error prior free quantum metrology lower bound with bias constrained estimator cosine van Trees optimal bounded interval Gill Levit
5 site:arxiv.org Bayesian quantum parameter estimation quantum Weiss-Weinstein Tsang quantum Bell Ziv Bayesian bounds pure Gram matrix nonlocal
5 site:arxiv.org optimal inference limited data quantum parameter estimation minimax numerical methods Personick Dolecki Bayesian risk frequentist SDP 2026
6 site:arxiv.org minimax Gaussian normal mean bounded interval quantized indirect source coding indirect quantization Wolf Ziv remote estimation Lloyd Max quantizer Bayes distortion conditional expectation
6 site:arxiv.org quantized Gaussian estimating bounded mean location parameter minimax scalar amplitude variance bits communication sensing
7 site:arxiv.org estimation of bounded normal mean minimax least favorable prior computation convex optimization exact algorithm 2025 Duan Bickel
7 site:arxiv.org optimal probe mean quadratic loss prior quantum metrology semidefinite programming measurement design arbitrary prior dephasing single shot 2025 2026
8 "Quantum Weiss-Weinstein bounds" Lu Tsang quantum estimation pure state characteristic functions eq arxiv
9 site:arxiv.org quantum Bayesian estimation Gram matrix quadratic loss dual minimization probe optimization Bayesian Cramer Rao tight bounds Tsang "Bayesian" matrix contraction trace least squares
10 site:arxiv.org Gaussian prior phase diffusion Escher variational Bayesian phase estimation mean square fundamental limit inverse Fisher variance gaussian noise waveform multipass
~~~
