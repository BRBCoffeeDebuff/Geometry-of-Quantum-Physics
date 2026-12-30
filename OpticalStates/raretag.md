# 47O · A hint about the noise can permit a certain answer

[Plan](../RESEARCH_PLAN.md) · [Screen](raretag-protocol.md) · [Theorem](raretag-proof.md) · [Checks](raretag-check.md)

Take the warm oscillator of [47N](warmdecision.md). Before the transmitter adds its signed wave, keep one yes-or-no answer about the noise. Did the oscillator already contain four or more excitations?

We can now rule out a sign with certainty in the ideal model.

1. If the initial count was high, decline to answer.
2. Otherwise randomly choose which sign to cancel with a known reference.
3. If the final count is at least four, announce the **other** sign. If it is lower, decline.

A perfect cancellation leaves the oscillator below four. That is the whole reason this works. The two signs can be picked with equal frequency on calibration trials. The background label tells us nothing about the sign before the wave arrives. Ignoring the label leaves exactly the same thermal state and the same source interference.

In our example, the receiver announces an answer on **5.92%** of launches. Repeating on the same sign takes about 17 attempts on average. Flipping the label at random once per thousand preparations gives an eventual error rate about 0.0155%. Zero-error certification is fragile.

![Information and energy per decision, with the small-information limit for arbitrary quantum assistance](raretag.png)

## What an increasingly rare label buys

Raise the threshold. Soon the answer to the preparation question is almost always the same. The average information in the label falls. Successful declarations also become rare, but more slowly. We can even make the average label information used per completed decision tend to zero. The energy spent on repeated signals diverges. The [calculation](raretag-proof.md) bounds the leading small-information advantage even for an arbitrary quantum system correlated with the background.

The exact support condition is the resource that matters here. A noisy thermometer cannot provide it. An ideal count threshold, a stable preparation record, perfect cancellation and a fresh thermal oscillator per attempt all enter the construction. It relocates part of the measurement problem to the apparatus that wrote the label.
