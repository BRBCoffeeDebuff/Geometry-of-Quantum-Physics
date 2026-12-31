# 37W · How soon can a nearly perfect quarter turn report action?

29 December 2026 UTC · [Source 33606dd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/33606dd56dfc003c067f9e3b43a00353da1fb98b) · [One and two stages](mixer.md)

## Minimal question

Let a causal real isometry of the entire action space feed a norm-contractive simultaneous quarter turn on the output channels. If the normalized oriented comparison tends to unity for all inputs, must the recorded squared norm through every fixed time tend to zero? Ask for a bound with a measured phase score on one pair of signals. Look for attainability of the limit by adding stages in 37V, and for failure if the class of inputs is restricted.

## Literature and scope

* [33I, exact invariance](../ActionScale/blind-proof.md) and [33J, comparison graph](../ActionScale/ceiling-proof.md) already exclude a nontrivial phase-blind causal report and bound a scalar defect on an action ball. The near-invariance of a cumulative **scalar** and an accurate **oriented comparison** across two entire waveforms are different demands. Reuse the dense range of the half-line Hilbert block and its known Mellin diagonalization. [Rüland, Prop. 1.2 and Cor. 2.7](https://arxiv.org/pdf/1708.04285#page=3) treats related approximation on disjoint bounded intervals. See the references on local measurement and photon localization in [33I](../ActionScale/blind-protocol.md), including [Corollaries 18–19 of a 2026 preprint](https://arxiv.org/pdf/2610.30473). No claim about an arbitrary local quantum operation.
* [Lindeberg §4 and Eq. 6](https://arxiv.org/pdf/1504.01502#page=6) gives the delay for cascaded first-order filters. See also [§3.4](https://arxiv.org/pdf/1504.02648#page=7) on rate choices and [the 2026 time-causal wavelet preprint Eqs. 1–6](https://arxiv.org/pdf/2609.17201#page=1). [Real-time phase estimation](https://arxiv.org/abs/2105.10404) and [2026 endpoint calibration](https://arxiv.org/abs/2601.13962) treat structured signals and finite frequency information. [37V](mixer-protocol.md) covers approximate Hilbert pairs and the Mellin optimization. Use arXiv numbering. Searches included later filters, causal dilations, earlier truncated transforms, phase delays and photon detection. Some accessible only in part. No priority inference.
* The issue here is a universal fixed-deadline implication without time invariance, plus an explicit simultaneous rotation and its loss versus time for normalized cascades. Causality of the original wave coordinate must be checked. The record means integrated squared norm, with no count postulate.

## Decisions before calculation

1. Use the causal coordinate $q$ of 33H–I. First try a unit future $g(t)=\sqrt{30}\,t(1-t)$ on $0<t<1$ and zero elsewhere and its rotated partner $Jg$. At deadline zero compare the fraction on $Jg$ under a causal isometry whose oriented score on the pair is at least .99 with a two-component full analytic reference $(q,Jq)/\sqrt2$. Compare also the unrotated test signal, zero rotation, exact recovery and a restricted known signal family. Include truncation of long tails and errors on both norms. Allow the possibility that a simpler check already works.
2. One primary receiver comparison. For unit action use the deadline fraction directly, or as a Bernoulli probability for a bounded optional indicator. Require independent calibration including a lower bound on the score, absolute probability bias .005 under either prediction, one-sided risk .01, rule at the middle of the remaining interval if separated. Keep all launches. Fixed alternatives and controls only. A classical filter and the analytic representation of a coherent waveform give the conventional predictions once their processing is fixed.
3. Test whether increasing the order of the rate-by-rate cascade can actually approach one, using the optimal mixer of 37V. Compare with the score at time one on the unit tent in 37U. Vary order and frequency range separately. Include orders 1, 2, 4, 16, 64, 256 with held-out 7 and 100. Verify constants to $10^{-9}$ by independent integrals, impulse responses, or exact sums. Separate finite accuracy from asymptotic claims.

## Search ledger

~~~text
n9395  causal approximation Hilbert transform quadrature amplitude analytic signal phase shifter delay broadband unit gain causal isometry attainable real time records
n9396  real subspaces modular theory one particle free field chiral current causal measurement phase rotations time localization Hilbert transform vacuum entanglement Reeh Schlieder energy bounds
n9397  near analytic causal wavelets negative frequency leakage and group delay quality factor exponential cascade gamma filters analytic representation
n9398  quantitative unique continuation truncated Hilbert transform disjoint intervals stability estimate half-lines Carleman Mellin analytic signal extrapolation
n9399  site:arxiv.org optimal real time causal Hilbert transform approximations delay gain bandlimited approximation noncausal filters measurement quadrature group delay
n9400  site:arxiv.org engineering minimum delay approximate analytic wavelets Hilbert transform negative frequency attenuation causality time concentration
n9401  site:arxiv.org analytic signal Hilbert transform compact support causal rigidity theorem Hardy space causal half line quarter rotation Kramers Kronig phase delay filters
n9402  site:arxiv.org Carleman quantitative unique continuation truncated Hilbert transform disjoint adjacent intervals stability Mellin lower bounds Ruland
n9403  site:arxiv.org localization photon one particle real field positive frequency causality localized detectors wavepacket upper bound overlap Reeh Schlieder future signal
n9404  site:arxiv.org gamma cascade post time space causal scale space Lindeberg exponential filters group delay kernel scales
n9405  site:arxiv.org 'Hilbert' 'Hankel' causal dilation isometries unbounded delay almost commuting projections minimax Hilbert transform approximation norm
n9406  site:arxiv.org approximate analytic signal phase causal filters temporal wavelet leakage optimal 2025 2026 quadrature delay all pass
~~~
