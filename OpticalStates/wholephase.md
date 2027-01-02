# The shortest wave and the phase we can share

[Plan](../RESEARCH_PLAN.md) · [Earlier pulse](from-a-push-to-a-count.md) · [Pairs](phaseprice.md) · [Prior work](wholephase-protocol.md) · [Proof](wholephase-proof.md) · [Checks](wholephase-check.md)

A pulse has eight possible arrival times. Which wave loses the least light at the unwanted exit of a delay interferometer? Draw half a sine wave between zero endpoints. Each neighboring pair of amplitudes then differs as little as possible in total squared change.

Now try a different problem. Send **one unknown phase qubit** to a device distributing its phase to seven people. They each turn a dial and record a sign. Suppose the entire table of results can be explained by giving each person a hidden arrow and having them make independent random choices based on how their dial lines up with the arrow. How clearly can the original phase come through?

**The very same eight-point half-sine gives the answer.** It bounds the mean contrast at about 53.21% for seven receivers. We can build a quantum channel that reaches it. The unrestricted quantum limit is 57.14%.

![The smoothest pulse and the alternating coefficients for a phase bound have the same envelope. The curves separate at three receivers.](wholephase.png)

## Why does the shape recur?

Imagine turning an arrow successively by the hidden angles of the seven receivers, measured relative to the source. Include the starting point. This gives eight points on a circle. Draw the route in a random order.

The neighboring points remember the phase match we want to maximize. On average the points farther apart lose that link. The reason is testable. One phase qubit can put just one oscillation into a record when we turn the **source** through a full cycle with the instrument held fixed. A product of two or more arrows carrying the full source phase would turn too fast.

The squared length of any weighted sum of the eight points must be nonnegative. Give the points alternating signs so the neighboring contributions subtract. The best weights for making them subtract are the smooth half-sine again. [The proof](wholephase-proof.md) turns this drawing into the exact limit for any number $n$ of receivers,

$$R_n=\frac{1}{2\cos(\pi/(n+2))}.$$

In one problem the line counts times. In the other it counts how many receiver angles we have added. The common geometry comes from adjacent terms and two ends. It supplies no evidence for an extra physical time direction.

## What the surface has to remember

For three receivers let the phase dial match the source setting. A perfect copy would always give plus. The unrestricted quantum channel gives plus in 83.33% of trials. Requiring one set of instructions for all three receivers lowers this to **80.90%**, from **81.25%** if we check only the pairs. That last small difference is exactly where a joint test matters.

The best compatible state has a surprising description. Draw one shared direction from a finite set of offsets around the input phase. Give everybody that same direction. The instructions can explain every local reading of that state. A physical device can make the state without knowing the phase. It cannot generally obtain this very list by measuring the input and sending out the result. Measuring first caps the contrast at 50%.

A drawing on the output surface can therefore be a compact explanation of the readings while being a poor description of the inside of the device. This distinction matters for holography. The [implementation](wholephase-proof.md) requires carriers, a coherent interaction and a probability law. No fixed unit of action has been derived.
