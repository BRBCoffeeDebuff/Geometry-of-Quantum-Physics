# 47X · How much must we hear before a signal arrives?

[Proof](earlylate-proof.md) · [Sources and protocol](earlylate-protocol.md) · [Checks](earlylate-check.md)

Imagine that a pulse takes two paths, one a clock tick longer than the other. Watch just one output where they recombine. The sign we want to read changes only two successive time bins. **It helps to start collecting light before either copy arrives.** Nothing about the sign itself is visible then.

In the six-bin comparison, collecting two earlier bins, both copies and two later bins gives about **9.17%** wrong signs. Starting with the first copy and collecting through four later bins gives **12.41%**. Both procedures use a matched pair of waves with the same starting excitation budget and see the same amount of the signal.

![A centered view maximizes the cost of mimicking the signal. The right panel shows rates for finite preparation and time.](earlylate.png)

## A simple calculation on the clock

Imagine feeding a second wave into the unused port to imitate what we see. At this output we see differences of successive values of the second wave. So to reproduce two consecutive increases, the imitation must stay level, step up, step up again, then stay level.

How cheaply can it do that? Slide the entire staircase up or down so its average height is zero. Add the squared heights. When it has a long stretch on **both** sides, at least one long stretch has appreciable height. When it only needs to continue far into the future, it can finish near zero and stay there almost for free.

That cheap imitation limits how well any reader can work. Saving the earlier bins makes the imitation harder. Earlier results by themselves carry no clue, even with a protected memory. Their joint statistics with later readings are what help. Everything happens in ordinary forward time.

## What remains of the advantage of confinement?

The [previous improvement](edgecost.md) survives a real constraint on collection time, but only up to the shorter side of the observation window. To keep increasing the number of reliable decimal places in proportion to the prepared excitation, we must also increase the number of available bins on **each side** in proportion. Longer observation on only one side cannot substitute.

The shortest ordinary calculation inverts a noise covariance matrix. The staircase gets the same limiting answer by subtracting an average. We still need a prescribed preparation, a known arrival bin, accurate paths and a detector. What if the pulse may arrive at several different times?
