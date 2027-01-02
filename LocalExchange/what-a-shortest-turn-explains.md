# What a shortest turn explains

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-the-source-knows.md) · [Reproduce the studies](README.md#replay)

**We have a reason why one kind of shortest path gives the familiar two-component wave. We still lack a reason why a detector pays a fixed amount.** The difference is easiest to see by building a filter.

## A right angle with no room to spare

A wave has two components. Start with all the amplitude in the first and smoothly move it into the second. The most direct route has amplitudes $\cos\theta$ and $\sin\theta$, a right-angle turn. The relative phase can be chosen freely. Think of all these routes as meridians on a globe. The two poles are the pure inputs. The globe describes the shapes of a wave, with its common clock phase removed.

Now suppose the accepted directions of an apparatus depend on the wave shape. Imagine one direction accepted at the first pole that the second pole blocks completely. It must turn through at least a right angle. Suppose the largest angular change of any accepted direction, carried without internal rotation, is no larger than the change of the input. The input itself turns through exactly a right angle. The carried direction **has to take the shortest route**.

There is an extra payoff. Try every relative phase starting at that same pole. Smoothness requires the initial velocities for all those meridians to depend linearly on two real tangent coordinates. The right-angle condition makes those velocities equally long. Together these facts force a quarter turn whose square is minus the identity. In appropriate fixed output planes the transported amplitudes are precisely the input wave or its complex conjugate. [The proof and its exceptions](meridians.md).

This is a geometric explanation of a relation between preparations. It leaves the relative phases free. The parameter above is an angle in a space of waves. No observation here requires a physical path through an extra time dimension. Our earlier [time-history calculation](../TemporalPaths/minimum.md) still rules out selecting a single optical arm before recombination when doing so destroys interference.

## A way to break the explanation

Let a passive filter halve the first amplitude and preserve the second. Its surviving amplitudes have ratio twice the original ratio. Close to the first pole it doubles the angular change. Passivity alone cannot justify the key speed assumption.

![Angles before and after a passive filter, and a test using the second pole](meridians.png)

In a [70/30 example](meridians.md#what-fails-in-the-laboratory-model), the unfiltered angular model with four equally populated directions and degree two permits at most 65% transmission to a second test. The attenuator gives 81.58% **among survivors**. Only 47.5% make it to the test in that setup. We designed a score that includes every loss. The apparent improvement comes from selecting a different input ensemble.

## Where a whole number enters

A closed path of shapes can shift the phase of the returning wave. To measure the shift, compare the transported signal to an untouched reference. Draw a latitude and assign a phase in proportion to the area above it. You could equally use the area below with the opposite sign. If **one scalar phase proportional to action** must agree for either choice, then the whole sphere has to contribute an integer number of turns. This is [known mathematics](twocaps-protocol.md).

The premise matters. An ordinary optical field can be scaled continuously, and its normalized ray still picks up the same geometric phase. We already needed a conversion between phase and action to interpret the integer. Even in conventional quantum optics a phase measurement of a controlled cycle can separate two preparations at the same mean energy.

| Preparation | Real interference signal at half area |
|---|---:|
| Exactly one photon | $-1$ |
| Coherent pulse with mean one photon | $e^{-2}\simeq .1353$ |
| Same pulse with its common phase randomized | $e^{-2}\simeq .1353$ |

Each photon changes sign in the occupied mode, so the measurement averages the sign of even and odd numbers. This is a [controlled comparison of two operations on the whole pulse](twocaps.md), distinct from comparing ordinary field amplitudes. It does not explain why the photon number takes integer values.

## Does the boundary determine the interior?

A stronger idea allows an entire set of internal components to rotate while the two-mode shape changes. The component space can be different at each point on the globe. The rule for carrying vectors from point to point is a connection. Its curvature measures how much the components turn on going round a tiny patch, divided by the patch area.

* [If every local rate lies between zero and one reference turn](capfield.md), the apparatus splits into stationary components and components making exactly the ordinary turn. The derivation determines transport throughout the sphere, up to the choice of frame. It also predicts an interference average for pairs of loops under a quantified violation of the bound.
* [If only the total rate variance is bounded](midfringe.md), the maximum visibility halfway through an area sweep can still be calculated exactly. With a mean half turn and a budget .30, the ceiling is .64612 rounded up. Two groups already attain it.
* [If arbitrarily fast relative turns are allowed](manyclocks.md), 65 perfect sample readings can miss complete loss of interference between settings. Even a full trace need not reveal the motion of the internal axes.

The equality case is a restricted form of boundary reconstruction. The local bound supplies indispensable information about the interior. This is relevant to the project's [holographic question](../OpticalStates/curvature-and-time.md). It provides no evidence for a holographic spacetime or for a new carrier of action.

## What I would measure first

The [three-filter test](backfilter.md) uses powers or relative counts without sweeping a whole sphere. Let P and Q pass 25% from one to the other. Let a third filter pass 74.5% from either. Use equal illumination of the directions admitted by each preparation. Start from P, pass through Q and then P again. Count losses against the original launch.

| Model calibrated to those three readings | Fraction of the original signal that returns |
|---|---:|
| Ideal successive projections, arbitrary finite equal rank | 6.25% to 8.3911% |
| Reset each Q success into a direction shared with P, explicit example | 25% |

A single randomized comparison includes the first-pass calibrations in the count. The mathematical example is an instrument diagnostic. Both models can be described conventionally. No new physics experiment has been performed.

The [previous heat test](oneprogram.md) addresses the distinct question of energy supplies. [Sharing the starting reserve across two runs](carryover.md) makes the order matter but saves no launches. Keep that earlier test unchanged.

## What the geometry buys

| Question | Conventional description | Geometric account | Remaining input |
|---|---|---|---|
| How much passes a known filter? | One squared projection or trace | Constrains a family of filters, can force common angles | Which directions the device accepts and prepares |
| How faithfully does a loop return? | Trace of a controlled unitary | A sharp bound from the mean and a rate budget | The coupling and independently certified budget |
| What fixes one action payment? | A specified excitation and energy meter | A scalar loop gives integers in chosen units | The scale, selection of a sector and a physical record |

The simple geometric step is the forced right angle. The conventional calculation is shorter for known apparatus. We have no experimental departure from it. The next investigation will challenge the **equal illumination** assumption, starting with a common but biased source across the three filter measurements.
