# 39N · An ending can remember more than it needs

[Short guide](one-signal.md) · [Prior work and decisions](encode-protocol.md) · [Proof](encode-proof.md) · [Integer checks](encode-bounds.md) · [Experiment](encode-check.md)

**In this model the exact best ending determines the entire past wave. Two numbers are enough to produce a very good ending without reconstructing that past.** These are different tasks.

## What the wave processor does

Record a signed signal for one unit of time. The positive and negative parts already balance, and its energy is at most one. A controller then gets one more unit of time to send a balancing signal of its own. Score it by the action of the whole waveform plus one eighth of the energy used in the return. Both terms use [normalized units](afford.md). A lower score is better. We chose that energy price to make the problem physical enough to have a finite-energy optimum.

The [time sheet](clock.md) explains why the earlier signal matters. Slow components contribute heavily to the action. A well-chosen ending can undo some of those components, even when all the signed areas already balance. The best ending bears traces of all the earlier details. Some traces are astonishingly faint.

**Try two equal but opposite histories.** The [worked example](encode-check.md) puts a rapidly alternating pulse in the first half of the recording. Each choice has energy one. The two ideal endings are each within 0.00000458 of silence in the measured field norm. At that precision even a perfect model cannot reliably tell which pulse came first from the ending alone.

## How much must the controller remember?

Run two weighted sums of the incoming signal, using the blue and green curves below. Save just those two answers. Play back a fixed waveform for each answer, multiplied by that answer, and add the results. The curves, timing and waveform generator must already be built into the instrument.

![Two signed measurement templates and bounds on the extra cost of storing one or two numbers.](encode.png)

Our accuracy target was a cost within 0.0001 of the exact best, for **every** allowed input. The [proof with integer checks](encode-bounds.md) gives the following.

| Changing memory carried across the cut | Result |
|---|---|
| One real number, computed continuously, even by a nonlinear rule | Fails. Some input costs at least 0.00015 extra. |
| Two specified weighted sums | Succeeds. The extra cost stays below 0.000031. |
| Any fixed finite number of continuous readings | Cannot give the exact optimum on every input. |

Two real numbers do not mean two bits. A fixed clock, the stored templates, precision, initialization and the physical receiver are additional resources. We give a separate error allowance for finite precision.

## What this says about holography

A piece of boundary data can mathematically determine an entire earlier history under a specified optimization law. An instrument seeing that boundary with finite accuracy may be unable to read much of the history back. Yet it may need very little changing memory to **act** almost optimally. This is an example of what an encoding on a time boundary can and cannot explain. It supplies no evidence that nature performs this optimization, that spacetime has an extra dimension or that a detector receives a universal quantum of action.
