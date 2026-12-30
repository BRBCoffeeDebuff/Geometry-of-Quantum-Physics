# How three photons can evade three tests

[48M · Research plan](../RESEARCH_PLAN.md) · [Registration](manyalarm-protocol.md) · [Proof](manyalarm-proof.md) · [Checks](manyalarm-check.md)

The [three-setting test](pairalarm.md) works for pairs. Can the same apparatus reliably expose a third arrival?

Separate three photons in time. Prepare the first wave so it nearly vanishes at the watched port for the first setting. Do the same for the second and third waves at the other settings. We cannot count all three if even one goes missing. Longer waves improve the cancellation.

**Four equally spaced choices fix this.** Change the phase at random between launches. At least 3.125% of starts with three or more photons must then give three or more at the monitored output under ideal conditions. This holds for every pulse length.

![Widening three separated packets defeats three settings but not four. Each further hidden photon cuts the best ideal guarantee by four.](manyalarm.png)

## The two contributions that survive

Each photon can take the immediate or delayed path. The phase dial marks how many were delayed. Enough independent choices of the dial remove interference between groups with different numbers of delays. In one group nobody was delayed. In another everybody was. Neither has a second version in the same group to cancel it.

For $k$ photons those two contributions alone give a probability of $2/4^k$. The [proof](manyalarm-proof.md) shows that $k+1$ phases suffice and that a long enough set of waves can approach this floor. Even a continuous phase scan cannot guarantee more when the same phase is applied throughout each pulse.

The limitation is practical. At 90% efficiency a test of three photons versus fewer could work in [383 starts](manyalarm-check.md) under the stated calibration. With five photons even a .001 bias in each probability can already mask the guarantee. Next try changing the phase **within** the pulse.
