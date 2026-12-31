# 57X · When does one fluctuation force equal amounts?

[Proof](commonheight-proof.md) · [Checks](commonheight-check.md) · [Literature and protocol](commonheight-protocol.md)

Imagine two steady inputs carrying a total of two units. We can sort them into any pair of mutually perpendicular wave shapes. When we do this within their occupied space, each meter reads a steady amount. **May the two amounts differ?**

Mix one shape equally with an empty one. Read the same output many times, retaining zeros and partial readings. Suppose its standard deviation is 0.5 units, as it would be if the meter jumped fairly between zero and one. Under the conditions below, that much fluctuation forces every full shape to carry exactly one unit. Even the possible outcomes of other mixers then follow.

Here is the catch. We need four or more independently accessible complex modes, exact conservation of a positive total, nonnegative readings, a known space of steady modes and silence in the remaining directions. Any orthonormal sorting must be possible. Changing only the unused outputs must preserve the whole joint distribution on the ones we keep. These are substantial assumptions about the apparatus. They apply to simultaneous measurements within one setting.

## Why the dimmest mode matters

If one full shape carries little, mixing it with a blank leaves little to fluctuate. The surprising constraint is that the same absolute fluctuation scale applies to every choice of shape. One can keep one output fixed and turn all its companions. Conservation ties their correlations to the variance of that fixed output. The geometry of all these possible turns makes the scale common.

Let the total be $L$ and the number of full modes be $d$. Twice the standard deviation at **any one output** gives a lower bound $b$ on every full amount. With $d-1$ other full amounts to pay for, the most any one can have is $L-(d-1)b$. If $b=L/d$, both bounds meet. If two full modes have total 2 and $b=0.98$, every full reading lies in $[0.98,1.02]$.

![The sharp upper bound for two, three and five full modes, and a dim and bright pair with the same standard deviation](commonheight.png)

**A tempting shortcut fails.** Start with 1 and 1.6 units. The dim input can give exactly 0 or 1 after mixing with a blank. The brighter one can give 0.3 or 1.3. Each of these two experiments has spread 0.5. One perfect all-or-nothing test at an arbitrary input leaves room for unequal full amounts. The average full amount here is 1.3, so the decisive spread would be 0.65.

## How much has this explained?

[57U](onecalibration.md) fixed equal full amounts at the start. We can now infer them from a single *maximal* fluctuation, if the rest of the apparatus meets the conditions. The resulting joint probabilities are familiar from a filled set of fermion modes. Ordinary wave power also satisfies the starting conditions, with zero spread. Two identical photons can violate the steady-mode assumption by bunching after a rotation within the occupied space.

This calculation gives no mechanism for maximal fluctuations. Multiplying all readings by four preserves the entire argument. Neither a universal value of action nor the writing of a permanent mark has been derived.
