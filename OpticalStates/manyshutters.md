# 45H · How much light is left for the experiment?

Two spare paths can each cancel the wave arriving at the left detector. That makes a useful [test of coincidences](doublezero.md), but those paths consume much of the available light.

Divide the target into 64 equal paths. Now make each spare path just strong enough to cancel **two** of the small paths at the left detector. We can reuse the same two controls for every pair. With both controls blocked and all target paths open, **93.94% of the input** can reach the two detectors. Each receives half that amount.

If every target pair has zero chance of a double report, the full set has zero chance too, provided the probability of that joint event has no contributions involving more than two paths. This uses a [known counting identity](manyshutters-protocol.md). It allows us to work inside one apparatus without assuming different circuits have the same outcome law.

![Increasing the number of paths boosts transmission but amplifies errors in the small measurements](manyshutters.png)

**There is a price.** Sixty-four paths have 2,016 pairs. An error of one part per million in their average can become an error of .002016 in the full chance. Randomly sampling pairs saves us from checking every switch setting, but the required precision remains demanding. One concrete test of the counting inequality needs more than 600 million launches by our conservative design. Directly distinguishing the two specified light sources takes only 1,000.

The real issue is what we want to learn. Testing a familiar source is easy here. Establishing a relation that must hold for an entire class of hypothetical detectors is much harder. This particular geometry also cannot reach perfect transmission at finite size. The next design tries using the controls themselves to build the bright signal.

[Proof and failed control](manyshutters-proof.md) · [Numerics and budgets](manyshutters-check.md) · [Plan](../RESEARCH_PLAN.md)
