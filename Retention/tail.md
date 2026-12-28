# 31V · Does the rest of the wave keep its phase?

[Research record](README.md) · [Proof, independent checks and limits](tail-proof.md) · [Prior work and comparison](tail-protocol.md)

A packet has half its weight early and a quarter in each of two later pulses. An ideal timing experiment prints **early on half the trials and each late time on a quarter**. Does that mean the late part is intact after a quiet early interval?

Give the two late waves the same sign. On separate launches, delay the first late wave until the second arrives and mix them at an equal splitter. Watch the output where they would add.

| What happened to the late waves | Chance of a report at that output, per launch |
|---|---:|
| They were left alone | 50% |
| One wave changed sign | 0% |
| A hidden recorder perfectly marked which time was occupied | 25% |

All three give the same direct timing record. A random sign flip half the time can also give the last line. The test distinguishes the responses but cannot tell a hidden record from that random disturbance.

![All three devices preserve the same times. An interference measurement reveals their difference. The guarantee from one equal superposition deteriorates as the number of slots grows.](tail.png)

## A picture that works even with an unseen recorder

Now reserve eight time slots for the late packet. Send a photon into each slot separately to check that it always comes back in the right slot. Suppose these checks are perfect. Prepare one more pulse spread equally across the eight times. Undo that preparation at the output and measure how often it returns to its original port.

**If this last return is 99%, every late pulse has at least a 96.03% chance of returning to its own matched port.** This holds even when a reference system is kept outside. Two opposite shifts of phase reach this worst case exactly.

Draw one unit arrow per slot to show what the detector and its surroundings keep of that slot. The equal pulse measures the length of the average arrow, squared. Another pulse can put different weights on the arrows. How close can its weighted average come to zero? Two arrows leaning away from the rest in opposite directions are enough to cause the greatest possible damage. The [proof](tail-proof.md) works in arbitrarily many dimensions. It extends the familiar picture for phase errors to unread records.

## What silence buys us

If an earlier receiver truly cannot affect the later modes, standard quantum mechanics already preserves the late one-photon component. An early photon can still go undetected. In that case the remaining field can be empty. If the receiver has a memory that can interact with later waves, the extra interference check matters.

The ideal bound is much easier to state than to test. The [proposed finite check](tail-proof.md#counting-test) requires exceptionally small failure rates. With one error per million inputs in each of two calibration cells it qualifies only about half the time. A simulated loss of one part in ten thousand was enough to disqualify the device. Counting only successful returns would hide the problem.

This is an inference **within** quantum theory. It helps distinguish timing from a full description of the wave after silence. It assumes a single excitation, linear quantum evolution and the usual probabilities. It supplies no mechanism for one particular outcome.
