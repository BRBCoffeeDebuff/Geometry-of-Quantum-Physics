# What to keep between readings

[One pulse](../ONE_PULSE.md) · [Previous guide](what-the-first-click-changes.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**A written record can lose something that a single qubit preserves.** We can say when that happens in a simple optical problem, and what to count in a test.

Imagine two pieces of one light pulse arriving a moment apart. The sender picks one of three phases, equally spaced around a circle. Both pieces have the same phase. An ordinary intensity reading of either one by itself tells us nothing. With a reference wave we can probe the phase through interference.

## A question with three possible answers

Ask the receiver to name **one phase it can rule out**. If the sender used phase 0, either 1 or 2 is a correct answer. Agree to count every mistake and every missing report. At half a photon on average for the whole pulse, divided equally, the predictions are as follows.

| What passes between the two operations | Chance of ruling out the actual phase |
|---|---:|
| Any amount of ordinary data, no quantum link or shared entanglement | At least 0.2237% |
| A bit and a qubit with the [specified ideal operations](onequbit-gates.csv) | 0 |
| The same circuit with its qubit measured in the storage basis and the answer discarded | 13.2546% |

These are calculations. In a [proposed test](pulsecut.md#an-error-count-with-a-numerical-floor), at most one error in 2,992 independent trials challenges the first model. This requires controlling the error-rate uncertainty to 0.002 percentage points, concealing the preparation label, and knowing what other connections the receiver has. An ordinary optical delay that preserves the wave already changes the first model. A large error in a prototype could simply mean an inaccurate operation.

![Which answer is wrong on each preparation and what changes when the memory loses phase](onequbit.png)

## What geometry adds

We also asked a more demanding question. How much do the three distributions of **all** detector records overlap, averaged over pairs? Smaller is better. Clever classical control helps. A [weak first probe](softstart.md) that leaves every candidate possible can beat every policy limited to cancelling one candidate exactly at each step. A small probe changes which comparison deserves the rest of the pulse. Its benefit starts in proportion to the field amplitude, while it spends energy in proportion to the square of that amplitude. Loss can wipe out this small advantage.

There is a limit to this approach. Let the receiver make **any** measurement on the first piece and send the complete record on paper. With both pieces nonempty, it can match the best joint score precisely when the first piece has at least $2\log(2)/3$, about 0.4621, mean photons. At that point it can already exclude a phase and leave only a binary comparison.

Below that threshold, one proof comes down to a drawing. In a dim pulse, an optimal final answer has one of four possible shapes. A first reading that keeps all the needed information would require the remaining wave's complex overlap to lie on a straight line. Instead the overlap traces an [arc](pulsecut.md#an-early-result-would-have-to-lie-on-a-straight-segment).

![The incompatible arc and chord on the left, and the cost of reading an early part of a brighter pulse on the right](pulsecut.png)

## How the qubit helps

The receiver knows the question in advance. It can change the relative weights of its possible answers while keeping their sum correct. Each change lets it reduce the number of coherent levels it carries forward. A classical label records the branch, and a qubit carries what remains of the three-dimensional input.

The [general argument](onequbit.md#why-one-level-can-be-removed) applies to any known finite-dimensional input subspace, even one containing entangled states. If its dimension is $d\ge2$, the most quantum memory ever needed between parts is $d-1$ levels for one fixed finite measurement. [Examples force every one of those levels](onequbit.md#a-family-that-forces-the-bound). If the question can be chosen after the first part is gone, the saving can disappear. Unlimited ordinary data and arbitrary local operations are substantial assumptions.

## Where this leaves the larger idea

A time history has a useful [boundary description](what-one-delay-fixes.md). The minimum over its interior extensions gives a continuous action. The calculation here concerns which aspects of an earlier wave must survive to predict later readings. It uses the geometry of state overlaps and positive operators. It supplies no evidence that light travels a shorter physical path or that a wave history literally occupies a holographic space.

The geometry simplifies two arguments inside quantum mechanics. It has yet to explain why a physical source supplies a universal action step, how one event becomes irreversible, or why a boundary would implement the required operations. The next concrete check is to replace the ideal phase reference with a finite one and conserve total photon number in the measurement. An unseen supply of phase information could be doing part of the work.
