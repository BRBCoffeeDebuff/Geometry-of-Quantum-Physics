# What gets lost when we slide two waves together?

[Research plan](../RESEARCH_PLAN.md) · [From source to detector](../ONE_PULSE.md) · [Previous guide](what-a-return-costs.md) · [Proofs, code and replay](README.md#research-record)

Imagine that someone hands you a recording of a pulse of light but leaves off the start time. A natural way to compare it with another pulse is to slide one recording past the other and find their closest match. You can also adjust the starting phase. The remaining difference is a distance between two possible histories of the light.

**Does that one distance tell you how easily a detector could distinguish the pulses?** We constructed two experiments with exactly the same distance and different answers.

## Try predicting the result

Start with a pulse containing two bands of colors. Prepare one of two changes.

* Reverse the wave in the whole upper band.
* Turn the phase in the middle half of each band by about 49.54 degrees.

Both leave the power in every color untouched. The graph on the left shows the match as we slide. We chose the angle in the second experiment to put the two peaks at the same height. In each experiment the source sends either two identical copies of the original or two identical copies of the changed pulse, with equal odds. The reader can compare the pulses but does not share the launch clock.

![The two peaks agree exactly. The best decisions differ by almost 22 percentage points](closest.png)

In the first experiment **no allowed receiver can do better than a coin toss**. In the second, even a comparison of arrival times finds a difference. An ideal joint measurement can get about **71.81%** of the decisions right. Those are calculated probabilities, with no laboratory results yet. [The proof](closest.md) also covers two other spacings and shows why the peak still works as an upper bound.

For a small experimental check, use one width of a band as the unit of angular frequency. Measure the interval between the two detections in the corresponding inverse units. Divide by four, take the cosine, and average across all launched pairs. The original and the first change give 0.5625. The second change gives 0.3300. A practical test must calibrate the band shapes, the phases, the clock rate and the missing pairs. This simple test reveals a difference. Achieving the best possible score is a separate engineering problem.

## What the clock hides

Imagine sorting pairs by the **sum of their frequencies**. A common delay turns every contribution with the same sum through the same angle. Without a timing reference we can compare the ways of reaching a given sum. We cannot compare the absolute angles at different sums.

The top of the next picture shows the ranges of sums for two pulses. A pair can use the high band zero, one or two times. At this spacing the three ranges just touch. A measured sum therefore tells us how many high-band contributions there were, apart from endpoints of zero probability. Reversing the high band changes the sign of every contribution to a given sum in exactly the same way. Nothing inside that group changes relative to anything else.

![Two pulses leave no overlap of the different routes to a sum. Three allow it. The signal can still be tiny](twobands.png)

With three pulses the ranges overlap. Some sums now have two routes with **different** signs. That difference shows up even in direct arrival correlations. Turning part of each band in the second experiment created different routes inside the very same sum already with two pulses.

The [two-band calculation](twobands.md) gives a simple counting rule. If the band centers are 4.5 widths apart, five pulses are needed before the sign appears. At that point the best decision is still only 50.00388% correct. A mathematically visible effect can be extraordinarily costly to detect.

## How much of a history can the boundary reveal?

An ordinary spectrometer misses phase. A second path of adjustable length lets a returning wave interfere with an earlier part of itself. Even when we cannot compare clocks at launch and reception, we can time the difference between two arrivals.

| What we supply | What the ideal data reveal |
|---|---|
| One [specially shaped return](scatter.md) and a launch clock | A [fixed two-path receiver](fixed.md) gets 79.24% right in one trial. No fixed causal linear network followed by counting is perfect for these waves. |
| Two such returns without that clock | [One relative-time vote](origin.md) gets 62.54% right. These two percentages refer to the earlier resonance experiment, with different pulses from the band test. |
| Repeated pairs of identical, pure pulses that end exactly | [Two averages per phase and delay](centroid.md) recover the entire pulse up to its start time and overall phase. |
| Repeated triples of independently prepared mixtures that end exactly | [One additional weighted histogram](third.md) recovers the arrival distribution. A delay scan recovers the rest of the state. |
| Positive frequencies with tails in time | [Delay scans on all copies](coherence.md) reveal every statistical difference accessible without a launch clock. The required number of copies can grow without limit across different sources. |

The last claim concerns whole tables of probabilities, possibly an unlimited number of settings. Merely filling the gaps in the **power** spectrum fails. Which colors keep their phases connected matters. A [short delay line](quadrature.md) can miss even two completely different sets of colors.

This gives an operational meaning to one question in the holography program. Which observations at a boundary recover the passing state? The state here is a record of the statistics a receiver could see. It can hide the origin of random timing, the internal mechanism of the source and [how much energy the detector kept](what-a-bit-can-tell.md). There is no derivation here of a gravitational duality or an extra time direction.

## The end-to-end assessment

**Keep** the picture of many ways to reach the same total frequency. It predicts exactly when some changes become visible. **Drop** the claim that one minimum over shifted histories is sufficient for this comparison. A shorter physical route for light through spacetime does not follow from either calculation.

The shortest conventional calculation groups amplitudes by total frequency, compares directions within each group and averages with the probability of that group. One optimized angle has been replaced by a family of angles and weights. The picture helps explain the experiment. Its full mathematical description has the same complexity as the conventional one.

We supplied the complex waveform, the rule for combining independent copies, the absence of a shared clock and the squared-amplitude probability rule. We also supplied a calibrated source, a time scale and the instrument. The model still takes one excitation per pulse as given. It does not derive which individual event occurs, why a detector exchanges a universal unit of action, or how to extend the account to matter and spacetime.

The [next test](../RESEARCH_PLAN.md) concerns the weights. Can we derive them from independence and consistent grouping of frequencies without quietly assuming the answer?
