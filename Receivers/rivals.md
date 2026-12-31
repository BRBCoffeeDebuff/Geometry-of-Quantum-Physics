# 32I · A weak signal against two random rivals

[Running record](README.md) · [Earlier work](rivals-protocol.md) · [Design before simulation](rivals-design.md) · [Proof and boundary case](rivals-proof.md)

If a flash must leave one whole unit of energy on one pad, perhaps the brightest pad gets it. This was easy to imitate with [four kinds of partially coherent light](mixed.md). That imitation failed when we rotated the two unused paths. What if those paths have unequal brightness?

## An experiment in two steps

Prepare the photon in A. Pick a random combination of the unused B and C paths, including their relative phase.

1. Mix just enough of A into that combination for a 1% chance of finding the photon in the marked output. Leave the other unused combination alone.
2. On fresh trials, reduce the amplitude from A from .10 to .04 and randomly mix the two competitors with each other. The photon rate in the marked port is now .16%. Nothing done to the rivals can change that number.

Consider a wave whose energy in A is above the three-path average. Use that excess as a ruler. Suppose every combination of B and C falls below the average by at least .35 of that ruler. The two largest possible deficits along perpendicular directions can differ, for instance .35 and .65. Arbitrary correlations with A are allowed.

**If the wave matches the 1% rate, it can win at most .12% in the second comparison.** To win at all the weak signal needs a favorable correlation with A. Even then it needs the remaining energy to divide evenly enough. The two requirements cost an extra factor proportional to the weak amplitude. The [calculation](rivals-proof.md) covers arbitrary distributions of admitted waves, including a decision among ties that depends on every setting.

![Rates for two random rivals and a failure case](rivals.png)

## What a failure teaches

The same argument works for **any fixed positive minimum deficit** by taking a sufficiently weak signal. Consequently a surviving model that never ties all three directions by design has to allow combinations arbitrarily close to average. It also needs an unbounded ratio of correlations to the original A excess. Physical energies may stay finite as the excess shrinks.

One wave with a direction right at average never wins the binary test, yet wins about 1.93 times per million in the second setting. Both random simulation batches missed the event. Direct integration found it. This wave does not match the photon rates either. It blocks an unwarranted extension of the proof.

## What a counter would see

Register only a sole report at the marked detector as a success. Include silence, a different report and multiple reports in the denominator. In the [photon simulation](rivals-test.csv) with loss and dark counts the weak test gave **6,454** successes in 4,194,304 launches. The binary test gave **10,190** in 1,048,576. The decision uses both counts. It requires calibrated randomness of the mixers, conditional efficiency and control over false hits. Observing a time-averaged optical intensity alone cannot establish a constraint on individual pulses.

Conventional optics requires two squared amplitudes. The geometric argument is useful because it says how the proposed competition could fail. It adds two conditions on the hidden light and assumes a localized payment. It has not simplified the photon prediction or explained a fixed amount of action.
