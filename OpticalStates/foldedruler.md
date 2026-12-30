# 47T · A cheaper ruler made from overlapping waves

[Proof](foldedruler-proof.md) · [Checks](foldedruler-check.md) · [Search record](foldedruler-protocol.md) · [The requirement of a common step](alltotals.md)

Can two needles point to the same place and still tell us different things? A position reading would be ambiguous there. A wave reader can use the signs of the amplitudes. Multiply the two waves together at each point and add the products. If the positive and negative pieces cancel exactly, a suitable measurement can tell the two waves apart every time.

![Two waves whose products cancel, and preparation cost compared across spacings](foldedruler.png)

We want that cancellation for **every** pair of integer shifts. There is a useful picture. Draw the momentum distribution on a long strip. Wrap it around a circle, adding the weights wherever the strip covers itself. Every angle must receive exactly the same weight. Then all the rotating arrows, whether they make one turn or any whole number of turns, sum to zero. This is a familiar condition in digital pulse design.

## The price of the circle

Putting the weight as close as possible to zero momentum seems cheap. Cutting the strip off sharply would give an infinitely spread position cost. Instead let neighboring turns overlap a little and round the edges. We derived the equation for the least expensive way of making the wrapped weights uniform.

For two divisions between allowed inputs, in mean oscillator quanta above vacuum before shifting,

| Preparation and measurement | Cost |
|---|---:|
| Cheapest for reading position | .79846 |
| Vacuum reshaped to wrap uniformly, then a coherent test | .20290 |
| Optimized wave and coherent test | .16974 |

Even a retained partner cannot reduce that preparation price. At very close spacings the ratio of the cheapest coherent price to the position price tends to **one third**. This compares ideal measurements. The table excludes the cost of moving the needle, building the interference test and storing a definite result.

## Why it might fail

The whole construction relies on accurate shifts. Move by 2.1 in place of 2 and the ideal return test now says “unchanged” about once per thousand displaced trials. The measurement for the whole ladder also needs to resolve an unlimited family of waves. No finite run tests that capacity.

The conventional calculation takes the Fourier transform of the momentum probability at each allowed separation. The circle packs those infinitely many conditions into one local statement. It clarifies what the readout needs and still presumes the quantum projection rule. Nothing here requires a periodic physical time or determines an elementary amount of action.
