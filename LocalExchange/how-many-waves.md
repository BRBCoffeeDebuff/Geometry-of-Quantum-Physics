# How many wave components does the motion need?

[Research index](README.md) · [Earlier guide on timing](two-clocks-one-route.md) · [From a pulse to a record](../ONE_PULSE.md)

A signal enters through one arm and finishes in the other. You can stop it partway through and mix the arms to measure their relative phase. How much can you learn about the trip if each launch gives only one answer?

**With two stops to choose from, an unresolved partner can be invisible. With three, you can sometimes prove that a pure two-component wave would have to move too fast.** This takes a trusted speed limit, a repeatable experiment and known endpoints. All the numbers below come from proofs and simulations.

## Try three measurements

Choose the stopping time randomly on every launch, independently of the preparation and controls. Set the relative phase of a balanced mixer according to the table. Give one exit the sign $+1$ and the other $-1$. A mean sign of .30 means 65% positive. Stop each signal only once.

| Where the signal stops | Mixer phase | Example positive fraction | Mean sign |
|---|---:|---:|---:|
| Early | 0° | .65 | .30 |
| Middle | 45° | .50 | .00 |
| Late | 90° | .65 | .30 |

Add the outer means and subtract 1.34907 times the middle mean. This gives **.600**. Under the timing specified below, every mixture of pure two-component motions scores at most **.4243**. Even allowing the phase and speed to vary between launches cannot close the gap.

![A four-component wave and the three measurements that distinguish it from speed-limited pure two-component signals](thirdclock.png)

## Why a partner helps

Picture a globe. Its poles mean all the signal is in one arm or the other. On the surface, latitude determines the balance and longitude gives the relative phase. Motion on this globe is motion of the **state**. The clock measures elapsed laboratory time. Neither coordinate is an extra physical direction for light to travel in.

The early reading rewards pointing east along one axis. The late reading rewards a turn through a right angle toward another. The middle reading penalizes pointing along the diagonal between them. A pure two-component wave must stay on the surface, and the clock gives little time to turn.

An unresolved pair of modes lets the visible signal pass through the center of the globe. The full four-component wave remains pure. With one extra coordinate that measures how mixed the visible signal is, the same distance calculation works. The [explicit program](thirdclock.md) specifies four successive drives. [The exact curve](middlepurity.md) tells how much mixing the three readings require.

For the example set the maximum speed in ray angle to one by choosing time units. Allow .785398, .152346, .152346 and .785398 units between the start, the three possible stops and the end. Ray angle is half the angle on the globe. Calibrate a bound on the drive strength throughout each launch. Average power is insufficient. Without the speed limit a pure two-component motion can fit the same three numbers.

## Where shortest distance still helps

* [Changing clocks](clockbypass.md) and poor source contrast can look alike. A randomly interleaved bypass can separate them under stated symmetry assumptions.
* [Two ordered readings](orderedarc.md) constrain travel on a fixed arc. [Three readings](onecrest.md) can conflict even when every pair agrees.
* [Allow each launch its own meridian](freeazimuth.md). Two different analyzer phases can still rule out every shortest path. [The exact minimum detour](longerturn.md) for one example is only .01753 radians.
* [With two stops](mixedturn.md), two suitably weighted pure motions can copy both visible states and all consecutive distances of a mixed motion between the poles. The third stop makes a genuinely different test possible.

## What would a real experiment establish?

First check independent limits on generator strength, switch timing, input and output alignment, mixer calibration and sign errors. Keep time stamps and missing events. In the [loss simulation](middlepurity-loss.csv), discarding a tenth of negative outer readings caused **19,999 false rejections in 20,000 runs** at a valid boundary. Keeping all launches gave zero in that check. The [smaller test](thirdclock.md) targets the pure two-component model. The [larger test](middlepurity.md) targets a particular intermediate purity. Preselect one or adjust for testing both.

A high score constrains the visible state on individual prepared paths. Randomly changing the partner basis can erase entanglement in the averaged state while preserving all visible results. The test alone cannot certify that entanglement, locate the partner, or count its exact dimensions.

Ordinary quantum mechanics predicts these readings by rotating four complex amplitudes and summing probabilities over the partner. A classical wave experiment can sum intensities over unresolved modes. Geometry is useful here because one inequality covers an entire class of possible drives. It still assumes the state space, the speed calibration and the detector rule. The result supplies no universal unit of action, irreversible click, or necessity for a holographic description.

[Next question in the plan](../RESEARCH_PLAN.md) · [Programs, protocols, checks and running record](README.md#research-record)
