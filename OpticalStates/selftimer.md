# 59Q · The detector can make its own clock

[Proof](selftimer-proof.md) · [Checks](selftimer-check.md) · [Literature and protocol](selftimer-protocol.md)

A counter can beat like a pair of tuning forks. Prepare two internal levels once and leave the controls alone. Their interference favors one path at some instants and the other path a moment later. A check of the wave between counts sees much less of the difference.

There is still a limit. Measure the meter's **starting energy above its floor** and **initial chance of firing per unit time**. Keeping both bounded gives the same sixth-root dependence as a [clock drawn on a disk](ringarrival.md). This time we can derive the power from how the silent meter evolves. We can even drop the balanced-finish condition.

![Interruption errors and timing discrepancy in three fixed two-level meters.](selftimer.png)

At sixteen beat cycles the silent-wave test misses on about 4.4 launches per million. The time and arm score has mean 0.115, with zero expected for independent, equally likely arms. A coherent interaction makes the internal coupling one-way in the silent state. Removing it increases the interference error. All controls here are fixed during a launch.

Why include the initial rate? Two ordinary exponential clocks, one twice as fast as the other, can give away the arm almost instantly. A uniformly timed check usually arrives too late. Both clocks can have zero Hamiltonian. This is a limit on a particular measurement mechanism. It takes the jump probabilities and the scale converting frequency to energy as inputs.
