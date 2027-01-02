# 55Y · What random snapshots tell us about the times between them

[Proof](turntimes-proof.md) · [Checks](turntimes-check.md) · [Literature and protocol](turntimes-protocol.md)

A fixed dial can miss entire revolutions. The [previous guarantee](twotimes.md) needed a limit on the fastest turn. Can we check the same phase rule at unpredictable times and dispense with that limit?

**Yes, for the change of the wave over a specified interval.** We still need a machine in which equal increments of time apply the same operation. We also need calibrated pairs of input components and the ability to determine power responses on many different inputs.

Choose the phase convention in advance. If the test passes at more than three quarters of all times, the largest unseen phase effect is small throughout the interval. In a version with four paths we can even change our mind about which signs to use at each time. If the tests are sufficiently precise, at least one convention must then work throughout. The guarantee is weaker when the convention is allowed to change.

## Why continuous time helps

Think of two successful snapshots taken some interval apart. At both times the turn is close to one of a few permitted orientations. The amount it moved between them depends only on the interval. If the good times cover more than three quarters of the clock, every gap up to half the interval occurs between good times. The amount moved cannot suddenly jump from nearly zero to a full reversal. Two short intervals reach the rest of the clock.

![Fixed samples can miss fast turns. A small change in the wave may coexist with a very large rate of change.](turntimes.png)

## Two limits

* **Rate.** A very fast rotation can stay close to a permitted one while the instantaneous rates differ enormously. No upper bound on the underlying energy follows.
* **Changing machinery.** Program a brief exchange right in the middle of the interval and leave the machine still the rest of the time. Nearly all snapshots pass, but a halfway reading swings from zero to full power. This changes the rule for adding time increments.

In a possible test one would verify a chosen convention on 20 independently timed sets of measurements. Each set needs many calibrated input waves. Passing the test constrains the unseen power variation in this model. It does not assign a physical energy to the turn.
