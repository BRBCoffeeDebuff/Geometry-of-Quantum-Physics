# 59R · A normal waiting curve can conceal an energetic counter

[Proof](hiddenstart-proof.md) · [Checks](hiddenstart-check.md) · [Literature and protocol](hiddenstart-protocol.md)

A detector has three internal levels. One is watched extremely strongly. The initial wave has only a tiny part there, so the chance of an immediate count is tiny too. But removing that part disrupts a cancellation in the energy. The surviving meter now beats rapidly between two levels.

As we increase the separation of scales, the waiting times, **even including all the early counts and all the silent launches**, approach those of a plain exponential clock. A check on the wave between counts almost always succeeds. Sorting timestamps by arm still reveals a strong oscillation.

![The total waiting law tends to an exponential while the labeled contrast persists. The mean energy carried by the silent meter grows.](hiddenstart.png)

For 256 cycles the whole waiting experiment differs from an ordinary one by about 0.002 in probability distance. Keeping the arm label reveals a difference of 0.151 from labeling those same times at random. The input has zero internal energy above the chosen floor. The silent meter acquires a large energy during the run.

The example uses an extreme idealized absorber. It breaks the proposal to replace an initial rate calibration by an ordinary-looking histogram. It also tells us where to look next. On a separate launch we could interrupt and measure the energy still in the meter.
