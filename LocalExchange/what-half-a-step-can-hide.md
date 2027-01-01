# What half a step can hide

[One pulse](../ONE_PULSE.md) · [Previous guide](how-much-or-how-often.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**We have a conditional route from a geometric comparison to both the size of a payment and which pad receives it. The explanation is incomplete.** The central assumption is an exact balance between two measured costs. A passive splitter has yet to explain why a real detector should attain it.

Imagine feeding a detector one and a half units each time. It can pay one, save a half, pay two, and repeat. Each payment is whole. The incoming amount is fractional. A store holding half a unit makes all the difference.

![Payment schedules and the capacity needed to hide a fractional supply](smallstore.png)

## The argument in four moves

1. **Turn the splitter.** Run the same train repeatedly. Change the splitter on just one launch, scanning from all left to all right. Do this for each position in the train. Compare how far the probability distribution of the recorded train moves with the fluctuations of the two deposits on the chosen launch.
2. **Ask what happens at optimal efficiency.** The product of these two costs has a lower limit. At equality their ratio identifies a common action step. With a finite bound on the amounts, earlier work [44E](../OpticalStates/divider-proof.md) and [44F](../OpticalStates/changing-proof.md) forces both pad readings onto that lattice. Equality is an extra assumption.
3. **Account for storage.** Supply the same positive amount each time. If the store holds less than half a step, the interval of possible payments can contain at most one whole number of steps. Every launch pays that number. Over $n$ launches the supply and the common payment differ by at most the storage width divided by $n$. In arbitrarily long trains the two agree. The [proof and exact capacity thresholds](smallstore.md) also cover larger stores.
4. **Keep earlier readings fixed when turning a later knob.** The same angular comparison then fixes the count going to each pad and its independence from previous outcomes for a fixed preparation schedule. A one-step supply gives one full payment in one port with the standard squared-amplitude probabilities. A [counterexample](smallstore-late.csv) matches the angular comparison while the earlier plus rate changes from 63.7% to 84.7% with the later setting. The condition on earlier records matters.

A shorter way to obtain these statistics is to start with a definite photon number and use the ordinary beam-splitter rule. The geometric argument asks what would make the statistics necessary if the meters could report any nonnegative amount. It has identified a testable set of premises. It has yet to reduce the number of independent physical assumptions.

## The shortest test worth trying

[Randomize the splitter fraction and weigh the two pads](weighthesplit.md). Choose the candidate step independently. On each launch enter the two readings in those units. An exact angle optimum requires the following score to average to zero,

$$
 \frac{6xy+(x+y)(1-x-y)}{(2+x+y)(3+x+y)}.
$$

Changing 30% of single payments into two independently routed halves leaves both pad means intact. It raises the average score by .0125. The simulation with 200,000 launches gave .01238. A wrong port law can still pass, so test the routing probabilities separately. A binary click does not weigh a deposit.

## What else can be learned from the past?

* [The running midpoint](runningmiddle.md) gives an optimal worst-case forecast of excess payment using only visible history and a storage limit. Even when the average is correct, persistent fluctuations become partly predictable. This does not predict the winning pad.
* [The angle of a recorded history](pastangle.md) explains why independent choices can follow from perfect calibration. At 1% calibration error, averaging the distance condition over histories permits guesses correct 84.72% of the time. A fresh qubit measured after each history limits the success rate to 59.95%. This is a distinction between mathematical assumptions, with no measured departure from quantum mechanics.
* [Testing all settings](ask-the-other-question.md) ruled out the earlier fixed funding rule, even with information about the input. [Testing the two raw deposits](how-much-or-how-often.md) showed why getting the probability right still leaves the amount undetermined.

## Where light, time and the boundary enter

The [boundary construction](../ActionScale/boundary-proof.md) measures a distance between wave histories using a filling with minimum integrated squared slope. It supplies a continuous scale for wave action. The [two wave rotations](../OpticalStates/divider-proof.md) suggest which two statistical costs to compare. The missing link is physical. A distance between wave histories does not say that a measured amount generates a phase shift, or that a meter preserves all the information in the rotation. The boundary description has not established a shortcut through spacetime, a gravitational dual or a universal value for the action step.

**Next experiment on paper.** Hold the splitter and phase reference fixed while changing how the pads couple to a meter. Work out which of the two cost bounds survives a passive but noisy readout. A result that requires the desired meter law as input would leave the central question open.
