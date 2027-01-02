# 67P · Can randomizing the optical basis tolerate half the light escaping?

31 December 2026 UTC · [Source ba5ec011](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ba5ec011173f74ce2e17fef51e287195066187b9) · [Plan](../RESEARCH_PLAN.md)

## Claim to screen

A single bank of $d$ receivers measures all outputs of a fresh randomly chosen lossless $d$-mode mixer. Keep actual bounded local reserves, arbitrary classical inputs and history, and [67L's total energy audit](alltheheat.md). On each launch measure the largest local irreversible withdrawal and charge only its excess above one receiver's capacity, with a finite cap. Does a known upper bound on a wave's largest output fraction make this a useful state-independent test at substantial loss? Compare finite settings to the best possible distribution of complex bases for this particular optical bound.

* **The optical inequality is known.** [Rastegin, Proposition 1, Eq. (24)](https://arxiv.org/pdf/1402.7115#page=4), [Quantum Information Processing](https://doi.org/10.1007/s11128-014-0869-9), bounds the mean probability of one chosen outcome in each of $m$ mutually unbiased bases by $(1+(d-1)/\sqrt m)/d$. Each choice may maximize its probability. [Designolle et al., Eqs. (7)–(10)](https://arxiv.org/pdf/1805.09609#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.122.050402), discuss the equivalent largest-eigenvalue problem and other bounds. [60M](bases-protocol.md) covers exact basis constructions and the second moments.
* [Wiseman, Jones and Doherty, Eqs. (14)–(15)](https://arxiv.org/pdf/quant-ph/0612147#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.98.140402), already optimize a largest overlap under Haar averaging for isotropic state steering. [Srivastava et al., Eqs. (5),(7)](https://arxiv.org/pdf/1205.0698#page=3), [EPL](https://doi.org/10.1209/0295-5075/101/10003), give the maximum and harmonic mean formula for complex random vector intensities. Treat these constants and symmetric averaging as prior. Check whether a finite ensemble can realize the continuous optimum.
* [Rigovacca et al., Eqs. (2),(9)](https://arxiv.org/pdf/1604.07588#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.117.213602), analyze multiport intensity correlations. [64I](sixaxes.md) studies stored energy in two meters using block fluctuations. [67M–O](reserve.md) use continuous readouts in two different banks. The issue here is a conditional inequality for actual **withdrawals** with any allowed measurement errors and finite reserves. This is a single apparatus, with no steering source or claim to priority. The search included related citations and indexed passages, without exhaustive database coverage.

## Frozen design

Primary $d=31$, uniform choice from the 32 standard prime-dimension unbiased bases after all fields are committed. Keep one bank of 31 receivers, capacity $K=.50$, credited heat capped at one, absolute per-reading error at most .02 with arbitrary correlations. Subtract the worst error before taking the positive excess over capacity. Include all losses in the upper audit. Reject a locally funded wave above .013 mean excess over the optical budget on 65,536 launches. Allow an additional .003 adverse change on the run. Require conditional false risk below .001 and independent photon miss risk below .05. Vary $d=2,3,5,7,11,17,31$ and hold out 13 and 43. Include fixed and leaked settings, excess starting supply, adaptive input, unresolved modes and degraded absorption. Check unitary overlaps, optical bound and purity sum at $10^{-9}$, compare exact small-system eigenvalue enumeration with the upper bound, and check the uniform complex result by simulation.

Photon occupation .001, .998, .001 for 0, 1, 2, independent equal absorption .50 after mixing, calibrated exits and recovered receivers. Lower bound the mean without needing any pair-state or phase model. For simulation choose the same occupied pure mode for both photons. Compare a coordinate, equal inputs and a held-out complex input. Include independent uniform signed heat readout error on all lamps and compute the expected largest reading independently. Compare within five sampling errors. No detector flags. Check .40 absorption separately. Seed 67016. State the cost of the setting and loss calibrations and whether the comparison derives an action unit.

## Search log

~~~text
site:arxiv.org Haar random basis largest component overlap harmonic number quantum steering threshold max quantum state hidden state all projective measurements isotropic
site:arxiv.org random basis test maximum fraction classical wave optics single photon calorimetric energy anticorrelation random unitary interferometer hidden variable absorption finite capacity
site:arxiv.org "harmonic number" Haar "maximum" random unitary vector maximum Born probability Porter Thomas classical fields speckle
site:arxiv.org classical model multiport photon single click random interferometer thermal light semiclassical threshold detectors nonclassicality violation arbitrary loss energy measurement
site:arxiv.org steering inequality fine grained uncertainty universal Haar average max probability harmonic sum loss tolerant measurements arbitrary d 2026
site:arxiv.org steering average predictability uncertainty relation MUB Haar 2025 high dimensional losses steering threshold projective measurements hidden states classical witness
site:arxiv.org "fine-grained" uncertainty relation mutually unbiased bases average maximum probability sqrt d Rastegin majorization dimension MUBs
site:arxiv.org MUB maximum average largest probability second moment bound Deutsch complete set mutually unbiased bases steering bound Rastegin tight min entropy
site:arxiv.org "isotropic" "harmonic" steering projective all measurements Haar 1/d maximum overlap logarithmic harmonic numbers Wiseman Jones Doherty
site:arxiv.org MUB bounds classical multi-mode single photon random basis interferometer calibration efficient optical networks mode sorters unbiased bases 2026 optics
site:arxiv.org incompatibility mutually unbiased bases threshold largest eigenvalue upper bound random access code analytical complete MUBs Designolle max probabilities
site:arxiv.org "maximal violation" fine grained steering independent detection losses single-system MUB energy classical wave steering random setting largest intensity
site:arxiv.org "NonClassicality Criteria in Multiport Interferometry" integrated intensity correlation minimum Rigovacca threshold
site:arxiv.org "harmonic number" steering threshold projective measurements Haar exact qudit arbitrary dimension isotropic state 2026
site:arxiv.org fine grained uncertainty visibility largest probability MUB Rastegin upper bound improved 2026
site:arxiv.org "isotropic states" "projective measurements" steering harmonic series sum 1/k exact optimal hidden state all measurements
site:arxiv.org finite settings steering isotropic states strict gap finite measurements singularity local hidden state optimum continuum measurement qudits projective
site:arxiv.org "average guessing probability" measurement bases steering Haar optimal projective measurements uncertainty random basis minimal qudits
site:arxiv.org "certainty relations" guessing outcomes projective measurements minimax sphere Haar optimal fine grained random rank one projectors 2026
~~~
