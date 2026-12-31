# Can the same flash tell us when and which color?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-a-meter-saves.md) · [Plan](../RESEARCH_PLAN.md) · [Research record and replay](README.md)

Imagine a source playing two pure notes at once. Where they line up, their waves reinforce each other. Where one goes up as the other comes down, the sound fades. The cycle of louder and softer sound is a beat.

Do this with two colors of light. Mark the time of each flash on a clock that goes around once per beat. Now ask the detector to add a color to **each of those same time stamps**. The more accurately it can distinguish the two colors, the weaker the beat can be in a standard joint measurement.

Why should that be necessary? A computer knows an easy trick. Draw a time from the bright and dim pattern, then flip a coin for the color. With equal powers the lists of colors and times can each look right. What goes wrong when we run the wave through a mixer?

## One small experiment

Keep the detector fixed. Pick the dimmest third of a beat before starting. Use the same number of launches for each of three configurations.

1. Leave two arms separate. Count all reports in that third, adding both arms and both colors.
2. Mix the arms to cancel red at one exit. Count only the blue reports there in that third.
3. Change the alignment to cancel blue instead. Count only the red reports at the same exit in that third.

Suppose mixing preserves the total number of blue reports in that window on average. The second count cannot exceed the blue part of the first. The same reasoning applies to red. **Together the last two counts cannot exceed the first in the long run.** This uses nonnegative counts. We have to check that the open arms really are equivalent for both alignments. Every launch counts, even when the detector is silent.

![The independent rule goes below the two partial counts in the dim part of the beat.](dimclock.png)

Here is a worked example with a calibrated 1% chance of assigning the wrong color to a pure input. The two closed counts are each about **13,860 per 100,000 launches**. Their sum is 27,720. A conventional color filter gives about 31,139 open reports. The computer trick gives only 22,307. Its account comes up short by 5,413.

Those are predictions for the [specified phases and gate](dimclock.md), with [simulated counts](dimclock-trials.csv) available separately. We nearly made the real filter fail in software by removing the color filters in the open run. Adding the two records with the filters in place is essential. This is the smallest test in this group I would start with. An ordinary wave apparatus can check the means. A test with individual excitations also needs a calibrated source, event definition, losses and timing.

## What if the clock makes an unfamiliar pattern?

Choose a different question. What fraction can land in the **bright half** of a beat? Keep the same 1% color error. These numbers answer different versions of that question.

| What we require | Bright half | Why |
|---|---:|---|
| Perfect beat, attach the color independently | 81.83% | It fails the three-count test above. |
| [Partial comparisons around 15 phases](oddclock.md) | At most 65.61% | Near-opposite readings must add to nearly one around an odd loop. |
| [Every pair and every time window](halfclock.md), with a common clock that shifts with phase | At most 58.95% | Pair opposite points on a clock with extra weight in its dim half. An unusual clock reaches this limit. |
| [Full clock comparison](clockloop.md) together with the ideal family of tagged comparisons | At most 56.33% | Accounting for the remaining outputs rules out the unusual clock. The ordinary quantum filter reaches the limit. |

![The computed optimal clock and ordinary filter are close, yet give different probabilities for the shaded half.](halfclock.png)

The last step can be pictured without the optimization. Split light four ways. Shift the phase of one color on one pair of arms, the other color on a crossing pair. Mix the arms back together. One exit holds a weaker copy of the starting wave. The other populated exits have only one color, so they have no beat. Vary the phase shift randomly and weight the change in the clock histogram by a cosine. What survives is exactly the part of the original clock pattern beyond a flat background and a single smooth beat. A regular twelve-step scan can miss a pattern with thirteen peaks.

That is an exact statement about the whole distribution under [explicit calibration assumptions](clockloop.md). Resolving a tiny excess in actual counts is hard. In one finite design a probability error of .001 can cost .014 in the inferred bound.

## Why use the geometry?

The conventional derivation is shorter. Each color label is a filter. If it lets fractions $p$ and $q$ of the two powers pass, their amplitudes scale by $\sqrt p$ and $\sqrt q$. The size of their interference term scales by $\sqrt{pq}$. For a symmetric 1% error the two tags together allow a beat of contrast at most $2\sqrt{.99\times .01}\simeq .199$. Integrating that sinusoid over its bright half gives $1/2+.199/\pi$. Positivity of the corresponding two-by-two quantum measurement matrices gives the same upper bound for any such covariant joint measurement. [Prior work and scope](beatlabel-protocol.md).

