# Can the same geometry explain how much arrives and where?

29 December 2026 · [Current research plan](../RESEARCH_PLAN.md) · [Wave picture](route.md) · [From wave comparisons to record labels](labels.md) · [Calculations, prior work and replay](README.md)

**There is a conditional route from a time drawing to whole energy transfers and their probabilities.** The useful part of the geometry is a way to compare signals. The strongest additional assumption concerns the measuring apparatus. It must give the same response to the same energy arriving by different routes. We have no general explanation for why a particular detector gives the one lasting answer on any one launch.

## 1. Draw what the light does in time

Plot the signed field passing a fixed point. Trace its running integral along an edge. Fill in a sheet with that edge, choosing the shape with the least total squared slope. Faster ripples die out closer to the edge. Twice the angular frequency means half the depth needed to fade by the same factor.

[The minimum is the action](../ActionScale/boundary.md). Calculate it by dividing each color's energy by its angular frequency and adding. For two histories do this on their difference to get a squared distance. The edge determines the interior. This is the precise sense in which the construction uses a boundary encoding. An extra direction of physical time, a shorter path through space or a gravitational holographic duality would require separate evidence.

A shortcut disappoints here. If only the [shortest local route](../TemporalPaths/minimum.md) contributed, a phase adjustment on the discarded path would sometimes be invisible. Recombination can respond to that adjustment. Keep both waves.

## 2. Ask the instrument a yes-or-no question

A physical filter can reproduce how a single color fades into the sheet. Collect the light it keeps **and** the light it rejects. How often is the rejected energy exactly zero?

Suppose two filters in a row are equivalent to a deeper filter and a quiet first filter leaves the next filter's response undisturbed. The quiet probability then multiplies as the depths add. This forces exponential decay. We still do not know how its rate depends on the incoming energy.

Try two routes to the same monitor.

~~~text
Direct       ────────────────────────── take 3/8 ── monitor
Cascade      ── keep 1/2 ────────────── take 3/4 ── monitor
                     └ other output         └ remaining output
~~~

Both divert three eighths of the original power to the monitor. Suppose the chance of silence agrees for a given total energy, and that the last filter responds the same way to a given energy regardless of how it got there. Change the tap fraction and repeat on both sides.

[The rates must then come in whole steps](retap-proof.md). Each step at one color has the same chance of going to a specified detector as the fraction of wave power sent there. This is a statement about probabilities. Distinct microscopic stories can give this distribution.

## 3. Turn the steps into joules

Why should those steps be equally spaced on an energy meter? Assume the rate increases strictly with energy. If the whole pulse has three steps, its two parts can have one and two. Conservation requires their energies to add to the three-step energy. Now split a two-step pulse. Its two one-step parts must add to the two-step energy. Continue with the other levels. [This forces equal energy per step](order.md) within a color.

![A nonlinear energy label fails after splitting a lower level. Comparing two colors across more multiples tightens the energy ratio.](order.png)

For one step and an apparatus calibrated to divide wave power 70/30, the resulting energy goes entirely to the first detector on 70% of launches in the probability law. A single-launch reading is all or nothing. Supplying a pulse guaranteed to contain just one step is a separate problem. [Merely increasing the brightness](ramp.md) of a coherent pulse from vacuum never makes the probability of exactly one exceed $1/e$, about 37%.

For twice the frequency, one higher rate equals two lower ones. If the same strictly ordered response works on both colors, the first higher energy is twice the first lower energy. Comparing every multiple across the tested frequencies gives the relation

$$
 \text{one-step energy}=a\times\text{angular frequency}.
$$

**The common action $a$ must be measured.** Every positive value admits a model. At a single color $n$ steps carry action $na$. At several colors this adds if the individual energies and step laws apply jointly. Threshold electronics powered by a separate battery may have different outputs altogether.

## 4. Make the two routes meet

Can that same action be measured without preparing huge multiples? [Compare light with a delayed copy](compare.md) and tap a little of the difference. In the calibrated model the rise in the probability of receiving anything, per fraction tapped, equals the minimum action of the difference output divided by $a$. Enough different delays test the ratio at each color. A detector that misses half of one color can imitate a doubled energy step.

![The action comparison works for the weak tap. Four preparations with that same initial response give different answers at full strength.](compare.png)

The plot on the right is the most informative failure of a simple explanation. Four sources have the same mean spectrum and the same rise in detection probability at **every** delay. Yet at the illustrated delay, monitoring all the light gives positive readings between half and all the time. To describe a number state, the sheet here uses an energy-matched wave. The [mean field alone](compare-proof.md) can vanish. The time minimum does not determine the state.

## 5. What changes when light comes from both sides?

For one unit in each of two inputs, independent coins predict a split half the time at balance. Identical photons leave together. [Reversing the preparation](reverse.md) explains the two-port probabilities under an added symmetry. It also exposes a limit. With three detectors there are two proposed rules with identical individual histograms but different triples of readings.

[Scrambling the relative phase](scramble.md) can fix the missing information if a divided pulse then behaves like a mixture of definite input amounts. [Putting the preparations on a common map](gram.md) explains this equivalence through the balance points of two weighted groups. The distance between preparations is the square root of one minus their match probability. A list of 24 preparations shows why fitting each triangle separately is insufficient.

There is now a second route to the result. [Give the detector marks no numbers to start with](labels.md). Assume that the wave match probability is the exponential of minus the sheet action of the wave difference in reference units. At successively lower brightnesses, compare how often independent records agree with how often independently phase-randomized waves pass each other's matched tests. If the rates agree in a common geometry, the labels can be numbered and the ordinary optical probabilities follow. This replaces the earlier ordered-filter assumptions with a strong new comparison. It does not derive the scale or produce a detector.

## What have we earned?

| Question | Simplest useful conclusion | Cost or counterexample |
|---|---|---|
| Why whole amounts? | [Repeated division and ordered silence rates](order.md) force a ladder. | Need genuine zeros, additive energy and repeatable responses, also on smaller pulses. Flat responses admit unequal payments. |
| Why these proportions? | [One chord](retap.md) forces exclusive receipt at the mean wave fraction for a single unit. | The device's power fraction and equal-route condition are inputs. A classical token model passes. |
| Is there another way to check it? | [Local bounds](local.md) on occupancy and fluctuations also force units under subdivision. | Unlimited physical refinement and a calibrated scale. |
| Can we read the scale from noise? | [Two independently defined actions](meter.md) agree for coherent light and determine its total energy law with known means. | A genuine attenuated single photon fails that equality. |
| Can a quiet trial settle the allocation? | [No](quiet.md). A detector can pass both quiet checks and still pay fractional amounts on 4.89% of trials. | Collect both sides, including launches where neither is quiet. |
| Is a time-space model simpler? | It unifies the distance, smoothing and energy weighting in one drawing. | For a specified quantum state the ordinary splitter expansion predicts the same probabilities with less apparatus reasoning. |

All new examples here are theorems, counterexamples or simulations. No departure from quantum theory has been measured. The open problems include the source of the action scale, generation of a single durable record, the physical basis for combining independent preparations, separated measurements and interacting matter. The [living plan](../RESEARCH_PLAN.md) gives the next experiment or mathematical test.
