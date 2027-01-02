# 56X · When the writing stops before the noise

[Proof](lastnoise-proof.md) · [Checks](lastnoise-check.md) · [Literature and protocol](lastnoise-protocol.md)

Imagine drawing a spot on a screen that keeps shaking. A controller can see the spot and nudge it as it moves. If the spot finishes above a line, a lamp turns on. The job is to light the lamp more often for a pulse than for a blank. How much pushing is needed?

If the controller can work right up to the end, a known result about Brownian motion lets it reach the information cost in [56W](manymarks.md). It can even arrange a whole count distribution. But the controller needs the desired probabilities in its instructions. If it stops early, the last bit of shaking can push the spot back across the line.

| Fraction of blank noise variance arriving after control | Least average cost | Fixed push along one axis |
|---|---:|---:|
| 0 | 1.174 | 1.866 |
| 1% | 1.286 | 1.885 |
| 10% | 1.636 | 2.074 |
| 25% | 2.164 | 2.488 |
| 50% | 3.531 | 3.732 |

Here 3.92% of blanks and 56.83% of pulses light the lamp. These are the ordinary any-count rates for the [unit pulse](counttail.md). The cost is half the average integrated square of the drift in calibrated noise units. The disturbance must affect all observed components equally after whitening.

![The minimum cost rises with final noise. For small disturbances the added cost scales with the square root of the late variance fraction.](lastnoise.png)

A straight threshold on just one coordinate does as well as any region in any finite dimension. With little shaking left, the spots most at risk lie within about one remaining standard deviation of the line. That explains why the first extra cost goes as the **square root** of the late variance.

Allow the reader to save an earlier snapshot and the penalty can disappear. This is an engineered comparison between kinds of recording, with no evidence for an actual hidden clock. Ordinary counting predicts the rates directly from the pulse, loss and background. It does not require a controller that knows the target rates.
