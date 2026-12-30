# One unit on average is a noisy payment

[48I · Plan](../RESEARCH_PLAN.md) · [Search](twopay-protocol.md) · [Proof](twopay-proof.md) · [Checks](twopay-check.md)

Put 32 excitations in the store and none in the receiver. Set the mixer to pass one thirty-second of the intensity. Repeat the operation. The average gain is exactly one. How often does the receiver actually get one?

**About 37.4% of the time.** It gets nothing on 36.2% of starts and more than one on the rest. Ordinary quantum optics makes all three predictions. A classical wave splitter predicts the same mean and needs an added readout law for the counts.

![With an exact mean of one the distribution includes zero and multiple gains. Two incompatible controls impose an error floor as the total grows.](twopay.png)

## Can a better prepared wave repair this?

Require the same input to work with either of two mixers a quarter cycle apart. We can test one setting at a time. For each, compare the actual gain to its target, square the difference and take the average. Add the two results. The [geometry of the two shifts](latitude.md) gives a simple answer for many excitations and small angles.

For a comparison using a coherent clock the **least combined error approaches the rectangle area** in the dimensionless units of the model. With the equal pushes aimed at one unit it is two. The target can be different on each setting. Changing fixed targets moves the best starting wave but leaves the limiting error unchanged. If we allow only one active setting, its error can approach zero.

The clock compares two waves. One sees a phase proportional to the final amount. The other sees the phase for the starting amount plus the promised payment. They should cancel at a dark port. When the starting amount is already definite, the small-angle test measures the same squared error as counting before and after. When the input is a coherent combination of different amounts, the first count can disturb it. Two actual counts can then give a still larger minimum.

This area is a cost of trying to transfer a specified amount with two different controls. It does not choose the amount. The proof still leaves room for rare, costly failures. The next test should optimize the fraction of exact payments directly.
