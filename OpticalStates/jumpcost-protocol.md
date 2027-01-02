# 59A · Does a minimum-cost recording favor a sudden choice?

31 December 2026 UTC · [Source 88fed44](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/88fed44d56f37630163827738cd81ea3757783c5) · [Plan](../RESEARCH_PLAN.md)

## Minimal comparison

Use one equally split excitation. Keep the mean survival of the off-diagonal matrix element fixed at $C(t)=\exp(-t)$ for $0\le t\le1$. Compare protocols that report the evolving conditional share $P$ through the exact bin means of an auxiliary traveling wave, with the height and duration fixed. Compare a rare full path measurement with weak noisy measurements. Does the leading action of the least expensive faithful recording favor one? Test whether this conclusion persists if the probe changes phase, if only the last state is constrained or if a different coordinate is written.

## Nearest prior work

- [Chen, Bao & Choi, PRL 133 (2024), Supplement Eqs. S2–S4](https://arxiv.org/pdf/2306.17161#page=7), [DOI](https://doi.org/10.1103/PhysRevLett.133.230403) give both projective and random-unitary realizations of the same dephasing map. [Piñol et al., preprint, pp. 6–7](https://arxiv.org/pdf/2601.19889#page=6) use variance across trajectories to distinguish realizations. The freedom of choosing trajectories is prior work.
- For a balanced prior the variance of a conditional binary share is proportional to triangular discrimination and aligned coherence is the Bhattacharyya coefficient. [Taneja, Eqs. 1.1 and 1.3](https://arxiv.org/pdf/math/0501303#page=1) give the two divergences. [Guillén i Fàbregas, Land & Martinez, Theorem 1](https://arxiv.org/pdf/1212.1098#page=2) compare erasure and symmetric channels at fixed capacity. [Bolduc et al., Eq. 2](https://arxiv.org/pdf/1402.6487#page=2) give the usual mean-square duality result. We treat the elementary one-time moment comparison as known.
- [34Y](../RayGeometry/jumps-proof.md) uses exact grouping and fixed phases to classify updates. [58S](recordedge-proof.md) derives an optical recording cost for a particular posterior, with the limitation at finite accuracy in [58U](softrecording-proof.md). Here compare costs across instruments without postulating the grouping rule. Indexed preprints, journal records and selected citation chains were checked. No claim of priority for a failed search.

## Protocol

Require fair, bounded share processes, the same measured visibility at every sampled time, and initially aligned amplitudes. Separate pointwise optimality from minimizing a whole record. Include the random-phase and no-measurement controls and a change in recording scale or coordinate. Use ordinary diagonal amplitude updates or equivalent conditional likelihoods. Test per-step calibration, posterior variance, expected action bounds and direct integration of actual finite records. Hold out terminal attenuations 0.25 and 2 in the exponent. Require agreement within $10^{-8}$ for common finite identities and report finite offsets separately. No physical law minimizing the cost of the extra field is assumed.

## Queries

~~~text
1 site:arxiv.org measurement unraveling fixed dephasing projective jumps weak monitoring trajectory variance optimization monitored channels nonunitary local entanglement
2 site:arxiv.org binary channel fixed Bhattacharyya parameter MMSE squared posterior variance extremal BEC BSC binary input symmetric channels bounds posterior beliefs
3 site:arxiv.org binary erasure channel binary symmetric channel extremal beta Hellinger fixed affinity chi squared divergence binary estimation BMS Fano polar codes extremal
4 site:arxiv.org dephasing channels projective weak unravelings contrast fixed unconditional state measure quantum trajectories min jump probability continuous Fubini Study measurement
5 site:arxiv.org particle path measurement dephasing probability collapse rate rare projective weak monitoring optimal instrument entropy purity given overlap unambiguous state discrimination least information
6 site:arxiv.org 2025 2026 stochastic quantum trajectory variation action optimal unravelings variance projective jumps dephasing maximization measurement-induced
7 site:arxiv.org ray length action variation monitored trajectories half derivative optical records dephasing minimum feedback diffusion binary QND path length Fisher metric
8 site:arxiv.org Fuchs van de Graaf equality total posterior variance fidelity unambiguous state discrimination binary measurement quadratic cost Helstrom Dolinar
9 site:arxiv.org triangular discrimination Hellinger discrimination lower bound upper bound sharp joint range f divergences Topsøe relation harmonic mean Bhattacharyya
10 site:arxiv.org Hellinger discrimination triangular discrimination sqrt affinity sharp improvement Dragomir Taneja f divergence arithmetic geometric mean
11 site:arxiv.org Bhattacharyya parameter squared posterior mean mmse BMS channel soft bit BEC inequality posterior moment binary extrinsic information Jensen
12 site:arxiv.org quantum entanglement assisted unraveling dephasing channel jump entropy trajectory variation average concurrence minimization orthogonal no knowledge random unitary
~~~
