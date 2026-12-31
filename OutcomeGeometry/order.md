# 35S · When does an ordered scale become a ruler?

[Proof and failure cases](order-proof.md) · [Numerical record](README.md) · [Research plan](../RESEARCH_PLAN.md)

Imagine a meter that only tells us which energies are larger. Can splitting light repeatedly turn this order into equal steps? **Yes under a set of strong conditions.** The meter has to respond in the same way to a given energy, even if that energy came from an earlier split. We can drop the [earlier assumption](quiet.md) about how independent pulses combine.

## A pulse and a quiet monitor

Use one color of light. A filter diverts part of it. Record how often the diverted branch receives exactly zero energy at a given total. If two filters in sequence act like a deeper one and a quiet first filter leaves the same response, the probability of silence falls exponentially with depth. Its rate can depend on energy in an unknown way. Assume a larger energy always gives a larger rate.

[Compare two routes](retap.md). Divert part of the light directly, or split it in half and divert twice that fraction from one half. Suppose matching the fraction gives the same chance of silence. Repeat on the other half. This forces the **rates** to occur in whole steps. It is still possible to write uneven numbers in joules beside these steps.

## The missing check

Write **0, 1, 1.7, 2.7** against four equally spaced rate marks. Splitting the top one looks fine. The two middle energies add up to 2.7. Now take the smaller pulse marked 1.7 and do the experiment again. It sometimes splits into two copies of the first positive mark. Their energies add up to 2. That breaks energy conservation.

![An irregular energy scale passes at the top level but fails when a smaller level is split. More multiples narrow the ratio of payments at two frequencies.](order.png)

The [general argument](order-proof.md#one-color) repeats this check at every accessible smaller energy. Each new level must be one first step above its predecessor. That also fixes the binomial distribution of how much goes to each side. For a one-step pulse at a calibrated 70/30 splitter, the entire step goes to one side with 70% probability and to the other with 30%, assuming the same route comparison there.

## Can we compare different colors?

Suppose the filter responds only to energy at the same depth, regardless of color. Compare seven steps at angular frequency $\sqrt2$ with ten at frequency one. The first rate is slightly smaller, so the first energy must be smaller too. A payment of 1.47 relative to one would reverse that order. With just eight levels at each frequency it passes [every available order comparison](order-data.csv).

Checking all multiples would force one step to be proportional to angular frequency. A frequency exactly twice another needs only a comparison between one higher step and two lower ones. One universal proportionality constant would be left to measure. No numerical constant has been derived, and a device that responds separately to each color defeats the argument.

This is a conditional explanation of the **pattern** of energy readings. A meter with flat spots can [pass all the splitting comparisons](order-flat.csv) while paying different amounts. We have supplied an ordered, reproducible response, a geometric attenuation law, consistency between routes and the existence of energy records. A classical allocation of identical tokens and quantum optics both fit. Neither the existence of a single lasting outcome nor a physical shortcut for light follows.
