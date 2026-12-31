# 39K · How much energy would it take to finish?

[Short guide](one-signal.md) · [Screen and design](finish-protocol.md) · [Proof](finish-proof.md) · [Proposed test](finish-check.md)

**We can drop the energy limit on individual launches.** Return to the [two identical starts](prefix.md). A steady signal drives one dial. At three quarters of the period decide whether to keep going or reverse fast enough to return to zero. Before that decision a live mixer sees the same input in either case.

Record how far the two output dials have moved, keeping the signs and any completed turns. Draw a point with these two coordinates. The dots where both coordinates are integers are all the ways the hands could finish back at their starting angles.

![Nearest allowed finish for the two dial readings, and what that finish costs as the observed movements vary.](finish.png)

For ordinary balanced mixing the point is about $(0.5303,0.5303)$. The nearest dot is $(1,1)$. Moving to the observed point cost at least 0.75 energy units. Completing both turns in the remaining quarter costs at least 1.765 more. We know this without seeing the end. A steady pace is cheapest on each part.

Suppose we give the compact model an average of one energy unit on the steady input and let it save up for expensive launches. Even then, it can afford that early waveform at most **39.77%** of the time. It can reach the limit by using the cheapest possible finish on the expensive trials and doing nothing on the others.

## What to record

For each early reading, calculate the minimum total energy for a closed finish. Divide by 2.515, using the [unrounded value](finish-proof.md), and stop the score at one. An ordinary returning pulse scores one. The compact model averages at most 0.39766. A high score can come from several different waveforms. The comparison concerns their cost. It cannot identify the actual ending.

The geometry simplifies a calculation here. A nearest point and two times replace a detailed model of the mixer. It also exposes the cost of the proposal. We have to supply a compact dial, a full-turn reference signal, a deadline and an energy budget. With the original zero-area light pulses alone, the simplest explanation still uses the ordinary wave and its linear mixer. No natural unit of detector action has emerged.
