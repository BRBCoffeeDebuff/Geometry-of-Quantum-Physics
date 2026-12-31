# 53Y · How finely must we step the delay?

[Proof](stepfringe-proof.md) · [Checks](stepfringe-check.md) · [Literature and protocol](stepfringe-protocol.md)

A clock hand and a numbered dial can give identical answers. If you look exactly 32 times per revolution, a mechanism cycling through 32 labels can put the hand in the right place every time. More revolutions at that same spacing do nothing to expose the trick.

Instead ask the device to advance in **smaller identical steps**. Give it any fixed probabilities of going from each label to any other, including certainty. Draw the number of steps at random, then read the two outputs once. Score their signed difference against the cosine expected at the chosen step.

![The bound drops below the wave prediction as the steps become finer. A 32-label dial is exact on its own grid.](stepfringe.png)

With 128 steps per period across 16 periods the wave scores 0.5. The 32-label ceiling is **0.329**, even if no ordinary continuous-time jump process could produce its step rule. The comparison uses only 2,048 possible settings. It avoids having to randomize a delay to infinite precision.

The difficult part is ensuring that the same operation really repeats. If the reader also receives the step count, it can simply look up the answer. A physical phase angle is another way out. Ordinary coherent light already has one. This test puts a price on replacing that angle with a small list of labels. It does not identify the underlying physics uniquely.
