# 39Q · The quiet time around the pulse helps

[One signal](one-signal.md) · [What was fixed first](gatecost-protocol.md) · [Time geometry](gatecost-proof.md) · [Counting preparations](gatecost-count.md) · [Test and data](gatecost-check.md)

**A detector that listens only during our pulse needs fifteen preparations. The complete optical mode needed eleven.** This is a calculation for a particular accuracy target. It assumes ordinary quantum optics, including the fluctuations of the vacuum.

## The puzzle

A signal pushes one way for half a second and the other way for half a second. The sender scales it by an unknown number between $-1$ and $1$. There is zero mean field before and after. Why would a receiver learn anything by starting early?

Think of estimating a faint sound while also listening to the background. The background on either side tells you something about the fluctuations where the sound occurs. Here the fluctuations come from the vacuum of a specified field and have a known pattern of correlations across time. A **single weighted reading** can use these correlations. We do not assume access to a noiseless recording of every field value.

![A curved weight for a signal that reverses halfway through, and two curves showing the information recovered as the receiver listens longer.](gatecost.png)

The left drawing gives the receiver's weight, scaled for visibility. Multiply the field by that weight and integrate. Listening only during the signal preserves a fraction $1/(2\log 2)$ of the full Fisher information, about **72.13%**. This measures sensitivity to small changes of strength. The [separate decision proof](gatecost-count.md) deals with finite changes and counts preparations.

## How much time should we give the receiver?

The table counts independent, identical coherent signals, each with one mean photon at full strength. Use an ideal phase reference. As in [39P](pilot.md), the job is to choose a classical reply. Charge one eighth of its energy on top of the full waveform's action. Require **average** excess cost at most 0.0001 at every strength.

| Time added before | Time added after | Information retained | Preparations needed |
|---:|---:|---:|---:|
| None | None | 72.13% | 15 |
| 0.10 | 0.10 | 84.26% | 13 |
| 0.25 | 0.25 | 90.88% | 12 |
| 0.50 | 0.50 | 95.18% | 11 or 12 |
| 1.50 | 1.50 | 98.85% | 11 |
| 4.00 | None | 90.88% | 12 |
| Unlimited | None | 92.15% | 12 |
| Entire mode | Entire mode | 100% | 11 |

Time is in pulse durations. The unresolved row means the current bounds do not decide between the two integers. All the exact counts allow ideal measurements in the stated window. The source can prepare the signals simultaneously in separate channels. Splitting a single dim pulse does not multiply its information.

**If the answer has to be ready when the pulse ends, keep the last column of time at zero.** Even starting arbitrarily early cannot restore eleven. For a decision that can wait, centering the recording on this pulse always uses a fixed time allowance best in Fisher information. Shift the nonzero part of the pulse to the left and that centering rule can fail.

## What this teaches us about geometry

The least-action sheet answers a concrete question. How small could the complete signal be if it had to agree with our signal only while the detector was listening? Its minimum squared length gives exactly the available fraction of information. This auxiliary completion leaves the actual preparation and light travel time unchanged.

A [64-segment weight](gatecost-filter.csv) suffices for fifteen under the ideal quadrature assumption. The electronics needed to read it, the energy to operate a pointer, its noise and the time to issue a command remain separate. The geometry simplifies the calculation. It still presupposes the relation between a coherent state and a measurement record. Neither a new direction in spacetime nor a universal quantum of action follows.
