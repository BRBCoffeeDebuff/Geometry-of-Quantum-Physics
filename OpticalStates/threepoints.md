# 43Y · Three arrows and a fourth question

[Research index](README.md) · [Prior work and plan](threepoints-protocol.md) · [Proof and stability](threepoints-proof.md) · [Tests](threepoints-check.md)

**One average can determine an entire table, provided a particular geometry works for every four-setting comparison.** The geometry is a substantial physical assumption. The average is a calibration. Neither has been established here as a universal law.

## A test with only yes and no answers

Choose a preparation direction on the sphere of two-mode settings. Choose a second direction for a binary analyzer. How often does it say yes? We assume a stable continuous table with a perfect match when both directions coincide. For each pair turn the yes rate into a signed contrast. A certain yes gives $+1$, a certain no gives $-1$, and a fair split gives zero.

Arrange three settings around one great circle at intervals of 120°. This triangle is called a trine. Add any fourth direction. Imagine that, **for just these four settings**, every contrast is the dot product of two unit arrows. You can check this in data by testing whether the contrast matrix is positive semidefinite. The arrows could be different for a different group of settings and could live in more dimensions than the original globe.

Now rotate the triangle uniformly in every direction. The lowest possible average yes rate between its neighbors is **25%**. To see why, add the three imagined arrows and square the result. A smaller rate would make this square negative. At exactly 25% the square averages to zero. It must vanish for every orientation. The arrows close.

Project that closed triangle onto the fourth arrow. The three contrasts must sum to zero, however you place the triangle. This is where a known [trine theorem](threepoints-protocol.md) enters. On a sphere the only continuous functions with these sums are linear functions of position. Perfect self-match fixes the direction and scale. The result is the familiar qubit law

$$
 P(\text{yes at }t\mid n)=\frac{1+n\cdot t}{2}
 =\cos^2\!\left(\frac{\theta}{2}\right).
$$

Here $\theta$ is a separation of points on the state sphere. For real linear polarization it is twice the difference of polarization angles. This argument uses separate binary measurements. A simultaneous three-output trine analyzer has different probabilities.

## Try to fool the test

![A continuous law passes every triple and agrees at 120 degrees. A fourth setting exposes its failure.](threepoints.png)

The orange rule keeps the rate flat at 75% from 30° through 60°. It passes every comparison of **three** settings and gives 25% at 120°. The qubit prediction at 30° is 93.30%. Ask the fourth question 30° above one vertex of the triangle. The three orange contrasts add to $-0.3660$ instead of zero. Their projections cannot come from a closed triangle.

A second failure goes the other way. The gray curve comes from testing three copies and taking the parity of their answers. It has perfectly consistent arrows even on the full sphere. But it gives 43.75% at 120°. Geometry alone does not pick the single-copy rule.

## The price of the simplification

We eliminated the need to minimize a cost, choose an output phase or assign each output a qubit vector in advance. Instead we imposed a testable consistency inequality across settings and one ideal mean rate. An ordinary qubit calculation assumes the trace rule and evaluates it immediately. It is shorter when the apparatus is known. Our result constrains an unknown table from fewer kinds of calibration, though verifying the geometric premise everywhere is demanding. It predicts no individual outcome, irreversible record or unit of action. The numerical checks use simulations only.
