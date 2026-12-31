# How much energy must a moving memory have held?

[Plan](../RESEARCH_PLAN.md) · [Literature](movingmean-protocol.md) · [Proof](movingmean-proof.md) · [Tests and data](movingmean-check.md)

Imagine two receivers sharing whatever energy arrives. The amount may change from one launch to another. The energy can even move between the receivers during a measurement. We know only that the **average** amount supplied is at most one target unit and that each launch conserves its own total throughout the test.

Give the memory three tests, using fresh launches. Check a return without a delay. Delay receiver A and check for a relative quarter turn of path A. Repeat for B. The tests keep a reference for the two optical path labels and include any failures to return.

**If the three optical comparisons are perfect under the calibrated quantum model, each launch must have the same total.** On a definite input path, the full amount has to sit in its named receiver at almost every moment of the unperturbed hold. We can drop both the stationary-storage assumption and the previous ceiling on the energy of an individual launch.

## What the geometry does

For a particular energy, imagine starting a local delay at different times. The final wave changes, tracing a curve. The two choices of receiver give two curves. Their speeds depend on the energy available in those receivers when the delay begins. Giving each curve a separate budget would count the same energy twice.

With two carefully chosen phase references in the **calculation**, the curves give a lower bound on the amount needed to produce the optical responses. The average allowed energy is just enough. The only possibilities that use it efficiently enough are zero energy or the precise whole amount sitting on the right receiver. The optical observations also fix the average at the target, excluding the zero option.

![The common budget keeps the response below the available energy. A drive that changes the total can mimic the phase.](movingmean.png)

## What breaks it

In a second device, a fast drive mixes two energy levels during the intervention. The undisturbed mean can be just **1% of target**. The device borrows a large amount during the test and returns it by the end. Its final optical responses can be perfect. Measuring zero net work over the complete operation would miss this failure.

There is also a limit on timing. With finite accuracy the result controls a time average. The [brief exchange](during.md) can still hide a large error for a short time.

This gives a geometric reason why, **given these laboratory responses**, an assumed average can force a definite amount. It does not predict that a physical memory will have those responses. The quantum preparation and probability rule, an energy-conserving way to implement the local delays and a calibration at the target energy are all supplied. Any positive target works if we retune the clock. A universal unit of action remains unexplained.
