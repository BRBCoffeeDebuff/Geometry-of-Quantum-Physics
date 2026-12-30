# What a dark spot can tell three readers

[Research plan](../RESEARCH_PLAN.md) · [How the time minimum enters](one-wave-many-readers.md) · [Replay 49E–49N](README.md#replay)

**A common phase does not tell us how an individual detector must respond.** Three readers can reject a particular geometric rule for the response of one reader. More flexible local rules explain the same observations over a surprisingly large range. So far the conventional joint quantum state predicts more with a shorter description.

## Try this first

Imagine a source with three two-path outputs. Each reader turns a phase dial and reports which exit registers a detection, plus or minus. Fix the source, then choose the dials. At angles $60^\circ,-60^\circ,0^\circ$ the pattern of three minuses is absent. No reader can tell this from their own results.

For the [specified channel](phaseprice-proof.md) the individual minus probabilities at these dials are $11/32,11/32,3/16$ respectively. The first two both say minus on $1/32$ of launches. Each of those readers says minus together with the third on $5/64$ of launches. None of these six numbers rules out a triple minus by itself. The [seven instructions](darkcube-proof.md) show how every one of them can remain fixed while the triple changes.

Now turn two dials away from this point. A tenth of a radian on either one, in the specified opposite directions, produces about 195 triple minuses per million ideal launches. Turning both gives 247. A model chosen after learning the angles can fit those numbers easily. The scientific question is what **one source fixed in advance** can explain.

![A smooth dark pattern, and what happens if a classical description discards very fine detail](darkpatch.png)

## Four versions of one explanation

Suppose the source sends correlated instructions before any analyzer choices. Each observer then uses only the local instruction, the local angle and independent private randomness. The entries below refer to this particular phase-zero source. The numbers are predictions and constructions, with no measured data.

| What each instruction is allowed to do | Result | How to check it |
|---|---|---|
| Project an ordinary planar arrow on the dial | Fails at two common dial settings, even though each pair has a separate arrow explanation. | [49E · sign score and rotated control](twodials.md) |
| Change the odds only as fast as one two-path quantum measurement | Fails even if the response need not be sinusoidal. Randomized reversals remove an assumption about opposite settings. | [49I · four positions per reader](dialrate.md) |
| Use a finite shared list and arbitrary response curves | Works on the three-axis grid. Fails on every open neighborhood of the exact dark point. With uniform replacement of two launches per million on average, a finite list works over three whole circles. | [49F · impossibility](localdial.md), [49G · switch rule](switches.md), [49H · certified probability budget](neardark.md) |
| Use countably many instructions with finite average information | Works at zero added noise for two moving readers within about 1.91° each and for three within about 0.0076° each. One common law also works when each reader chooses any of three disjoint intervals of ±0.00095°. [49T](allangles.md) subsequently covered all three ideal circles. | [49L · two angles](darkpatch.md), [49M · three angles](darkcube.md), [49N · separated intervals](threeregions.md) |

The sharpest lesson comes from combining the last two rows. The presence of a zero can demand infinitely many possible instructions while leaving their average information finite. This is a property of a representation. It does not imply that an actual photon carries such a list.

## What did the geometry buy us?

[49J](darkturn.md) uses the distance between square roots of probabilities to put a measurable lower bound on how far the private odds must change. At a step of .001 radians at least one hidden response must be capable of more than twenty times the angular rate of a single qubit. At successively finer resolutions, [49K](manyturns.md) proves that even the best one-step rate cannot be kept across all steps by one common law. An explicit construction matched every equal step in a sequence yet failed on the first unequal pair.

There are three different spaces to keep distinct.

* A pulse over **time** is a sequence of amplitudes. Minimizing the sum of squared changes between neighbors gives the [half-sine profile](wholephase.md) for a finite interval with dark endpoints. The same matrix constrains how much phase several readers can share under the arrow rule.
* The **phase dials** here are control settings. The distance between two Bernoulli distributions is a statistical angle. It measures distinguishability. It does not measure elapsed time, travel distance or sweep duration.
* The **record on a surface** is the collection of signs, misses and any other quantities the device measures. A holographic proposal must specify how such records on adjacent regions fit together. Agreement on one patch leaves the law on distant patches undetermined. A boundary description alone does not fix the interior dynamics or its action scale.

## Which experiment is worth doing?

If the question is whether local instructions preserve the single-system angular scale, use the [random reversal design](dialrate-check.md). Its 95,520 launches assume independent trials, .90 registration efficiency in the forecast, and calibrated systematic errors no larger than .005 in the chosen score under each hypothesis. The comparison near the dark point is a cleaner mathematical limit but costs about 431 million launches with much tighter background control at the illustrative precision. These trials would test a restricted model of reader response. A violation is already predicted by ordinary quantum mechanics.

If the question is whether the hidden list or the quantum state describes the same calibrated sign records on the proved patch, there is no distinguishing test there. The ordinary prescription uses a fixed three-qubit output, three settings and a binary measurement on each carrier. It predicts seven independent probabilities at each triple by one trace rule. The local patch construction uses the same setting calibration, three conditional response maps, independent private draws and a countable shared law with a choice of scales. Its coefficients are fixed by the quantum probabilities. It adds no new measured prediction and explains neither a fixed quantum of action nor an irreversible individual detection.

## Next test

**Update through 49T.** [One shared message](one-message.md) resolves the following question for this source.

[One shared law](threeregions-proof.md) works when different readers select different neighborhoods on the same launch. The missing settings are the angles **between** those neighborhoods. Identify all zeros on the full circles before attempting to interpolate. First check that any proposed interpolation preserves the six exact dark records. A failure of an extrapolation outside the physical circle cannot establish a Bell inequality.
