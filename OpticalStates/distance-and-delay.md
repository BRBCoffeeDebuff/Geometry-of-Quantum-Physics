# Can the time light spends in a device explain where it comes out?

**Sometimes we can predict the output fractions just by drawing distances.** The surprising part is learning when this works. The same two calibration readings lead to different answers depending on what time we minimize.

Start with three marks equally spaced around a circle. Put a dot halfway round the arc between the first two. Its straight-line distances to the marks on a unit circle are 1, 1 and 2. Take one over each distance squared. The shares of the total are **4/9, 4/9 and 1/9**. Even the most distant exit receives power.

![The three chord lengths and the response of a passive frequency sorter](fastring.png)

This rule appears in two different experiments in the mathematics. We haven't run a physical experiment.

* **Choose a clock step.** Phase tells how far a wave turns during one step. Tune a passive circuit to route three marked frequencies perfectly to different ports. Minimize the sum of group delays there, measured by how fast the transmitted phases change with frequency. If the marks can move, an equilateral triangle wins. For fixed uneven marks the same inverse squared chord rule gives the powers. The [two-port proof](twodelays.md) leads to [the polygon calculation](fastring-proof.md).
* **Allow arbitrary delays.** Assign an entire comb of equally spaced tones to the three ports cyclically. Require the response to fit into less than the time in which neighbors slip by one full cycle. The same triangle and the same powers emerge. The response must last at least two thirds of that period. At one full period even a lossless device can give **3/9, 5/9 and 1/9** instead. See [the exact boundary](teeth.md). A [finite version](fewteeth.md) allows imperfect calibration and estimates the resulting error.

The ordinary calculation uses three paths. Align their phases at port zero, add the three amplitudes, then square. Halfway along, $|1+e^{i\pi/3}+e^{2i\pi/3}|^2/9=4/9$. The distance picture is quick for comparing outputs. The proofs do something different. They identify conditions under which an unknown apparatus must give this answer.

## Two clocks that disagree

Take just two tones at −1 and +1, measured as offsets from a high carrier. Both candidate circuits send the low tone entirely left and the high tone entirely right. Set the probe a quarter of the way up, at −1/2.

| What is made smallest? | Wave circuit | Power on the left |
|---|---|---|
| [Sum of the two group delays](lineclock.md) with continuous causal response | A resonator with an unbounded tail | 90% |
| [Interval between the first and last impulse response](lastwave.md) | Two paths | 85.36% |

For the first row the distances now lie on a **frequency line**. They are 1/2 and 3/2. The ratio of inverse squares is nine to one. For the second row the phase difference is $\pi/4$. The two-path fraction is $(1+\cos(\pi/4))/2$. Testing a single frequency can tell these specified designs apart. It cannot establish a universal law of fastest travel. A tiny late echo can have a large effect if it lasts long enough.

## Where holography enters

We already have a useful [boundary construction](route.md). The time record of the difference between two waves fixes a surface of least squared slope. Its cost is energy divided by angular frequency, summed over modes. That has units of **action**. It measures the difference between whole light histories, including destructive interference.

What happens if the rim of the surface instead carries the probability of a yes answer at each setting? Now the height is dimensionless. Even giving the surface the correct fringe near both extremes, the [cheapest filling](freerim.md) predicts **60.13%** at 60°, where an equal-arm experiment gives **75%**. A [signed phase reference](passdial.md) with a passive one-direction circuit and tight local calibration recovers the cosine. Direct intensity with the same local curvature can still give 63.75%.

This failure identifies a missing piece. A wave record carries signed information that a power graph can discard. Even the perfect comb fixes powers while permitting different arrival phases. An encoding of the boundary, the dynamics storing the wave, and a physical gravitational dual make different claims. No extra spacetime direction or shortcut has been inferred.

## What this explains and what remains open

| Comparison | Independent inputs and payoff |
|---|---|
| Known Fourier network | $N$ complex path amplitudes with fixed equal magnitudes, one relative phase step, a calibrated unitary mixer and square-law power. Predicts $N-1$ independent fractions and the phases. This is shortest for a specified device. |
| Distance rule | $N$ marked settings and one probe coordinate, with a common origin irrelevant. Assumes passive linear response, perfect routing and a chosen time criterion, or repeated routing plus a certified span. Equal delay prices are fixed. Unequal prices add $N-1$ free ratios. Predicts the fractions without fitting internal paths. |
| A single click | Requires a prepared excitation and a rule connecting a detector record to incident power, plus loss and noise calibration. Classical amplitudes can be rescaled continuously. None of the timing proofs fixes an individual amount or explains why a permanent record occurs. |

The strongest simplification is the geometric rule for **relative power**. The clearest failed idea is that minimizing a surface cost on probabilities would do the same work as minimizing it on waves. The smallest next question is whether independent blocking and recombination tests force a comparable time bound for **click probabilities**. Keep every outcome including silence. Otherwise a normalization can manufacture a different curve.

[All eight studies and replay](README.md#replay) · [What the detector has to remember](clock-and-information.md) · [Live plan](../RESEARCH_PLAN.md) · [Holography program](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question)
