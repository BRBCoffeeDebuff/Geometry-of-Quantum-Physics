# What a list of detector settings can hide

[One pulse](../ONE_PULSE.md) · [Previous guide](painted-sphere.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**A finite list of detector settings cannot decide whether the second answer comes from fresh randomness or from this programmable geometric memory.** That includes a list chosen in advance with the actual setting picked at random after the memory has moved. The conclusion is specific to a two-launch test, with the first split fixed and a fresh starting memory for each pair.

## Try three settings

Set the first splitter so one quarter of the first pulses go to A. Choose the second probability from .2, .5 and .8. Two independent quantum inputs give AA rates of .05, .125 and .20. Fresh classical random numbers also give these rates. We found that one smooth deterministic motion of the private wave can give **all three exactly**. The same holds for any finite list.

The surprising part is how this fits our [earlier proof](polememory.md). We showed that one closed pair of smooth wave modes with a height threshold cannot match independent labels at every split from zero to one. Where does the disagreement go?

## The geometry of the missing difference

Represent the two wave modes by a sphere. Paint the initial top quarter. Let the paint travel with the reset. Each later setting looks at a different round cap at the top. The AA rate is the area that is both painted and inside that cap, divided by the area of the sphere. Independence requires exactly a quarter of the cap to be painted.

* [Round the ends of a strip](latitude.md). If the experiment has a smallest and a largest accessible setting strictly inside the endpoints, the device can hide the ends of the strip in the untested polar regions. A little added width pays for the missing paint. One smooth motion suffices across the whole accessible interval.
* [Require an analytic motion](onetongue.md). For a boundary that crosses each horizontal circle twice, an exactly constant width over an interval would exchange the two sides of the curve by rotation. That works only for equal areas. Even so, the discrepancies can be made arbitrarily small.
* [Mark the listed settings as rings](fixedmenu.md). Move a little paint across one ring, keeping all the others impermeable. A sequence of corrections puts the right amount inside every listed ring. The final motion can be analytic in the state variables. It is fixed before any actual choice.

![The correction fits the marked probabilities exactly but can leave a mismatch at other settings.](fixedmenu.png)

In the left example, a second probability of .30 was absent from the list. The programmed shape predicts about 105 more AA outcomes per million pairs there. This is a diagnostic for **that particular device**. A controller designed for a longer list including .30 could make the difference disappear there too.

## Three questions to keep separate

| Question | Finding |
|---|---|
| Can geometry reproduce the observed pairs? | Yes, given a continuous private state, a threshold and enough control of its motion. |
| Does it explain the pairs more simply? | The area picture explains why the test fails. The conventional product rule predicts the rates with much less apparatus. |
| What new measurement could matter? | Independently constrain the generator or measure the motion or its duration. More pairs at the same listed settings alone cannot distinguish these accounts. |

## Back to light, time and distance

The common phase operation gives the wave a geometry. We have been asking whether the available time limits the distance it can actually move through that geometry. Here the motion is on a sphere of **possible states of a memory**. Its angular distance has no automatic conversion into the time a light signal takes to cross a laboratory.

A useful next calculation is the least angular movement required to change the overlap at a specified split. An independently measured speed limit could convert that distance into a wait. A boundary or holographic representation of the wave still has to supply the dynamics and the readout. No new spacetime direction, fixed unit of action, source law or permanent single record follows from the present construction.