The reverse question is more interesting. Can a rule about adding readings explain why those matrices appear? [Four phase settings](fourphases.md) force a continuous nonnegative mean to be quadratic on two complex amplitudes, assuming a zero blank, blindness to common phase and exact local balance for **every** input. A matrix for one event then needs only four real numbers. A normalized family of events gives the usual probability rule. The physical meaning of that balance still needs an explanation.

* [More modes](threegroups.md) reveal a trap. A detector can pass pairwise checks yet behave differently when four modes are present. Separating triples gives a sufficient test under the exact assumptions.
* [Finite precision](tinyripple.md) is a deeper problem. An engineered response can miss every balance by less than .000574 while being almost 40 percentage points away from every fixed matrix in worst-case normalized readings. A small change of amplitude ratio moves one prediction from about 90% to 10%. This is why the small, direct count test matters.
* The single **beat phase** is a useful coordinate on a circle. Changing the time origin shifts the phase coordinates of both the launch and the report. Their difference remains measurable. In the apparatus we need the color calibration, phase differences, gate edges, timing and attenuation. We have gained a test of an assumption. We have no reduction in the number of physical calibrations compared with the ordinary filter.

## What would count as a failed prediction?

Each of the eight notes registered a primary comparison before simulating it. The proposed thresholds apply to different devices or questions. Calibration error is an additional risk in every case.

| Note | What a failure would call into question | Upper sampling risk under its ideal premises |
|---|---|---:|
| [64O](beatlabel.md) | Balance of the time pattern for one color | $5\times10^{-7}$ |
| [64P](fourphases.md) | Full balance after two passes | $3.1\times10^{-8}$ |
| [64Q](threegroups.md) | Balance for a new grouping of four modes | $.000016$ |
| [64R](tinyripple.md) | One quadratic law at two nearly identical input ratios | $3\times10^{-48}$ |
| [64S](dimclock.md) | The three-count inequality | $3.6\times10^{-11}$ |
| [64T](oddclock.md) | The calibrated 15-phase loop | $3\times10^{-20}$ |
| [64U](halfclock.md) | The conventional bound for this calibrated filter family | $9\times10^{-9}$ |
| [64V](clockloop.md) | The weighted thirteenth harmonic | $3.3\times10^{-7}$ |

By addition the chance of any sampling rejection among these eight true nulls would be below .000017 if each were run once as specified. This needs no independence between experiments. It assumes independent launches within each design and that all stated systematic budgets hold. Any risk of failed calibration must be added, including simultaneous coverage of the loop settings. The other sweeps are exploratory. None of these numbers is a significance level for an observation of new physics.

## Where do time, light and holography fit?

The earlier [surface construction](what-one-delay-fixes.md) starts with a history along a time boundary. The smoothest filling, measured by its integrated squared slope, prices the wave action. The [minimum over clock shifts](what-sliding-loses.md) tells us how close two histories can look without a shared time origin. Here a clock relative to the source is deliberately available. Two angles on it give a squared chord that sets the minimum contribution from the pure exits. That is geometry with a direct observational role.

These are different uses of geometry. None shows that light shortens its physical path by moving in another time direction. The boundary representation still needs a source, the wave transformations and a rule for making a durable record. It has supplied neither a gravitational description nor a fixed action per flash.

The original [two-port sweep](../PhaseRouting/FollowUp/README.md) still has a separate problem. Near a tie, both ports can receive substantial action. Multiplying the wave amplitude changes the amount available continuously. Identifying a phase law for the mean cannot turn those deposits into exclusive, equally priced flashes.

**Next test.** A color label is a reading from a filter. Does the detector actually receive the corresponding energy on that flash? [The earlier calculation](colorcost.md) permits the action paid per event to fluctuate even when totals agree. Start by measuring or modeling the two pure-color energy distributions. Ask how strongly those very same records can distinguish the colors while preserving the measured beat. This requires a physical joint readout. A total energy integrated over many flashes cannot establish it.
