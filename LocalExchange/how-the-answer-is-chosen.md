# How the answer is chosen

[One pulse](../ONE_PULSE.md) · [Previous guide](when-two-pulses-are-close.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine turning an analyzer until 70% of the light reaches one side. With identical single photons, the corresponding result is a 70% chance of a count on that side in an ideal experiment. **Where did one particular count come from?** The number 70% alone cannot answer that.

## Three recipes, one rate

Draw a dot on a globe for the analyzer. Its height goes from −1 to 1. At height .4 the usual overlap rule gives .7.

* Draw a horizontal cut at random. Call it yes if the dot is above the cut.
* Paint one tilted hemisphere yes. Pick its direction by drawing a point uniformly on a disk and lifting the point to the upper half of the globe.
* Keep only the horizontal cuts near the poles. Replace the rest by hemispheres with a different distribution of tilts.

All three can give .7 at the example dot and the right answer at every other dot. The first recipe takes one comparison. The second respects the natural requirement that reversing the analyzer just exchanges the names of its outputs. The [third](hiddenplans.md) wins a mathematical competition for the closest straight-line descriptions of the hidden rules. Changing what counts as a good description changes the winner. And if every fitted rate has to be a probability with [the correct average at both poles](validfits.md), the competition disappears.

## A cost we might actually measure

Start two classical detector pads with the shares from a polarized field. Require that the entire amount end up in one of them. Moving the smaller share into the larger one is the obvious way to do the least work of redistribution. At a 70/30 split that means moving 30%, and choosing the other pad would mean moving 70%. Here we count the amount moved. Electrical work would require a circuit model.

![The least geometric error and the least movement occur at different points. An input polarimeter can test the proposed efficient receivers.](movetheanswer.png)

The [two-pad calculation](movetheanswer.md) holds the answer frequencies fixed at every angle. It permits the incident field to fluctuate between trials. Choosing the fuller pad can then work at a mean transfer of 25%. The price is a specific reduction of the incident polarization along the preparation axis to two thirds. All the efficient compromises in the picture require a mean polarization below .819.

This is where a physical idea can fail. A polarimeter placed **before** the proposed redistribution could reveal a fully aligned wave. With that input the cheapest possible mean transfer becomes one third. Every direct rule ties. That observation would rule out the efficient fluctuating-field interpretation under its assumptions. It would tell us nothing about hidden variables defined to be inaccessible to that polarimeter.

## Where that leaves the larger question

A shortest change in wave coordinates can be useful for comparing light pulses. It does not specify the detector's resources. We put a whole unit into the calculation at the start and required a single recipient at the end. The choice of those conditions still needs an explanation. A boundary or holographic account would have to derive what the receiver holds, what can move, and why one irreversible record follows. Redrawing the sphere on a boundary supplies none of these steps.

The shortest conventional calculation is still the squared projection of two normalized vectors. A geometric account of the frequencies survives. The hidden recipes add assumptions and make no new prediction for a single ideal count. The next useful comparison is to use only incident polarization, actual transfers and measured response, dropping the arbitrary quality of a hidden fit.
