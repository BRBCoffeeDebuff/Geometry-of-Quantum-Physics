# 92I · Which part of the pulse can answer the phase question?

2 January 2027 UTC · [Source 7723a4be](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7723a4bee164770e4aeac8abd9fbeeb24e2fbf9f) · [Plan](../RESEARCH_PLAN.md)

## Does the photon identified by the monitor carry the phase?

Use [92H's setup](faintmonitor.md) but now require the bit to act by an exact relative half turn, including on the single sector. Bound the off-diagonal block between having one photon in the signal path or one in the reference, with the probability of this sector included. Distinguish the matrix of the pulse itself from that of the pulse with any prior side information the reader holds. Can the same measured rates coexist with a diagonal optical marginal? Try a classical preparation flag before attributing the result to entanglement.

* [Piani et al., Theorem 3](https://arxiv.org/pdf/1601.03782#page=7) link asymmetry and discrimination. [Bagan et al., Eq. (2)](https://arxiv.org/pdf/1509.04592#page=2) discuss path coherence. [Single-photon entanglement with local homodyne measurements, Fig. 1](https://arxiv.org/pdf/1406.0381#page=2) accounts for higher number sectors with specific local measurements. [60O](idler.md) and [92D](phasesign.md) already distinguish a marginal state from a joint experiment. Treat the binary trace-distance identity and erasure of path tags as prior physics.
* Searches of accessible manuscripts and subsequent work covered path coherence, side information and witness methods. The remaining task is to use the previous low harmonics and threshold control to localize the advantage in the single block without measuring the photon number on the decision trials. No priority claim.

## Comparison

Use the [92H simulation parameters](faintmonitor-protocol.md) and an independent two million trials per arm. Ask if the two rates alone force the unnormalized binary advantage of the one-photon block above .65. Use the same two exact one-sided .0025 limits and .001 bias budgets. Reject only if the conservative bound exceeds .65. Count every missing sign as wrong, missing monitor as a hit. Test a reader independent of the preparation and one holding an extra tag. Compare direct states with entangled and classical tags, dephased inputs, random high sectors, and a naive subtraction of all nonsingle probabilities. Include a case in which a high sector coherently helps the lower sector. Seed 92009, tolerance $10^{-8}$. If the rates are used for multiple primary claims, incur the appropriate statistical cost or use a single simultaneous region.

## Search log

~~~text
site:arxiv.org coherence discrimination robustness of asymmetry phase discrimination advantage binary sign flip trace norm off diagonal blocks state discrimination path coherence
site:arxiv.org coherence hidden quantum memory joint state assisted coherence distinguishability trace distance two paths quantum eraser Englert visibility qubit path block norm phase measurement
site:arxiv.org single photon path coherence entanglement certification no postselection unconditioned visibility untrusted detector single excitation interference bound multiphoton coherence density matrix
site:arxiv.org visibility distinguishability single-photon path qubit relative phase conditional quantum coherence source side information entanglement witness vacuum contamination which-path environment
site:arxiv.org witness single photon entanglement visibility vacuum terms photon number discrete phase randomization trace norm offdiagonal blocks interference experiment Chou Laurat herald single photon entanglement concurrence
site:arxiv.org binary phase flip state discrimination trace norm path coherence optimal interference phase leakage one-photon component finite randomization Helstrom pure-state modes entanglement
~~~
