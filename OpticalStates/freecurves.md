# What averages hide

[Argument](freecurves-proof.md) · [Screen](freecurves-protocol.md) · [Checks](freecurves-check.md)

Can we omit the assumed shapes of the [single and pair response curves](trineforce.md)? Partly. In the planar projection model the optimal average contrast is still $5/8$ at mean pair correlation $1/2$. Every optimal device treats the three readers equally and has zero average sign on a centered input.

But a device can favor one direction over another. The extreme example gives contrast $3/4$ horizontally and $1/2$ vertically. Another gives $5/8$ everywhere. Both are ordinary quantum devices. A single averaged score would miss this difference.

![One axis gains exactly as the other loses. Continuing beyond the allowed range gives a negative probability](freecurves.png)

To tell them apart, measure one pair on a centered input. Try both readers horizontal, then one horizontal and one vertical. At the exact optimum those two numbers determine **every** probability for every preparation and dial setting in the model. Values $1/2$ and zero select the isotropic table. With noise the exact inference needs stability bounds.

A simpler alternative is to demand the best contrast in the **worst** direction. Any imbalance reduces that minimum. This criterion picks the isotropic sign law without assuming its response curves. The choice of an optimization criterion is still a physical premise.
