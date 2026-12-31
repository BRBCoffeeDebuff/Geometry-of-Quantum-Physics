# 62W · How far can a hidden interaction move the two visible spin components?

31 December 2026 UTC · [Source 0d8b51cf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0d8b51cf79161cefc07d14e36a636fbbd14b2c4c) · [Plan](../RESEARCH_PLAN.md)

## Screen and limited claim

The fixed-axis fit in [62V](axis.md) needed care even at high precision. Allow both equatorial couplings to vary arbitrarily with time and to act on an unobserved system. Assume a norm bound on their joint interaction, an otherwise free wave Hamiltonian and one constant bit gap. In the frame rotating at the bare frequency ask whether the projected two-component path obeys the same speed law as a single spin with classical transverse controls. Seek a conservative finite-error test using just one final direction. Leave exact angular optimization for a separate screen.

* **The classical control geometry is prior.** [Bonnard et al., ESAIM COCV 20 (2014), Lemma 4.2, Proposition 4.3 and coordinates immediately below it](https://doi.org/10.1051/cocv/2013087), [open text p. 885](https://www.numdam.org/item/10.1051/cocv/2013087.pdf#page=22), give the disk metric at $k=1$. [Casarino, Ciatti and Martini, Proposition 2.1](https://arxiv.org/pdf/1705.07068#page=6) discuss its control distance. [41O](../OpticalStates/detour-protocol.md) cites the forbidden-link control literature, including [Boscain et al., tutorial §8](https://arxiv.org/pdf/2010.09368#page=27), for another reduction. These papers already provide the Grushin sphere. The question here is the exact extension to **expectations** on a spin entangled with arbitrary hidden modes and its consequences for measuring a frequency.
* [Optimal short-time measurements for Hamiltonian learning, Eq. 6 and discussion around Eq. 9](https://arxiv.org/pdf/2108.08824#page=3) treats derivative estimation, and [62U](slope-protocol.md) lists the integrated method and subspace speed bounds. We aim for a finite bound independent of derivatives of the hidden generator. Public sources and selected citations, no priority claim.

## Fixed tests

Use a positive $X$ spin and compare angular frequencies 0.25 and 1.25 at $T=1/8$ with interaction norm ceiling 1, allowing different unknown couplings under the two hypotheses. Measure the transverse direction orthogonal to the middle free prediction. Check a constant-axis saturating example and a longitudinal term that violates the hypotheses. Simulate random noncommuting environment operators, a time-varying drive, and the spin-only lift of a projected path. Compare exact exponentials and independent numerical propagation with refinement. Use seed 621236 and $10^{-8}$ final error on finite identities. Assume a systematic bound 0.003 on a signed mean. Calculate the sample count for error below 0.001 per hypothesis with independent trials and a sign decision. Account for unknown initial loss of transverse purity.

## Search log

~~~text
site:arxiv.org quantum metrology transverse noise qubit frequency estimation short time Ramsey unknown directions time dependent control error norm transverse spin
site:arxiv.org Hamiltonian learning short time error quadratic commutator state dependent transverse noise product spin finite differences
site:arxiv.org spin equatorial controls Bloch sphere sub Riemannian geometry Grushin metric time optimal spin 1/2 population transfer longitude minimum time
site:arxiv.org quantum speed limits transverse control unknown noise off diagonal interactions Bloch vector equatorial projection rotating frame bounded controls
site:arxiv.org short time transverse decoherence frequency shift phase Ramsey quadratic short time non-Markovian spin equatorial noise 2026
site:arxiv.org "Grushin sphere" spin quantum control geodesics metric Bloch sphere equator optimal control Bonnard Sugny time minimal distance
site:arxiv.org "Grushin" "Bloch sphere" metric cut locus quantum control time optimal spin equator
site:arxiv.org "Grushin sphere" Riemannian distance equator geodesics cotangent time optimal two fields spin
site:arxiv.org quantum spin control two controls XY time optimal qubit drift longitude phase equator prescribed direction Bloch sphere bounded amplitude
site:arxiv.org equatorial noise time dependent bounded single qubit frequency estimation robust adversarial disturbance geometry Bloch disk indistinguishability
"Grushin" "equator" time optimal quantum control sphere two-level metric geodesics Boscain Charlot Grushin shortest path latitude
"Grushin sphere" geodesics period "equator" length exact distance spectral geometry almost Riemannian structure
"Grushin" singular sphere geodesics "quantum" Bloch time minimizing Boscain Bonnard Sugny resonance distance equator
site:arxiv.org sub riemannian 2 sphere cut locus almost Riemannian sphere equator explicit distance geodesic Boscain Rossi singular distribution
site:arxiv.org "quantum control" spin sub-Riemannian Bloch sphere "metric" equator singularity two controls Sugny Bonnard
~~~
