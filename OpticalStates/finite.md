# 37F · Two pulses test what the meter reports

[Overview](chain.md) · [Calculation](finite-proof.md) · [Test and data](finite-check.md) · [Closest results](finite-protocol.md)

Imagine an energy meter with a continuous display. We want to find out if it reports a whole number of energy steps, even on an input we have never tested.

Use a source with known average intensity and a phase chosen uniformly at random on every launch. Run the same meter twice, first with the original distribution of pulses and then with a dimmer one. For one tone, make the amplitude half as large. The power falls by a factor of four.

## Two averages

Choose an independently calibrated candidate energy step. For a reading of $y$ in those units write down $4^{-y}$. A reading of zero scores 1, one step scores 1/4, two steps score 1/16, and half a step scores 1/2. Score a missing record as −1.

* At the original brightness, average the **squares** of the scores.
* At the reduced brightness, average the **scores**.

For an original mean occupation of two, subtract $2e^{-1.5}$ times the second average from the first and add $e^{-1.875}$. In the exact model this discrepancy cannot be negative. **Zero means the meter has the ideal energy probabilities on every represented input.** A finite sample can only put a bound on the discrepancy.

## Why this works

In the optical description a phase-randomized pulse has a known mixture of occupations. Dimming the pulse makes a high occupation less likely compared with a low one. After removing one common normalization factor, this change in probability is precisely $4^{-n}$ for occupation $n$. A correct meter should give that same number as its score.

The dimmer ensemble therefore lets us evaluate the missing cross term in a squared error. Every occupation contributes a nonnegative amount, and every occupation has positive weight. The [proof](finite-proof.md) explains why positivity then fixes the meter's predictions even on superpositions. The test works with the time-history filter at multiple frequencies too. Its depth makes the probability factor depend on total energy.

![Two bounded readout averages reveal rounding, lost events and other faults. An error on one highly excited level can be almost invisible.](finite.png)

A meter that rounds odd occupations to nearby even ones still gets the average energy right. Here it gives a discrepancy of **.0811**. A meter losing 20% gives **.0459**. The comparison can expose a failure without identifying its cause.

This is a conditional test, using reconstructed optical preparations and measurement rules, or conventional quantum mechanics. We have removed the [derivative and variance measurements](steps.md). The price is poor sensitivity to rare high levels. Even an exact pass says what the display reports. It does not tell us whether the original light survived, where its energy was stored or which of two equal-frequency ports received it.
