# Can the geometry of a wave tell us when it arrives?

[Research plan](../RESEARCH_PLAN.md) · [One experiment](../ONE_PULSE.md) · [Previous guide](what-the-clock-spends.md) · [Proofs, data and replay](README.md#research-record)

Think of two exits from a box. Red light tends to go left and blue light tends to go right. You can measure the color preference of each exit with a steady beam. **Can those measurements predict what happens to a short flash?**

Try a flash whose brightness grows rapidly and then stops. Count how much has come out of the box before the cutoff, including light from **both** exits. The answer depends on the phases of the waves inside. Even without measuring those phases we can put a limit on how fast the box can respond.

## A drawing that predicts a time measurement

Use a wave analogue with two ranges of detunings, below and above the center frequency. Measure how often each range chooses each exit. The [calibration](thresholdlag.md) weights the frequencies in each range according to the incident flash. It gives two rows.

| Range | Left | Right |
|---|---:|---:|
| Lower | .99 | .01 |
| Upper | .01 | .99 |

Take the square root of each entry and draw the rows as arrows in a plane. Both have length one. Multiply matching components and add. The result is the cosine of the angle between the arrows.

$$
 2\sqrt{.99\times .01}=.198997\ldots
$$

At most **19.90%** of the pulse can already be out. At least 80.10% must follow the cutoff in a lossless device. This is a prediction for a particular growing pulse and a stationary linear receiver obeying causality. Direct propagation in the simulation gave 19.87% for a device designed to approach the limit.

![As the two frequency ranges separate more cleanly, a smaller fraction of the growing pulse can emerge by cutoff.](thresholdlag.png)

## Where the surface comes in

In the [earlier picture](what-one-delay-fixes.md) we held a history along the edge of a surface and let the surface settle to its least squared slope. Here the same construction acts on a different quantity. Lay out each exit's **logarithm of transmitted power** as a function of frequency along the edge. Smooth it into the upper half-plane by the same least-slope rule on regular bounded regions, or use the Poisson integral directly for the ideal step. An abrupt step need not have finite total slope energy.

Pick a point. Its horizontal coordinate is the frequency around which the probe is centered. Its height tells how fast the pulse grows. Exponentiate each surface value and add. This gives the greatest allowed early fraction for those frequency profiles. The slope at a smooth part of the edge gives a delay bound. This is a concrete boundary calculation relevant to the [holography question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question). It concerns analytic continuation of causal response. It establishes no extra spatial direction, gravitational theory or shorter route through spacetime.

The shortest conventional derivation evaluates the transfer at a complex frequency and applies Jensen's inequality to its logarithm. The surface and that analytic calculation are equivalent. The two arrows are a shortcut when only two groups of frequencies have been measured.

## How much can one extra reading buy?

Try a less selective box that splits each range 80 to 20 in opposite directions. Its ceiling is 80%. Suppose it actually reaches that limit. Double the rate of growth and the early fraction must be **80% again**. A [sum of squares](otherpulse.md) shows why. At the maximum there is no room left for unmeasured changes in the phase response within an exit, except a fixed phase and choice of internal direction.

This inference has a definite range. A device with 79.84% on the first test still guarantees roughly 77.3–82.4% on the second. Yet one carefully chosen, much longer wave can make the ideal and slightly slower devices differ by almost 100 percentage points. A narrow change of phase escaped the broad test.

## Could this fastest rule explain which detector fires?

Put a balanced mixer just after the two exits, with no additional delay. It can make both frequency ranges give identical final proportions. The two arrows then coincide. The displayed ceiling rises to 100%. The mixer preserves the actual 80% because it redistributes energy at each instant without changing the total.

So **the rule that every analyzer realizes its own fastest possible response fails**. The only exception in this model is a constant response with no frequency sorting. [Two measured coherence matrices](whichbasis.md) tell when a device can reach the lowest ceiling over all analyzers. Even that lowest ceiling can be unattainable. Measuring the extra coherences costs more than just counting exits.

## What about the amount of action?

We can make progress on two separate accounting questions.

* [One subtraction](balanceprobe.md) can measure how much energy left a pulse and a two-level clock together. Let a counter move up by their combined energy and down by the final clock energy before looking. Subtract measured escape and allow for hidden heat. With calibrated bins a displayed difference of 1.05 bounds the retained amount between .90 and 1.10 in the worked example. Recording the two counter positions separately destroys the next relative phase comparison. Unbounded hidden heat defeats any positive guarantee.
* [A timestamp has a cost](timeleft.md) under a different model. Assume that a frequency $\omega$ can supply at most $A\omega$ to the store. Require a time reading that follows every delay. Then the average energy left outside the store times the spread of those times must be at least $1.37608 A$. The constant is sharp for an ideal joint measurement. The exact thresholds needed by that measurement cannot be realized by the full-line causal linear filters above. The counter and the timestamp are distinct experiments.

The action scale $A$ is an input. To set it to Planck's reduced constant we have to put that information in the source calibration. These results still leave open why an individual permanent mark exists and why its action should have a universal spacing.

## What the comparison costs

| Calculation | Independent inputs beyond the wave | What we can check |
|---|---|---|
| Two arrows | Stationary causal linear transfer, all exits, two calibrated fractions and the growth rate | One upper limit. No fitted phase curve |
| Second pulse | The same inputs and one early fraction | Another early fraction or a guaranteed interval. No extra fit |
| Rotating analyzer | Two normalized two by two coherence matrices, up to six real parameters, and the allowed number of internal directions | Whether the best ceiling can be reached |
| Stored energy | A calibrated gap, two bin widths, a bound on unseen heat and known external work | A range on each trial |
| Translating clock | An independently supplied action, spectrum, frequency-by-frequency supply limit and a normalized joint measurement | A product bound and a bounded beat statistic |

All five studies use standard wave or quantum dynamics. The geometry reduces some calculations. It has yet to reduce the physical assumptions of the whole theory. Calling a wave's intensity a probability for one mark still uses a separate measurement rule.

The linked notes give the individual sampling tests. For the five studies together, a conservative sum for false rejection under all stated models and bias assumptions is $e^{-25}+e^{-784}+3.6\times10^{-10}+(3+8+10)e^{-20}<4.4\times10^{-8}$. Add the risk of calibration failures. Broken controls and explorations do not count as further discoveries. No laboratory data have been taken.

## Publication check after the calculations

On 31 December 2026 the publication search identified [Baranov, Krasnok and Alù, Optica 4, 1457–1461 (2017)](https://doi.org/10.1364/OPTICA.4.001457) for the growing excitation used in [65M](thresholdlag-protocol.md). For the other four works the following searches did not reliably establish a newer journal record. The linked preprint versions in [65M](thresholdlag-protocol.md), [65N](otherpulse-protocol.md) and [65O](whichbasis-protocol.md) specify the texts consulted.

~~~text
"A fidelity measure for quantum states based on the matrix geometric mean" DOI Cree Sikora
"On matrix generalization of Robinson" Gerstacker Ephremidze DOI published
"coherent virtual absorption based on complex zero excitation" DOI optics
"Optimal Quantum Measurements with respect to the Fidelity" Zhu Chen 2026 DOI
"The local Dirichlet integral and applications" Mahzouli DOI 2026
~~~

**Next question.** If later observers can read separate copies of a record, does that fact select the physically meaningful exit basis? Check where the copying and the energy supply enter before attributing the result to geometry.
