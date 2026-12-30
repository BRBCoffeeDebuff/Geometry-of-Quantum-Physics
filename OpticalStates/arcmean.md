# 44C · Measure small turns before taking a derivative

[Research plan](../RESEARCH_PLAN.md) · [Literature](arcmean-protocol.md) · [Proof](arcmean-proof.md) · [Tests](arcmean-check.md)

One troublesome model in [44B](localangle.md) hides some of its motion in a region of zero area. A random starting point almost surely sees a gentle derivative. What if we first make a turn of **finite size**, count the misses, average over starting points and directions, and only then shrink the turn?

Picture six equal steps from a perfect match to a perfect opposite. Each step turns the controls through 30° on the sphere. A miss rate $q$ corresponds to a measured angle $2\arcsin\sqrt q$. The triangle assumption means that the measured steps must cover at least half a circle between them. Concentrating the change on a few steps is costly. The smallest possible average miss rate is about **6.70%**, reached when each measured step also covers 30°. This number agrees with the usual single-qubit calculation.

If this minimum holds for a whole sequence of finer subdivisions then a continuous response has the usual probabilities at **every** separation. The calibration uses average frequencies. No derivatives have to be assigned at exceptional settings. The hidden motion in the earlier example raises the scaled average miss rate, eventually without bound.

![A distortion that vanishes at the inspected angles and a staircase whose hidden motion affects averages](arcmean.png)

## How to fool a finite test

The orange curve at left agrees with the qubit law from 15° to 165° but distorts smaller steps. At 7.5° it turns the measured angle into 13.125°. It still passes every three-setting geometry check. The distortion can fit below any finite list of nonzero test spacings. The graph at right shows why one must distinguish an increasingly fine approximation of a singular function from an actual singular limit.

The chain bound is a useful way to test a particular table. Obtaining a tight prediction at some other angle from a single chain can be extremely expensive. A finite response difference can be tested much more easily than the assertion that an exact minimum has been attained. The next idea is to choose unequal steps to bracket a particular target directly.

This is geometry of experimental settings. The familiar chained quantum bound has a related calculation. Here no separated laboratories or assumptions about Bell locality are involved. The reason for minimum average loss and the origin of an individual record remain open.
