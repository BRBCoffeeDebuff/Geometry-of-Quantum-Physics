# 44X · The shortest complete exit

A pulse enters a sorter. Start a clock when the first response arrives and stop it when the very last part is out. How short can this interval be if two test tones must emerge from different ports?

**At the shortest possible interval, the whole power curve is fixed.** A device with two paths attains it. The two wave amplitudes line up for the lower tone and point in opposite directions for the higher one. A quarter of the way between those tones, 85.36% of the power emerges in the first port. Even if we allow loss at other frequencies, nothing can change this figure at the minimum interval.

The [resonator](lineclock.md) gives 90%. It responds quickly by another measure, the delay of a narrow packet around each test tone. Its last echo takes forever to leave. An experiment can ask which behavior a circuit exhibits. There is no single principle called “shortest time” that gives both answers.

![The near-deadline band excludes the resonance at intermediate frequencies. Even a weak long tail can have a large effect on one tone.](lastwave.png)

**Why the limit?** Use an angle to show how power moves from all left to all right. The angle has to cross half a circle. A short response limits the steepness of the turn. At the minimum duration the turn must use its full speed all the way. This works even if the missing power sometimes leaves through a third port.

The second graph is a warning. A tiny afterglow can last so long that its contributions all add at one particular frequency. In our example the held-out result jumps from 85.36% to 14.64%. Simply ending the recording at the desired time does not establish a deadline.

[Proof and limits](lastwave-proof.md) · [Tests and instrument](lastwave-check.md) · [Screen and design](lastwave-protocol.md) · [Research plan](../RESEARCH_PLAN.md)
