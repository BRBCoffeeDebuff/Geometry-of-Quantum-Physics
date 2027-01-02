# 67V · Can two receivers distinguish every finite reserve, and is there an exact loss threshold?

31 December 2026 UTC · [Source b6a47dfd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b6a47dfddfcc5cb6063f06ba5bb6d57603a68904) · [Plan](../RESEARCH_PLAN.md)

## Narrow question and overlap

Keep the local funding constraint and per-launch upper budget of [67U](metered.md). Use only two isolated receivers. Choose one of $m$ equally spaced relative phases independently after commitment, $m$ even, with a balanced mixer. Retain both local irreversible heat totals, setting history and total energy including all escapes, without a port-resolved instrument monitoring discarded light. Compare with independent equally likely photon outcomes, absorption $\eta$, no clicks on missed absorption. With exact energy bounds, is there a sharp threshold for reproducing all finite records with any fixed finite reserve? Can $m$ be fixed for a given $\eta>0$ while block length grows? Judge the rate separately.

* [Skrzypczyk and Cavalcanti, Eqs. (6)–(9), (18) and Appendix](https://arxiv.org/pdf/1502.04926#page=3), [PRA](https://doi.org/10.1103/PhysRevA.92.022354), derive the $1/N$ efficiency threshold for $N$ distinct lossy projective measurements in steering, including compatibility at low efficiency. Two opposite phases in this experiment just exchange output names, so $N=m/2$. [Smith et al., first page](https://arxiv.org/pdf/1111.0829#page=1), [Nature Communications](https://doi.org/10.1038/ncomms1628), and [Sainz et al., §III](https://arxiv.org/pdf/1606.03018#page=3), [PRA](https://doi.org/10.1103/PhysRevA.94.032122), address loss in steering. Treat setting guesses and the numerical threshold as prior. No remote trusted system or paired source is present here. The question is whether the same threshold governs local **funding over repeated trials**, even allowing contingent source choices and transfers from bounded reserves.
* [30L](../Absorption/lamps-protocol.md) covers single photon anticorrelation, [66W](watchedtap.md) two-lamp simulations with unrestricted marks, [67S](repeatheat.md) and [67U](metered.md) multiport funding and audit errors. Searches included finite phases, positive cosine harmonics, later loss work and threshold light models. Use only accessible versions and indexed passages, no priority conclusion.

## Registered test before calculation

Ideal record first. Each incoming wave has at most one unit per launch, each ideal observed absorption withdraws exactly one, unused energy may be discarded. Any common past, unresolved modes and fixed finite $K$ are allowed. Photon comparison uses one excitation with equal incoherent populations in both arms, so each gate has probabilities $\eta/2,\eta/2,1-\eta$ for A, B or no absorption at each setting. Try an exact simulation below the proposed threshold, including equality. For necessity use long blocks of full heating at one port. Check random setting leakage, more storage, correlated emission and a threshold model with no physical withdrawal.

Finite primary $m=8$, $K=1$, $n=12$, verified launch energy $\le1.002$, successful photon credit $\ge.998$, absorption .95. Keep one success if the audit passes and a single port has at least $12(.998)$ total heat. Reject at 65 or more successes in 500,000 blocks. Aim for false probability below .001 and miss below .05 including the conservative case of ignoring blocks with a vacuum or pair (.001 each per launch). Examine $m=2,4,6,8,16$ and .50, .10 absorption, doubled reserve and .02 errors as stress tests. Verify the optical extremum via angle refinement and exact finite distributions under a fixed input, against direct complex propagation and the photon binomial law. Require tolerance $10^{-9}$ where exact and five sampling errors in simulations. Seed 67022. Report resource growth and the narrowest physical claim.

## Search log

~~~text
site:arxiv.org steering detection loophole exactly 1/n measurement settings loss tolerant arbitrary projective measurements guessing setting Skrzypczyk Cavalcanti threshold optimal
site:arxiv.org loss steering steering inequalities n settings 1/n joint measurability lossy rank one projectors detection efficiency tight qubit optimal
site:arxiv.org optical threshold detector classical hidden variable model low efficiency phase measurement guessing setting beam splitter single photon anti correlation heat transfer
site:arxiv.org continuous classical wave single photon low efficiency Malus law detector threshold model exact random phase beam splitter simultaneous outcomes
site:arxiv.org finite phase ensemble clock model discrete von Mises max moment generating function cosine modified Bessel functions concentration random angle discrete
site:arxiv.org detection loophole hidden state optical single photon loss efficiency steering threshold number measurement settings activation low threshold 2026
site:arxiv.org ideal loss threshold lossy projective measurements steering arbitrary 1/n probability guessing later works qubit 2025 2026 high loss
site:arxiv.org classical stochastic field optical detectors intensity threshold beam splitter finite detector storage energy calibration phase-dependent efficiency low efficiency single photon wave particle
site:arxiv.org discrete phase sum exponential cosine maximum positive Fourier coefficients angular discrete von Mises distribution Bessel series
~~~
