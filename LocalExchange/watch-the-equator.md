# What can we learn from one equator?

[One pulse](../ONE_PULSE.md) · [Previous guide](how-far-to-forget.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Consider a detector that reuses a wave as its private memory. Represent the relative strength and phase of two modes by a point on a sphere. If the point is north of the equator the detector reports A. Otherwise it reports B. Can two balanced answers be independent?

**A quarter of the states must go from north to south.** Counting how much can cross that one circle turns out to be much more informative than estimating how far apart nearby states can get in this example.

## Three proposed comparisons

| What we can independently check | What follows for the model |
|---|---|
| [How far nearby points can separate](equatorgap.md) | If distances at most double on each half of a 60° reset, AA must exceed the usual quarter by at least 321 parts per million. This guarantee would be hard to test. |
| [How fast points cross the equator](equatorflow.md) | If the speed varies with longitude no faster than the calibrated peak per radian, a 60° normal speed budget gives at least 32.15% AA. The estimate uses a different physical restriction. |
| [What happens during separate sections of the drive](shortprobes.md) | If the full answer changes, at least one section changes it. Matching the starting distribution and dynamics of each section gives a check without bounding peak speed. |

The middle comparison has a simple special case. If the crossing speed follows a sine wave around the equator, independent answers need a right angle of integrated peak speed. Nonlinear twisting away from the equator can make the same states cross back again. Counting every crossing then overestimates how many answers have actually changed.

![An oscillating drive can have the same crossing cost but erase its effect. Speed samples can miss a short high pulse.](shortprobes.png)

## What breaks the comparison?

Changing the controller between calibration and measurement mimics a difference. A brief pulse can escape a speed scan. A separate section can fail to reproduce the hidden state of a longer program. These are serious reasons to begin with a programmable oscillator apparatus. None of these controls has been verified for an actual photon counter.

## One system measured twice is a different experiment

For independent fresh inputs, quantum theory needs only multiplication of probabilities. When we measure **one** qubit, rotate it and measure again, the first reading prepares a new state. For a 45° turn the quantum probability of a changed answer is about 14.64%. For a 90° turn it is 50%. Twice 14.64% falls short of 50%. A passive hidden answer carried unchanged through the intervening check cannot explain these three pairwise rates under the same preparation and control assumptions.

That observation is established [Leggett–Garg physics](shortprobes-protocol.md). It makes the next geometric question precise. If reading a wave may rearrange its hidden state, what is the least movement needed to explain the second answer? Any answer will need to say where that intervention comes from and how it relates to a lasting detector mark.
