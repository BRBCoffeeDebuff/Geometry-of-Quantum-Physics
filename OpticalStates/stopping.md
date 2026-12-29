# 38P · Catching a photon and certifying an empty pulse

[Prior work and plan](stopping-protocol.md) · [Proof for adaptive records](stopping-proof.md) · [Optimal resonant schedule](stopping-atoms.md) · [Test](stopping-test.md) · [Checks](stopping-check.md) · [Short guide](chain.md)

Imagine sending one ground-state atom after another through a cavity. Stop as soon as an atom comes out excited. With resonant exchange, that atom has taken one excitation from the field. But if every atom comes out unchanged, when is it safe to certify that there was nothing there?

**Knowing an upper limit on the input makes a dramatic difference.** Suppose there are at most sixteen photons. An interaction tuned to absorb from one photon turns the atom through a half turn. With four photons it makes a full turn and the atom gives the energy back. Repeating that same pulse forever will miss four photons every time. With nine photons it makes three half turns, so the very first probe already catches nine.

Use a different duration for each of the numbers 1 to 16, skipping 9. With perfect tuning, these fifteen probes suffice, and no shorter list works in this model. At the first hit the atom has exactly one excitation. With no hit the input must have been empty **if the cutoff is valid**.

![Repeated identical atoms miss four and sixteen photons with certainty. Varying the duration removes all misses through sixteen. On a coherent pulse different orders finish with the same residual error.](stopping.png)

For coherent light of mean photon number eight, there is no hard cutoff. The redesigned sequence leaves only about $3.34\times10^{-12}$ probability per launch of missing a nonempty input. The identical sequence misses about 8.24%. Even the better schedule has a small positive error.

## Why letting rare trials take longer fails

An ideal detector gives a blank with probability $e^{-m^2/4}$ when the coherent amplitude is $m/2$. This falls extremely quickly as the pulse grows. Now mark just the blank records completed with a limited amount of interaction. Their probability can never be larger than the total blank probability. Later records can add probability, but they cannot subtract an early mistake.

For a large class of linear light–matter couplings a limited interaction also limits how rapidly its probability can oscillate as we vary the incident amplitude. A function with that limit cannot fall as fast as this Gaussian on both sides unless it is zero everywhere. Apply the same argument to each successively larger budget. **No completed blank can be produced by any finite branch of this kind in an exact detector.** Feedback and random waiting times do not change that conclusion.

One can still keep trying until excited. In the ideal infinite sequence every nonempty number state eventually produces a hit. An empty input never finishes. Calling an unending wait a blank gives the right limiting probability, without ever delivering the blank record.

## What this explains

The simple conventional calculation assumes the oscillator ladder and the atom's two levels, then rotates a pair of amplitudes through an angle proportional to the square root of photon number. This explains the schedule geometrically. It also tells us where the fixed amount entered. The atom already has that gap, and the interaction conserves excitation number.

The argument can follow a coherent **wave history**, even while the field is changing. It requires bounded coupling to the displaced wave on each finite record. An unbounded pointer, direct ideal measurement of the field or a different interaction can evade it. Neither the history distance nor the auxiliary surface used to compute that distance yet provides a universal action unit. All results here are mathematical or simulated.

[Pulse settings](stopping-recipe.csv) · [Miss probabilities](stopping-data.csv) · [Proposed measurement](stopping-test.md) · [Research plan](../RESEARCH_PLAN.md)
