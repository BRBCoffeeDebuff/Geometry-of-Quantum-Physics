# 55X · When two snapshots determine the phase rule

[Proof](twotimes-proof.md) · [Checks](twotimes-check.md) · [Literature and protocol](twotimes-protocol.md)

Start with a real wave whose motion preserves length. Each interval of the same duration applies the same linear operation. We look at the power in each two-component path on separately prepared copies, once at the start and once later.

Suppose every possible input has another representative besides a sign reversal with the same two power lists. Will the pair of snapshots reveal a common phase turn respected at **all** times?

**Yes, if the fastest possible rotation travels less than a quarter-cycle between snapshots.** At exactly a quarter-cycle the guarantee fails. Without a speed limit, an exact comparison at a time drawn from a continuous interval still works with probability one for a fixed machine. Finite errors make that last statement much less useful.

## A device that fools both snapshots

Think of four channels. A continuous rotation gradually exchanges their contents and reflects one quadrature in the part being transferred. At the end of the exchange all four emerging wave components turn backwards together when we turn the input phase forwards. Every final power stays fixed.

Halfway through, the transferred and original parts coexist. One turns backwards and the other forwards. For a particular input and its quarter-turned version, the first path receives **all the power or none of it**. The two snapshots cannot reveal this change.

![One interval hides the largest possible intermediate variation. A shorter calibrated interval gives an error bound.](twotimes.png)

## What the result buys

The [previous result](onepartner.md) gave a phase rule for a collection of readings. For sufficiently close snapshots, that rule must also govern motion in between, provided the time evolution is an autonomous real rotation. The wave can then be written in complex coordinates with the usual linear equation of motion.

The derivation still needs the indistinguishable partner premise, access to all real input directions, two components per path, a clock and a law for composing time intervals. The generator has units of frequency. Converting frequency into energy still needs a scale.
