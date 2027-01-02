# 58K · The meter next door

[Proof](quietneighbor-proof.md) · [Checks](quietneighbor-check.md) · [Literature](quietneighbor-protocol.md)

Put two identical meters on different outputs. The first can stretch or shrink its part of the wave. The detector then restores the two occupied wave directions to a perpendicular unit frame. Ignore the first result. **Does the second meter report the same frequencies as when the first was left off?**

If it always does, the [random gain rule](fairplane.md) is tightly constrained. We can dispense with two assumptions we previously made about the probabilities. The gain changes must preserve the reading on average. The chance of each reported gain must vary along a straight line between the values for an empty and a full port.

The key is that two ports can both start half full yet share different amounts of the same wave. We can vary that overlap without changing either initial reading. If the first meter systematically adds to its share, the second can see it at small overlap. Even when the first meter is fair, a curved response at the second can reveal the fluctuations.

![The change in the second meter is linear for a biased rule and quadratic for a fair nonlinear rule. The ordinary probe stays flat.](quietneighbor.png)

For one example, the second meter would report “no change” 75% of the time on its own. Turning on the first meter reduces that to 68.25%. This happens even though neither meter gains anything on average.

The argument assumes a plane with two occupied and two empty directions, a shared memoryless rule with informative gain reports, and a particular geometric update. It reproduces an ordinary weak measurement of occupancy. The geometry still has to explain why this is the right model for an instrument. The test is a sequential comparison in one laboratory. It makes no assertion about faster-than-light communication.
