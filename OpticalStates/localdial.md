# A zero on the dial requires more than a finite list

[Plan](../RESEARCH_PLAN.md) · [Screen](localdial-protocol.md) · [Additional search](localdial-zero.md) · [Proof](localdial-proof.md) · [Checks](localdial-check.md)

In our [quarter-turn test](twodials.md) each receiver had to respond like an arrow. Now let each have any local rule, even a complicated one. They may share a random instruction before the dials are chosen but cannot communicate once they know their individual settings.

On a grid of three angles per receiver, a short list fits perfectly. We can draw one of 18 rows, randomly assign its columns to the three receivers, then have each receiver read the sign at its own angle. This [table](localdial-rules.csv) gives exactly the quantum probabilities, including the occasions when only one or two signs are checked.

**No finite list works for the continuous scan.** This remains true when each receiver has unlimited private randomness. The reason is a single dark combination.

![Ordinary angle grids allow a finite fit. A joint zero has tilted contours. Background counts change the slope test.](localdial.png)

Set the three dials to 60°, −60° and 0°. The chance of three minus signs is zero. Nudge the first two dials. The way their changes interact is the important part. In the middle panel the contours tilt. The rate of change in one direction grows linearly with a small displacement in the other. The probability itself grows only quadratically. Any finite list compatible with the full smooth probability table would tie those two rates together much more closely.

This illustrates a hazard in the surface picture. A finite collection of measurements can appear completely classical yet fail to specify what happens between the settings. The full test concerns local responses for **all** angles. A nonzero background removes the key mathematical zero, so a claim of infinite memory from an ordinary noisy experiment would be unwarranted.

The proof leaves a question open. Could an unlimited supply of shared randomness, with sufficiently irregular local responses, work? Excluding a finite list does not settle Bell locality.
