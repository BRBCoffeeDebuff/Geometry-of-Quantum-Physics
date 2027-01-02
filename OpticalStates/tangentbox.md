# Fixing impossible probabilities still leaves a problem

[49P · Plan](../RESEARCH_PLAN.md) · [Proof](tangentbox-proof.md) · [Independent check](tangentbox-check.md)

The previous [cubic](darkroots.md) showed where all three readers can go dark together. Can we draw a polygon around the dial, give the readers instructions for its corners and let each reader privately mix the nearby corners?

A plain polygon can assign negative probabilities. We tried changing just the combinations of corners around the six known dark settings. Hold each of those combinations dark for now, with all singles and pairs unchanged. The plan is to put back the very small physical probability using [seven local instructions](darkcube.md) later.

![An outer enclosure and the amount of dilution needed in a restricted finite model](tangentbox.png)

This removed the negative entries in the tested tables. But a reader whose sign can switch only once per half turn still cannot reproduce the modified table. For the example in the picture, an exact inequality requires at least about **2.04%** extra uniform noise in that auxiliary calculation.

The polygon corners are a calculation tool. A physical analyzer does not sit outside its circle. The new inequality tells us to abandon this particular combination of corners and switch rules. It gives no evidence against the quantum calculation or against all possible local responses.
