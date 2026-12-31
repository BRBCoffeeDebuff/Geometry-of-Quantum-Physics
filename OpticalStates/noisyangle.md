# 58D · Can a noisy angle reader keep a detector dark?

[Proof](noisyangle-proof.md) · [Checks](noisyangle-check.md) · [Literature and protocol](noisyangle-protocol.md)

**Give a machine a blurred copy of the dial position. Let it light any two of four lamps. Can it match the ideal experiment?**

At the original setting a double reading is forbidden. Suppose every dial position gives a noisy observation with positive density everywhere. Then an outcome the machine never gives at the original setting will never occur elsewhere either. Every part of its input range was already in use. This would remove the [sharp onset](delaycusp.md) we were worried about.

That argument works too well. When we line up the occupied modes directly with two meters, all the other pairs have to disappear. A reader whose only input is blurred in this way cannot reproduce both experiments exactly.

## Turn just two meters

Now the target is smaller. Only two of the four original meters are mixed. The same six pairs remain possible. Four of their probabilities rise and fall in a sine pattern. The other two stay constant.

Try two sources of dial error. In one, the error is uniform within 30 degrees, except on 5% of trials when the angle is completely random. In the other, give it a bell-shaped spread of about 19.9 degrees. These choices reduce the ordinary sine contrast by exactly the same factor.

![The same contrast can require a negative probability or permit an exact positive reader. Clipping a negative inverse leaves a measurable error.](noisyangle.png)

The bell-shaped blur would require a reader to assign a probability below zero. The first blur allows a legal reader. The trick is to add a ripple that makes three turns for every turn of the signal. The uniform window averages away this faster ripple exactly. That gives the reader freedom to keep its internal probabilities in range. A slightly more flexible correction even works when the fraction of completely random angles reaches **13.4%** after rounding.

## What this teaches us about the detector

If the physical mixer itself jitters, the conventional prediction simply loses contrast. Here we instead asked how much of the target law an extra processor can restore from a noisy command. The processor is deliberately programmed with knowledge of the six pairs and the target curve. It supplies no independent explanation of a count.

A detector model needs to say what it can sense, which settings it can actually implement and how zeros arise. The geometry of the control wave alone cannot answer those questions.
