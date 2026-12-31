# 57T · A small fast ripple defeats the two clocks

[Proof](turntail-proof.md) · [Checks](turntail-check.md) · [Literature and protocol](turntail-protocol.md)

The [two-clock shortcut](twoturnmatrix.md) works exactly at the minimum. **There is no safe tolerance based only on a small excess surface cost and a cap on energy.** We can keep both clock readings fixed, let the surface cost tend to its minimum and still miss the probability of a split by more than twenty percentage points.

Imagine two steadily rotating hands. Add a tiny fast shake to each. Shrink the shake by half each time you double its frequency. The hand barely moves off course. The velocity of the shake stays just as large. The clocks measure squared velocities.

| Calculation for two channels | Minimum with separated pulses | 64 ripples on steady turns |
|---|---:|---:|
| Mean net charge in either channel, every basis | 1 | 1 |
| Energy in ladder units | 1.66667 | 1.66667 |
| Mean squared total phase speed | 4.53333 | 4.53333 |
| Prediction from the clocks alone | 78.67% | 78.67% |
| Direct probability of a clean split, averaged over three settings | 78.67% | 98.97% |

The entries describe a mathematical model and simulations. A clean split means one excess electron on each side and no missing electron below the reference. Every other record counts as zero.

![The shortcut stays fixed while the computed split approaches one. Two surfaces give a narrowing interval.](turntail.png)

## The repair uses different geometry

Trace the history of the mixer on one disk. On another, trace the analyzer as seen from the input through that mixer. The first surface tells us the mean number of holes. The second gives the fluctuations of the net charge, a known result of Makhlin and Mirlin. Together they bound a probability of individual clean splits even when extra pairs occur. In the 64-ripple example they allow **98.42% to 100%** to the precision shown.

This repair also handles an analyzer that does not commute with the drive. But it requires time-resolved boundary information. Sampling a 16-cycle ripple just 16 times can make it completely invisible. The detector’s finite bandwidth and a bound on unresolved modes therefore matter as much as rounding error.

**End-to-end assessment.** The same mathematical operation, finding a minimum squared slope, calculates two useful properties of an already specified quantum system. We needed its filled levels, exchange statistics, the correspondence between the drive and the amplitudes, and an integer counting measurement. We still have no mechanism that turns a continuous wave into one fixed receipt.
