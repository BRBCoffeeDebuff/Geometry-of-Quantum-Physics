# When two pulses are close

[Research plan](../RESEARCH_PLAN.md) · [What a clock hides inside one tick](inside-a-clock-tick.md) · [Reproduce the calculations](README.md#replay)

Imagine a slow flash whose peak arrives a little early or a little late. You know its shape. You have two ways to look at it.

* An ideal reader of a classical wave gets two exact brightness readings. Watch the flash at the beginning and end of the interval. The earlier the peak, the brighter the first reading compared with the second. The ratio locates the peak, even for a very dim flash.
* A quantum receiver gets one photon with this pulse shape. Even the best measurement can have little more than a fifty-fifty chance of telling the two possibilities apart.

![Two readings locate the peak. A one-photon measurement has a different limit.](closepulse.png)

For the [band-limited example](closepulse.md), a four-picosecond difference gives the single-photon receiver a best success rate of about 50.12%. The exact classical reader succeeds every time. Just 1% variability in the two intensity readings made the simulated reader almost useless in the more demanding task of identifying which timing grid was used. Knowing how close the waves are does not by itself tell us how accurately a detector can read them.

## What would make the geometry predict a rate?

Use two wave components of fixed combined strength. A point on a globe describes their relative strength and phase. North means the first component alone, south means the second alone. Equal-strength combinations lie on the equator. A phase change moves the point around a latitude.

Choose two different points. Draw the arrow from one to the other, then draw a diameter parallel to it. The ends of this diameter give two more pulses. Each of two lists contains one original pulse and one of the extra pulses. Give the pulses the weights that make the lists balance at the same point. On each launch send only one pulse, selected at random.

![The two lists balance at the green dot. The shape can be rotated anywhere on the globe.](turnthepair.png)

Now make one physical assumption. For the event we choose to count, the two lists give the same frequency in every orientation of this diagram. The [rotation proof](turnthepair.md) shows that the event probability must then be a constant plus a slope on the globe. If a detector is certain to fire at the north pole and certain to stay silent at the south pole, the rate at height $z$ must be $(1+z)/2$. That is the familiar squared projection rule.

Ordinary quantum mechanics gives the equality between the two lists immediately. The work here is to identify just how much of the probability law that equality already contains. An instrument that responds to fine details of individual pulses could violate it. Why a physical detector should respect the equality remains open.

## Could a wait do the same work?

Two colors turn relative to one another as time passes. We found that [one precisely chosen wait](onewait.md), used directly and then between two mixers, could force the same law in an ideal mathematical experiment. The first comparison allows just a sinusoidal dependence on phase and an arbitrary function of height. The second comparison fixes the height function.

The design failed its accuracy test. A smooth rate could depart by **2.5 percentage points** while the predicted disagreements in both checks stayed below four parts in a hundred million. Its small ripples almost repeat after each turn. This rules out using the exact result as a guarantee under finite errors unless something limits how quickly the detector's response can vary.

## A smaller check that survives errors

Use [five reference pulses](fivepulses.md). Three positions on the equator differ by one third of a cycle. A mixer and a quarter cycle of waiting connect the other two. Include the target pulse itself in a new list comparison. If the true list rates differ by at most one percentage point, the error of the prediction from the five reference rates is at most **1.71 percentage points**, assuming the intended preparations and exact reference rates. A perfect test of six target pulses can still miss a large deviation on a seventh.

## What is left to explain

We have a conditional explanation of the shape of a probability law. We have not derived its physical premise or explained why a given launch leaves a particular mark. The globe describes wave settings, ordinary time changes their relative phase, and the model fixes the total action externally. There is no evidence here for a shorter route in spacetime, a new unit of action or a departure from quantum mechanics. A hidden plan for each individual outcome can violate a mixture equality even when all the measured averages satisfy it. The next question is how much disagreement such a plan must hide.
