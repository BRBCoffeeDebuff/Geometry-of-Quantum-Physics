# 46B · One acceptable answer at a time can still lead to an impossibility

[Plan](../RESEARCH_PLAN.md) · [Previous question](keepwave.md) · [Proof](emptyrow-proof.md) · [Tests](emptyrow-check.md) · [Prior work](emptyrow-protocol.md)

**A table can give a sensible answer for every reference wave and still fail the simplest test with a second copy.** This matters because the last calculation assumed the light left by a filter had a description that was already valid in quantum mechanics.

Start with a wave whose strength is about .703 in calibrated units. The filter announces that the input was occupied on about 50.48% of launches. Now test the light left after that announcement. In the ideal calculation the chance of matching the original wave is again 50.48% among successful launches. The joint probability per input is the product.

I built another table that agrees on both numbers. It gives zero chance of matching the blank, has the right total area, has unit length in our return geometry and gives a probability between zero and one for **every** reference wave. At the opposite phase it predicts 50.48% again, while the usual answer is about 12.38%. Something is missing from our requirements.

![The false table and ideal state agree for the original phase. Mixing two copies of the false table would require a negative chance of two reports.](emptyrow.png)

Prepare two independent copies and combine them on a balanced splitter. Ask for exactly one count in each output. The false table requires **minus two ninths**. No apparatus could produce that frequency. Even asking only whether both counters fire would expose the contradiction for efficient counters.

## What to keep

The false table couples the empty input to a pair of excitations even though it says the empty input is absent. The splitter tests that particular inconsistency. Similar comparisons can test the link between the blank and each larger number. If all those event probabilities are nonnegative, the blank has no hidden contribution of this kind. The original match then fixes every other return, given the stated geometric and circuit rules.

This is progress on the assumptions used in [46A](keepwave.md). We need consistency of a restricted set of comparisons on two copies. Conventional optics gets the same conclusion more quickly from positivity of the state. The many-output comparison becomes expensive, and it still assumes an instrument rule for counting. It does not explain the origin or size of a count.
