# 45S · Turn each phase separately

[Plan](../RESEARCH_PLAN.md) · [Prior work](separate-protocol.md) · [Proof](separate-proof.md) · [Experiment](separate-check.md)

How can we tell whether two counters are looking at separate waves or at the two arms of a single photon? Try making it harder for each counter to tell whether it received a full pulse or a half pulse.

Turn the phase in each output arm by a fresh independent random amount. Keep the choices private. For ordinary coherent light this erases phase information from the receivers' description. Each receives a random number with the distribution shown on the left. A reading of three is quite plausible for **both** powers.

![Overlapping Poisson distributions at full and half intensity. At right, two pairs of thresholds define the lowest possible coincidence rate near 80% full readings.](separate.png)

Set the incoming coherent action to 3.8 times the calibrated scale. Send all the light left, all right or half to each. If the average of the two full rates is 80%, **the counters must fire together at least 15.56% of the time at balance** under continuous independent phase randomization. This holds even with entangled memories and with a wider class of responses that forbid signalling at fixed incoming numbers.

The strategy that reaches the limit is surprisingly mundane. Share a random choice between two pairs of thresholds. About four times in five, let one counter require two excitations and the other three. Otherwise require one and four. Flip a shared coin to decide who gets which. The two threshold pairs are the green dots. Mixing them puts us on the green segment. This example has perfectly quiet vacuum inputs.

## Why two turns?

If the same phase is added to both arms, their relative phase survives. We built [two simple phase-sensitive receivers](separate-proof.md) that beat the exact limit by about one extra avoided coincidence per hundred thousand launches. A small counterexample is enough to disprove a general rule. It is too small to be the target of the practical test.

The [laboratory design](separate-check.md) uses 18 phase choices per arm and a slightly weaker limit. It needs 2,250 independent launches in the specified error budget. The split one-photon state gives no genuine doubles even after the randomization. Ordinary photon counting already predicts this.

**What became simpler?** The previous sharp proof needed operator inequalities. Here an ordinary shared random number and a comparison of two histograms do the work. This simplification costs two physical phase controls. It also starts with the standard relation between a coherent pulse and its distribution of excitation numbers. The geometric minimum by itself has not supplied those numbers.
