# 43I · A curvature we can assign to two controls

[Proof](framecurve-proof.md) · [Calculations and detector](framecurve-check.md) · [Literature](framecurve-protocol.md)

Start from one reference frame. Make a tiny rotation about one axis. Return to the reference and make a tiny rotation about a second axis. How far apart are the two endpoints? A flat triangle supplies the first approximation. The correction measures how much the two rotations depend on order.

We can give this question a metric using the measured noise of the blank channel, after dividing out the [cost of the chosen pulse](../ActionScale/boundary-proof.md). With this calibration the [order sensitivity](repeatline.md) $\rho$ between zero and one gives a sectional curvature of $2\pi\rho$ in the internal group of transformations. The curvature formula for such a group is standard. The link to earlier work is that two measurements in [separated windows](separated.md) can fix its value under the line hypotheses.

![Two internal triangles have the same limiting curvature but their finite returns differ](framecurve.png)

Two examples have the same curvature $\pi$. In the first there are two equally weighted spin systems. In the second there are three unequal ones. A particular rotation brings the first frame back exactly, while some components in the second are still turned. The four-operation test gives a blank with probabilities 1 and .798545.

**Which geometry is this?** It describes the composition of internal changes. A whole rotation can leave a blank state untouched, and a common pulse shape can change as the controls compose. We still have to find the geometry of the states that a given pulse prepares. None of the distances here measures how far light travels in spacetime.
