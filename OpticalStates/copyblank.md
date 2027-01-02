# 57A · What survives when two copies cancel?

[Proof](copyblank-proof.md) · [Checks](copyblank-check.md) · [Literature and protocol](copyblank-protocol.md)

Take two independently prepared copies of the same pulse with the same phase reference. Mix them on an equal splitter. One output adds the waves. The other subtracts them. An ideal pair of identical coherent states leaves the difference port in the same state as blank. Even then a quadrature instrument sees blank fluctuations.

Suppose instead the source adds a random signal to an otherwise unchanged Gaussian background. The average signals cancel, but **their independent fluctuations do not**. In calibrated units the extra mean square at the difference port is exactly the variance of the random signal. This gives us a second test of ways to imitate counting.

For the [unit pulse](counttail.md), the mean amplitude is two in blank noise units. A conventional counter gives at least two marks on 20.565% of pulse trials and 0.0779% of blanks. A fixed Gaussian displacement can reach only 12.228% at that blank rate. Let the added signal vary in any direction to help the reader. Reaching 20.565% now requires **at least 0.7843 extra units of mean square** in the difference port. This compares field units, not a fraction of a photon.

![A quadratic bound touches the response at exactly two amplitudes. A shared fluctuation or an unmonitored axis defeats the difference test.](copyblank.png)

A source can just attain the bound on this one question. It uses amplitude 1.191 about 54.5% of the time and 2.970 the rest of the time along the same axis. The meter reports two or more beyond a fixed threshold. This design does not reproduce the whole histogram.

**Ways to fool the test.** Give both pulses the same random amplitude and the extra signal disappears on subtraction. Monitor an unrelated axis and the result looks equally quiet. Or change the entire noise distribution while preserving its variance. A dark lamp by itself cannot establish the premises.

If the complete difference record has exactly the Gaussian blank law, an existing theorem about sums of independent variables forces each input back to a Gaussian shift, even without the additive assumption. Testing a full distribution exactly is unrealistic. The next question is how to remove the additive assumption at finite precision.
