# 44W · Remove the tick of the clock

Picture two frequencies, one low and one high. The low tone should emerge on the left and the high one on the right. Earlier we built the sorter from paths whose durations were whole numbers of clock ticks. What happens if the wave may also spend time inside a resonator?

**The distance rule survives. Its geometry changes.** On a clock dial we measured chords. In continuous time, put the two frequencies on a straight line. For the device with the smallest sum of group delays, the output powers are proportional to the inverse squared distances along that line.

Mark −1 and +1. At −1/2 the distances are 1/2 and 3/2. The nearer output gets nine times as much power, or **90%**. Two simple paths calibrated to the same perfect endpoints give **85.36%** there. Both are ordinary wave devices.

![Two circuits produce different curves and endpoint group delays despite perfect sorting](lineclock.png)

The key difference is how we count time. The two-path circuit is finished after a finite delay. The resonator stores part of the wave and gives it back in an exponentially fading tail. It wins the group-delay comparison at the two marked frequencies, yet there is no final moment when the entire impulse has left. At the middle frequency the resonance actually produces more delay than the two paths.

The clock in the [previous argument](fastring.md) also forced freely chosen settings into equal intervals. Here equal spacing still wins for three marks in a fixed bandwidth. It **fails at four**. Moving the inner two frequencies a little toward the ends is provably faster. We give [rational bounds](lineclock-certificate.csv) so this small difference can be checked without trusting a floating-point optimizer.

The time minimum explains which power curve comes out of a specified design problem. It does not establish that light minimizes a detector's waiting time, or that every individual photon is sent to the nearer port. The usual one-excitation probability rule still has to be supplied.

[Proof](lineclock-proof.md) · [Cavity simulation and experimental design](lineclock-check.md) · [Prior work](lineclock-protocol.md) · [Project plan](../RESEARCH_PLAN.md)
