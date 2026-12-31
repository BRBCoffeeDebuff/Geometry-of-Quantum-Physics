# Weighing stored light with random phase shifts

[Plan](../RESEARCH_PLAN.md) · [Literature](randomstrength-protocol.md) · [Proof](randomstrength-proof.md) · [Checks](randomstrength-check.md)

A clock hand can go around once too often and look right. The [previous counterfeit](shortmask.md) exploited this ambiguity even for very small turns. Now pick a fresh angle for every launch from one continuous distribution. Ask the returning light to match the expected phase at that angle. Record only pass or fail, including every loss.

**In a model with conserved energy during the hold, an independently known average budget and trusted phase controls, small enough average failure bounds both the amount in error and the amount in the wrong place.** We can allow the energy to move during storage. The bound concerns the undisturbed device at a randomly sampled time.

![A positive cost for the wrong amount and the limitations of a finite experiment](randomstrength.png)

## Why the trick works

Imagine a clock hand that also gets shorter as it turns. Extra revolutions now leave a trace. There is a precise way to calculate a shortening from a weighted average of ordinary rotations. The calculation extends a wave response from the real line into a half-plane. There is no need to build a clock that runs in imaginary time.

The instrument compares waves against a reference. It never directly measures that average rotation. The [proof](randomstrength-proof.md) bounds the missing information from the comparison failures. Squaring the length of the average wave in place of averaging the measured intensities would exaggerate the effect by more than fourfold in our example.

## The price

For the 49-path device and a cutoff at ten radians, expect about **130 misses per million** instead of zero. A possible bias of 200 per million swamps the difference. The simple half-strength test from [46V](shortmask-check.md) works better for this particular error. The general guarantee is much more demanding still.

The averaging law has no finite mean absolute angle and asks for either sign. Can we reconstruct the same interior information from a bounded interval of positive angles? That would remove an unrealistic control requirement. Even then the conversion between phase and energy is supplied to the instrument.
