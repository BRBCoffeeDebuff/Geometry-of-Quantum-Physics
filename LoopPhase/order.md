# 29D · How much can we learn from one wave?

[Plan](../RESEARCH_PLAN.md) · [Search and comparison](order-protocol.md) · [Proof and counterexamples](order-proof.md) · [Code and replay](README.md)

Make two copies of the same wave in the two arms of an interferometer. In one arm, slide the beam and then put it through a phase plate. In the other, reverse the order. Overlap the beams. If turning one phase knob makes a whole output go dark, the two shapes came back identical up to a phase. Try to do that for every size of slide and every strength of the plate.

**With perfect contrast at all settings, the phase has to count the signed area between the two orders.** This assumes that each control varies continuously, that two pushes along one axis add exactly and that the two arms implement the same lossless operations. A single prepared wave then suffices. Why? A small push leaves some overlap with the original wave. A loop that returned both shapes with different phase shifts would change that overlap. Lossless propagation preserves it. Repeating this reasoning in small steps connects the whole plane.

This recovers the push law assumed in [29A](loop.md) on the states the controls can reach. The phase per area still needs measuring. It may be zero. And a continuous range of perfect measurements is a demanding premise.

![A linear phase plate and one with a sinusoidal ripple agree at every whole step. A half step sends almost half of the second plate's signal into the dark port.](order.png)

## One extra measurement

Give the beam uniform intensity over one unit of width. Start with a plate whose phase increases by .90 radians over that distance. Now add a ripple with amplitude 1.20 radians and period exactly one width. Moving a full width takes every point to the same part of the ripple. The ripple cancels out of the order comparison at **every integer shift**, for every plate strength. Moving half a width instead takes peaks to troughs. At strength one, after correcting the expected .45 radians, the smooth plate leaves one output dark and the rippled plate sends **49.8746%** there.

In conventional wave optics, subtract the phases seen at each point and average their complex exponentials. Standard quantum mechanics gives the same fringe by taking the inner product of the two single-photon mode functions. Those are the shortest calculations for these two plates. The geometric implication is more general. When its assumptions hold we can predict every closed path made from the two pushes with **one** measured slope and **two** real control coordinates, without first reconstructing a propagation model. The same argument holds for classical complex waves.

## A finite use for the result

Choose a path with several corners and use the two-order comparison at the start and end coordinates of each vertical segment. Add the square roots of those dark fractions, then square the sum. That upper-bounds the dark fraction for the entire path after its area phase is removed. All that bound needs is a finite list of measurements and the trusted controls. The [proof](order-proof.md) includes errors, repeated visits to a corner, and a separate estimate if a whole continuous region can be calibrated.

For a six-push check with area .15625, here are the [numerical results](order-path.csv). The slope used for compensation is always .90.

| Plate | Full path dark fraction | Upper bound from corners |
|---|---:|---:|
| Linear | 0 within roundoff | 0 within roundoff |
| Ripple | .099565 | .147500 |
| Weak quadratic distortion | .000005239 | .000005748 |
| Plate switched off | .004936 | .004942 |

Even a small error everywhere on the original input can hide a large error on a specially prepared superposition. A further [counterexample](order-proof.md) passes a continuous scan of the entire available range and fails beyond it.

## Instrument and rejection rule

Prepare a heralded photon in the specified spatial mode with two balanced paths. Use image relays and calibrated masks so each order contains the same translation and the same phase plate. Interfere after subtracting the nominal phase, using an independent optical reference to fix its sign and unwrap the .90 slope. Independently measure the intensity profile, mask phase map, path alignment, pulse addition, detector efficiencies, background, multi-photon fraction, coincidence window and recovery time. A bypass and arm interchange test drift and mode mismatch. A classical beam with calibrated photodiodes could instead measure normalized power, with a separate noise model.

The single primary comparison is half a width at unit plate strength. Score a dark-detector hit within the fixed window as one even if the other detector fires. Keep no-hit trials as zero and publish all four outcome counts. The ideal probabilities for dark only, bright only, both and neither are $(p,1-p,0,0)$. The following illustrative cost requires independent heralds and an independently justified **total** absolute hit-rate error at most .01 for each model, including losses. In particular a nominally inefficient counter cannot be assumed to meet that budget. Use the [exact binomial design](order-cost.csv) only if it does. In eight trials, reject the calibrated linear model for two or more hits. Worst-case size .002691 or less, power at least .95963 against this large ripple. If zero or one hits, the stated ripple would give that result at most 4.04% of the time. A different ripple could evade this one extra setting. No other tests enter this decision.

## Independent checks and limits

The [solver](order.py) propagates the wave by Fourier translations and pointwise phases on an eight-width box. All tested shifts are grid multiples. The illuminated interval stays away from the boundary. Adaptive integration along the rays, a Bessel formula and a sinc formula provide independent comparisons with the [complex output](order-data.csv). The largest discrepancy at 1,024 cells per width was $1.59\times10^{-9}$ for the curved plate, above the $10^{-9}$ tolerance. Doubling to 2,048 reduced it to $3.97\times10^{-10}$. The [refinement record](order-path.csv) retains every resolution. These are deterministic calculations.

**Assessment.** We replaced an assumption about all states by an interference condition on one input. We still assume coherent linear evolution and two additive control axes. The area lives in the space of settings. Nothing here says light takes a shorter route through spacetime, that a boundary stores a new physical degree of freedom, or that one detector has to receive a fixed amount of action. The next question is whether information about the input could make a bounded control window sufficient.
