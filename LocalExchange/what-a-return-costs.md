# Can a pulse read a mark and leave it intact?

[One pulse](../ONE_PULSE.md) · [Why the gap was hidden](what-a-bit-can-tell.md) · [Calculations and replay](README.md) · [Research plan](../RESEARCH_PLAN.md)

A wave has passed a switch. The switch is up. Two versions of the device store different energies in that position, yet the original wave looked identical in the two experiments. Can we send a **second** wave to find out which device we have and leave the original mark intact?

We can in a model where the mark must be present at the end. The requirement that it stay present throughout changes the answer. One experiment makes the distinction particularly clear.

## Try predicting the answer from the returns

The graph on the left shows the intensity of a pulse sent in and the two possible reflected intensities. The reflected curves coincide exactly, even if you keep the entire arrival-time distribution. Would a detector that keeps phase have anything more to go on?

![A single incident pulse produces equal reflected powers but opposite imaginary amplitudes](scatter.png)

Yes. The real components of the two returning waves agree. The imaginary components point in opposite directions. In this example the two real shapes carry equal power and are perpendicular as time histories. On taking the overlap of the two complete waves, the common and reversed parts cancel exactly.

A receiver able to collect the entire pulse, separate those two temporal shapes and recombine them with a quarter-cycle phase shift can route one answer to each of two outputs. An intensity meter placed directly on the return sees no difference. A frequency power meter also sees no difference. The information lives in **how different times fit together**.

This is a concrete boundary reconstruction problem. Which measurements on a returning signal recover a fact about the interior? Recording the power at every time throws away precisely what this example needs. This is a useful test of a proposed holographic description. It does not establish a gravitational duality.

## Where the clock went

There is a small resonance at the switch. When it temporarily captures the second wave, the mark goes down. When the pulse comes back out, the mark goes up. The two possible costs of lowering the switch shift the resonant frequency in opposite directions relative to a chosen carrier. Nothing at the contact needs to be switched on a schedule. We do have to shape the incoming pulse and specify what a coherent receiver can access.

The [ordinary optical calculation](scatter.md) uses one complex amplitude stored in the resonance. The outgoing wave is the incident wave plus radiation from that amplitude. A standard pulse-shaping method makes both possible responses finish with the resonance empty. That alone leaves a problem. Our first smoother substitute emptied both resonators but gave an overlap of **0.552**, enough to spoil perfect discrimination. Retuning its duration and the resonance width fixed the problem.

**The shortest possible return** in this ideal one-resonance model has duration times angular-frequency separation approximately 8.29458. To see why, picture a thin strip clamped flat at both ends. The requirement to empty both possible resonators gives a helper waveform those same endpoint conditions. Its slope and curvature determine how long it takes the two answers to become perpendicular. Minimizing those costs is the [lowest vibration mode calculation for a beam under tension](beam.md).

![A continuous pulse comes close to the minimum duration while requiring sharp variations at its edges](beam.png)

With the two frequencies one unit apart, the simplest squared-sine helper gives 8.480. The shortest waveform has jumps. A continuous version gives 8.322 and still returns the mark exactly in the envelope equations. We supplied an ideal broadband model. A real band-limited source needs a tolerance for its tails. These durations exclude time spent preparing and sorting the pulse.

## How to challenge the result

Compress the original pulse to six time units and use the specified shorter-test resonance. Now **4.7%** of the probability is still in storage at the deadline. That makes it dangerous to compare the two pulses by the quality of their emitted signals alone.

The [finite-error test](budgettime.md) checks four rates, the fraction with the mark down and the fraction given the wrong answer on each of two independently calibrated devices. For the stated timing, frequency and width intervals, count every launch. In 10,000 independent trials per rate, **at most two errors in each group** would challenge the entire single-resonance description at family sampling risk 0.001, allowing absolute systematic error 0.005 per rate. These counts are hypothetical. An extra signal channel or an inadvertent label on the preparation could produce such a result without any change in fundamental physics.

## What if the mark has to stay reliable during the test?

Start with a set bit. Insist that one common interaction conserve the sum of the separate energies at **every instant** for both candidate gaps. Subtract the two conservation conditions. The coupling must then leave the bit position unchanged. Its unknown energy contributes only a common phase in that position. [No such probe can tell the devices apart](borrow.md). A timed probe can temporarily exchange energy and restore it. A fixed scattering contact can temporarily store an excitation. Neither has that stricter property.

There are two useful ways to price this interruption.

| Requirement for a perfect answer at unit frequency separation | What the models show |
|---|---|
| Minimize the total area under the curve of missing probability | [At least one time unit on average](exposure.md). The smooth limiting pulse takes arbitrarily long. |
| Give the test a deadline of $2\pi$ | [The least area is 1.00770](arc.md) with ideal end rotations. The square cycle spends 1.17810. |
| Keep the probability of a missing mark at or below 25% throughout | [At least 4.73906 time units](peak.md). A direct replacement of ideal rotations by short pulses briefly lost the mark with probability above 70%. |
| Respect that 25% cap with bounded drives | [One more marked state](shelf.md) gives an exact construction taking 7.50268 units at the example's strengths. Its calibration is demanding. |

The deadlines in this table allow active controls. The one-resonance comparison above has different restrictions. The time limits cannot be interchanged.

## Where this leaves the geometric explanation

One genuine simplification is that an experiment with many inaccessible components can sometimes be bounded by tracing **one point on a disk**, the overlap of the two possible responses. Another is that the geometry of time histories identifies the best pulse for a specified apparatus. Conventional quantum mechanics provides the evolution and probabilities in both calculations. The results give the same predictions for the corresponding classical mode powers.

What remains supplied is extensive. We started with a particular mark, a two-level energy structure, one probe excitation, frequency and time standards, a coupling rule and a final readout. Converting the measured frequency into energy still takes $\hbar$. The result does not derive one actual click, a universal action spacing or a shorter path for light through spacetime.

The next test concerns the receiver. Orthogonality tells us that a mathematical measurement exists. Can a fixed passive device followed by ordinary counters actually implement it, and what information about arrival time or phase would the device need?
