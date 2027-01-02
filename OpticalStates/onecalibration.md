# 57U · Can one calibration propagate to every detector?

[Proof](onecalibration-proof.md) · [Checks](onecalibration-check.md) · [Literature and protocol](onecalibration-protocol.md)

**Imagine we allow the meter to report any amount, including half a unit.** We know which input modes are full and which are empty. We can mix the modes freely before measuring them. If we leave some outputs untouched and remix only the others, the untouched outputs must keep their joint statistics. We also require nonnegative receipts and conservation of the calibrated total on each run.

These are demanding conditions. They still allow a classical meter to report the same fractional powers on every trial.

Now pick one output that receives 70% on average. Verify that it always receives either zero or one. Does this also settle what happens at every other angle, or even when several full inputs are mixed?

**Yes for four or more modes under the stated assumptions.** Every output now receives zero or one, and the correlations are exactly the familiar probabilities for independent occupied fermion orbitals in a Slater state. Only the one mixed output had to be calibrated as indivisible. The proof applies to a fixed prepared subspace, with all detector bases available. It does not assume hidden values for every possible measurement at once.

![A single coefficient controls variance for four or more modes. A three-mode example passes a 70 percent calibration but can still give half receipts](onecalibration.png)

## Why four matters

Fix one detector. At four modes there are at least three independent directions left. The usual theorem about consistent probabilities in three dimensions now applies even to the **joint** reading of that first detector and another one. This ties their fluctuations together. Once one mixed detector reaches its largest possible variance, all the others have to reach theirs. A bounded reading can only do that by taking the two endpoint values.

With only three modes we can fool the test. Prepare one full input and split its average among three outputs as 70%, 15%, 15%. A consistent model always pays a whole unit to the first detector or nothing. Yet on 5% of trials it divides the unit equally between the other two. The [construction](onecalibration-proof.md) specifies probabilities at every angle.

## What this adds to the surface picture

At a minimum the [turning surface](twoturnmatrix-proof.md) identifies a finite-dimensional subspace of outgoing waves. Instead of assuming the full fermionic counting formula, we can now conditionally recover it from requirements on receipts. The same subspace also allows continuous powers if the additional calibration is dropped. That negative result blocks an explanation based purely on the surface.

One price is substantial. Every direction inside the full subspace is already assigned one calibrated unit when measured directly, and every perpendicular direction is empty. This is an exclusion property. Two photons entering opposite ports of a balanced splitter need not satisfy it. Full access to temporal as well as channel modes can be much stronger than what an actual experiment permits. No value in joule seconds has been derived.
