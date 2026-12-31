# 56O · The same average surface can hide two different kinds of noise

[Proof](phasebridge-proof.md) · [Checks](phasebridge-check.md) · [Literature and protocol](phasebridge-protocol.md)

Imagine an arrow drawn at each depth on the [sheet representing a light wave](../ActionScale/boundary.md). Its two components are the coefficients of one cosine and one sine. Fix two arrows at the ends of a strip. Fill in between them with the least possible squared slope, including the cost of changing across the wave. Suppose that in a random filling the **average arrow at every intermediate depth** lands exactly where this minimum places it.

Does that tell us how the arrow fluctuates? No. A Gaussian arrow with fluctuating length and a fixed-length arrow with random jumps of angle can have exactly the same conditional average on their common endpoints. They also have the same correlation at every separation when their mean squared lengths agree.

![The phase jump model follows the same conditional mean as Gaussian noise. Only Gaussian noise can put one component beyond the radius.](phasebridge.png)

Take unit radius. A single component of the Gaussian exceeds one in absolute value about **15.73%** of the time. The fixed arrow never does. And if all that changes is the size of Gaussian noise, the average surface with the endpoints held fixed does not change at all.

## A restriction that really does follow

On a circle, in a reversible model that forgets its starting phase, just one spacing for the midpoint test fixes the entire law of the phase changes, provided the test holds at every endpoint pair in the conditional sense. It gives the familiar Poisson kernel of a disk. The radius is still free. Ordinary continuous wandering around the circle fails that midpoint test.

This comparison uses a single mode and a rule along the sheet's auxiliary depth. The jumps are real in the simulated variable. They would be excluded by demanding continuous paths. A circle also cannot supply arbitrary imposed endpoint lengths. We have not constructed a second full theory of the electromagnetic vacuum. This is a failure of inference from a particular set of averages.

The [earlier reflection attempt](seam.md) joined disjoint regions of physical time and obtained a different distance. We keep those cuts distinct. The next question is whether a local, continuous rule for fluctuations selects the Gaussian, and what it would leave undetermined.
