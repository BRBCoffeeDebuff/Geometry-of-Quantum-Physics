# What can one fixed meter rule out?

[One pulse](../ONE_PULSE.md) · [Previous guide](when-one-turn-matters.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine one light pulse routed toward three meters. We give the central oscillator eight units of time to sweep past their frequencies. The nominal weights are 60/30/10. Measure the first port's change in action as a fraction of the calibrated input. A result between zero and one is possible. Keep those results.

**Suppose instead you see only exact zeros and exact ones.** Under the stated preparation and control assumptions, seeing at least 28 of each with no intermediate readings rejects the continuous sweep at the 1% level. You can keep checking as you go. You never need to know which hidden channel was closest.

![Two multipliers and an example with perfect and imperfect meters](onefraction.png)

## Why one meter tells us anything

The proposed device starts each launch with a random wave. Nearby waves cannot give arbitrarily different outputs in a fixed time. If some launches route almost everything to the first port and others almost nothing, there must be a region of intermediate readings. Geometry bounds how small that region can be.

For a measured fraction $Q$, the product $Q(1-Q)$ is positive between the endpoints and zero at either end. A [comparison on the space of wave states](manymeters.md) puts a lower bound on its average given the average of $Q$. A [straight line bound](twogroups.md) leads to a test with [two running products](onefraction.md). Use the products for every fractional or uncertain reading. Counting only the near-endpoints would invalidate the test.

The standard wave calculation predicts most first readings in this particular example are fractional. An exclusive assignment with the same mean of .34928 would be detected by 128 trials with probability .99953 under exact measurement. Uncertainty of half a percentage point around each endpoint reduced the simulated detection rate to about two thirds. None of this has been measured in a laboratory.

## How many instruments are needed?

| Question | Required readings |
|---|---|
| Can we challenge this continuous transfer law? | [One fixed fraction](onefraction.md), calibrated against input action |
| Are two different ports actually receiving some of the same input? | [Products between port readings](manymeters.md) and the separate center contribution |
| Can we estimate sharing without resolving every port? | [Two randomly grouped action sums](twogroups.md) and the center. Use the same group assignment on independent pairs to test the reduced bound. |
| Can the apparatus change between trials? | [Bounded memory](memorymeter.md) allows feedback. With .10 radians of calibrated drift, the exact count becomes 41 of each. |

## What would break the inference?

A thresholded click can disguise an intermediate amount. An instrument with enough memory can replay a sequence without looking at the wave. A disconnected port can leave action at the center. These are different failures, and the controls distinguish them.

**Where the full explanation stands.** This simplifies a test of the proposed receiver. Classical waves and conventional unitary propagation already predict its normalized fractions. Rescaling the incoming amplitude still changes the amount, and the model still needs an account of the permanent record. The phase comparisons have not established a shorter path for light through time or a physical holographic mechanism.

The next question is whether an independent energy measurement can distinguish a fixed amount arriving from the source from a fixed output supplied by the [receiver's own power](powered.md).
