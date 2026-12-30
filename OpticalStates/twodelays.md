# 44U · Two readings of a clock determine a fringe at the minimum

Set a wave circuit so that one frequency exits entirely on the left. At another frequency the entire wave exits on the right. Many circuits can do this. Which ones take the least time?

Use a circuit built from identical delay steps and fixed passive mixers. Count time from calibrated reference planes. At each of the two frequencies, measure how fast the phase of the transmitted wave changes with frequency. This is the **group delay**. Choose the frequencies so that every delay step changes its phase by half a turn between the two measurements.

**The two group delays add up to at least one time step. If the sum equals one step, the complete power curve in between is fixed.** In particular, one third of the way between the settings, the first output receives 75%. Knowing just that the two endpoints route perfectly would leave that fraction undecided.

![Three responses at identical endpoints and their measured delay sums](twodelays.png)

At minimum time there are only two contributions to the net transfer. One arrives promptly and one a step later, equally strong. In the first output they add at zero phase and cancel after a half turn. The usual calculation starts with those two contributions and squares their sum. Here we can work backwards from the delays to derive the two contributions. The argument concerns what comes out. Many different assemblies could have the same external response.

There are important limits. The five-delay device from [the last experiment](passdial.md) needs 1.017 steps, enough to exclude it at perfect precision. A sharp resonance can still hide a deep error at a particular frequency even when the total delay is within 1% of minimum. The [proof](twodelays-proof.md) gives an exact average measure of the discrepancy.

This gives one precise meaning to shortest time in the project. We minimize a property of an entire calibrated circuit over alternative circuits. A pulse does not choose between exits by finding the fastest route. Group delay is a property of coherent wave transmission. It gives neither the first arrival of a signal nor a clock for an individual detection. The power result holds for an ordinary wave. The probability version uses the usual one-excitation readout rule.

[Proof and time-domain interpretation](twodelays-proof.md) · [Data and proposed test](twodelays-check.md) · [Literature](twodelays-protocol.md) · [Research plan](../RESEARCH_PLAN.md)
