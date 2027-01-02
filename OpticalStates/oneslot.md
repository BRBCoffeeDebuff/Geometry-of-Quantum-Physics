# Two recipes for one point

[Proof](oneslot-proof.md) · [Screen](oneslot-protocol.md) · [Checks](oneslot-check.md)

Take the [right-angle example](zeropair.md) and use one reader's question to label an input for the other two. There is a valid two-qubit state for **every** input. Their visible statistics vary linearly with mixtures. Could one device prepare them?

Mix the two horizontal endpoints equally. Then try the two vertical endpoints. Both recipes land on the same point. Every visible statistic agrees. But the unseen correlation of the two outputs on their perpendicular axes would have to be negative for one mixture and positive for the other.

![The two diameters have the same center but disjoint intervals of allowed invisible correlation](oneslot.png)

Thus the failure of a common device can hide in one number. There is no claim that the two recipes are physically distinguishable by the given readers. The contradiction is that **no assignment** of the missing correlation can come from one quantum channel. Adding a third reader who always flips a fair coin keeps this obstruction.

This explains why [averaging over orientations](phasecompletion.md) made such a difference. That average erases directional information. A physical boundary must remain consistent across the actual preparations.
