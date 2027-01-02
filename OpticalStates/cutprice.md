# How two marks measure a squared distance

[Protocol](cutprice-protocol.md) · [Derivation](cutprice-proof.md) · [Checks](cutprice-check.md)

Put two points on a ruler of length two. Drop two marks independently and uniformly. If the points are half a unit apart, each mark has a one-in-four chance of landing between them. The chance for **both** is one in sixteen. Multiply by the ruler length squared to recover the squared distance, here $1/4$.

![Area of the square and a partition into pairs of intervals](cutprice.png)

Suppose two readers each know only their own point. Split the ruler in half, then split each half again. Eventually the marks land in different halves of a common interval. Tell both readers just which interval that was and who should check the higher mark. They can now generate their own marks independently in the indicated halves. No one needs the other point. The random choice of who checks which end costs a factor of two. The diagonal left white in the picture shrinks away with finer splits.

Three squared distances supply the main part of our rare three-reader event. Small extra terms account for the curvature of the phase circles. Including these costs about **1.882 per thousand** per row of the repair, more than the [previous 1.6](realends.md). An independent search needs to verify that the table can spare more. The quantum calculation takes the expectation of three projectors directly. The ruler makes one piece of the classical explanation easy to picture while leaving the overall simulation considerably longer.
