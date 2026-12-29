# 41N · A test with two counters

Can we tell whether a source could have prepared [our wave](six.md) by moving fermions independently, even when we cannot see which orbital each one occupies?

**Put one counter on each of two groups of three orbitals.** The upper group starts empty, the lower group full. On each launch pick one of three settings. Either count directly or mix corresponding upper and lower orbitals halfway before counting. The two mixing settings differ by a quarter cycle.

For the target wave the direct count above the line is always one. After mixing, the count difference between groups fluctuates strongly in both settings. A free source can produce strong fluctuations after mixing, too. The test works because it must pay for them with uncertainty in how many particles it lifted.

![The free rotation gives a false signal without the fluctuation penalty. Only the target reaches two across the entire register.](totals.png)

## Try the misleading example

Rotate the three pairs independently so that each particle has a one-third chance of moving up. The average number that went up is one. The extra signal in the two mixing tests is $4/3$, enough to fool a test for a positive signal. But the variance of the direct count is $2/3$. Subtract twice that variance and the signal vanishes. For the target the extra signal is two, and the variance is zero.

To avoid estimating the mean first, subtract twice the average squared departure from **one**. The resulting score is at most zero for free preparation and at most two for any input. A measured population score of 1.8 guarantees at least 80% weight on the local wave. A score of one could come from a completely different state with just two particles.

## Is this simpler?

Two totals replace six separate occupation flags, and each mixer acts only within a pair. The cost is more launches for the proposed conservative tests, 625 here versus 55 with [four frames](six-check.md). The two designs have different calibration requirements. Neither is optimized for minimum sample size. Conventional quantum mechanics gives both predictions. The angular momentum picture explains why the subtraction works. It still assumes the fermions, the mixing and the counts.

[Why it works](totals-proof.md) · [Experiment and checks](totals-check.md) · [Prior work](totals-protocol.md) · [Index](README.md)
