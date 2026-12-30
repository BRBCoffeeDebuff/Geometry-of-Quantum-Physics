# 44H · One empty port does two jobs

[Program](../RESEARCH_PLAN.md) · [Literature](sameblank-protocol.md) · [Proof](sameblank-proof.md) · [Tests](sameblank-check.md)

An earlier argument needed smooth changes in the probabilities as a dial turned. We can drop that assumption if the same wave fraction gives the same chance of an empty port in two different experiments.

1. Send a pulse through an adjustable splitter. Record both amounts, including zero. For each setting ask how often the tested arm is completely empty.
2. In separate trials, split the pulse, shift one phase and undo the splitting. Now ask how often the displaced output is empty. Compare with the direct test at the **same wave fraction**.

Use a clock hand for each reading. Bigger amounts turn the hand faster. We no longer have to specify how much faster. Assume the squared length of the average hand predicts the second experiment. The [proof](sameblank-proof.md) determines the clock labels, even if the probabilities jump as the dial moves.

**The fastest oscillation comes from the two most widely separated results.** One sends everything left, the other everything right. Their probabilities are already measurements of empty ports. The product of the two probabilities must therefore agree with the strength of that oscillation. Requiring this across settings leaves just one family of possible blank curves.

![One blank measurement done two ways, and the growing instability of recovering the amounts from noisy mean readings](sameblank.png)

For a source with blank curve $(1-p)^3$, the possible clock labels are 0, 1, 2 and 3. At 70/30 their probabilities are 2.7%, 18.9%, 44.1% and 34.3%. If also the **mean amount** agrees with the wave fraction at each setting, then the four real amounts must be equally spaced. With the same strictly increasing clock calibration across all tested sources the spacing must agree between them.

The right panel warns against treating this exact argument as a recipe for fitting a large, noisy histogram. It is much easier to check a visible violation in a low-order example.

## What remains assumed

A nonlinear clock with levels at 0, .6, 2.4 and 3 could pass both empty-port tests. It fails the mean check. A clock that gives two distinct amounts exactly the same speed can fool all three. The physical origin of the clock rule and of the source remains open. Conventional number-state optics supplies the same probabilities in a shorter calculation. The present result reverses the logic without presupposing a linear action scale.
