# 53J · How much can a nearly isolated detector drift?

[Proof](almostalone-proof.md) · [Checks](almostalone-check.md) · [Literature and protocol](almostalone-protocol.md)

Suppose two checks of a known route nearly always name the correct port. Suppose also that no port responds much when we change only the other outputs, and very few launches are missed. How close must the readings be to the usual wave prediction?

Add the average calibration error, the worst missing fraction, and the sum of the individual ports' worst drifts. **A total below one part in ten thousand guarantees less than 4.71 percentage points of error for every group of records** under the stated model. The bound is conservative. Even with perfect routing checks the largest error can be proportional to the square root of the drift budget.

![Small worst-case drift gives a quantitative guarantee, but a fault concentrated near one setting survives averaging.](almostalone.png)

Average drift is a different story. A continuous reader can malfunction only when the first beam is almost exactly half the total. At the center of this narrow range the first port always lights up. We can make the error almost invisible on a random scan while keeping that 50 percentage point fault.

This is a mathematical precision requirement. Verifying such small **worst** effects using finitely many settings needs an independent account of how the apparatus changes between settings. The result does not show that a real experiment meets the requirement.
