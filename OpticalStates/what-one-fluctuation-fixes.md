# When does one fluctuation fix a common amount?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-the-globe-keeps.md) · [Replay](#replay)

**The difference between “70 percent” and “seven times out of ten” is the central problem.** Suppose two needles on a meter always move by 0.7 and 0.3. Now suppose only one moves on each run, always by one whole division. Over many runs the average readings could be identical. The geometry that tells us the averages might explain either apparatus. What tells us which one we are looking at?

## What the surface explains

Draw a traveling light wave along an edge, using time as the horizontal coordinate. In the [wave calculation](../ActionScale/boundary.md) the height is the running integral of the calibrated field. Fill the surface with the smallest possible integrated squared slope. For one nondispersive channel the minimum gives the wave action in the stated normalization. Repeating the calculation on the difference of two waves gives a squared distance. Changes in relative phase can matter even when two pulses never overlap.

In this sense a boundary encodes an interior, a mathematical version of the [holography question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question). Depth tells how much fine time structure has been smoothed away. This construction supplies no evidence of an extra time dimension or a shortcut through space. Double the wave amplitude and the action quadruples.

Now use a circle of time for a periodic device that mixes several waves. Make its total phase turn once. [At minimum surface cost](oneturnmatrix.md) one combination of channels does the turning. It can point in a 70/30 direction. Measuring the fraction of the turn gives the two fractional readings every time. Supply a filled ladder of electron states and a quantum counter and the same operation can instead deliver one extra electron at one exit with the same averages. The choice of preparation and meter matters.

## A test the simplest picture fails

Send in two pulses, one per input of a balanced mixer. Move the second half a period. In the [worked example](twoturnmatrix.md) the minimum cost, energy and mean output charges stay fixed. What changes is the overlap of the wave shapes in time.

| Chance of one at each exit | Together | After the shift |
|---|---:|---:|
| Electrons above the filled reference | 100% | 68% |
| A separate source supplying two identical photons | 0% | 32% |
| Two distinguishable, independent items | 50% | 50% |

The usual calculation for ideal matching in all other degrees of freedom takes one plus the squared overlap for electrons, or one minus it for photons, and divides by two. The same time geometry permits opposite effects. Even a shortcut using two speed measurements that works at the exact minimum [misses by over 20 percentage points](turntail.md) with a small fast ripple. That comparison averages three mixer settings. A bound using two surfaces survives for the filled electronic preparation.

## What one measurement can add

Try four independently accessible wave shapes. Two span a steady occupied space, the rest are empty. Within the occupied space each shape gives a repeatable reading. Allow the amounts to differ. We require nonnegative readings with a fixed total and freedom to measure any orthonormal set of outputs. Remaking the other outputs must preserve the joint statistics of the ones left alone.

Mix one full shape with a blank. Read one exit repeatedly, keeping every trial. [Twice its standard deviation](commonheight.md) is a lower bound on **every** full amount. Total two and spread 0.49 leave room for full amounts only between 0.98 and 1.02. Spread 0.5 forces equal amounts. At that limit every output in every setting reads either zero or one. The entire joint law then follows by [multiplying squared perpendicular lengths](onecalibration-proof.md), the familiar determinant formula for a filled set of fermion modes.

There are three useful ways to break an overstatement of this result.

* A perfectly binary reading at the dimmer input can coexist with a fractional background at the brighter one. The [example](commonheight.md) has full amounts 1 and 1.6.
* [Three available modes](onecalibration.md) can pass a 70/30 test and still split the remaining signal equally on 5% of trials. Dimension matters.
* If different intact amounts also identify their origins, the [two labels](tagcollision.md) must route independently under the corresponding consistency assumptions. Even [five settings](finitecollision.md) suffice to force some shared exits when the individual rates are calibrated. One cannot assign separately readable names to identical electrons without changing the experiment.

A complementary [information test](twomoments.md) asks whether a classical screen could store the signal before we decide how to measure it. Two averages suffice to detect a small deficit under an information budget. At 90% contrast the conservative trial count exceeds $10^{18}$. That is a poor experimental choice.

## End-to-end assessment

| Question | What we have | What is still supplied |
|---|---|---|
| How different are two histories of light? | A minimum surface cost with a wave interpretation | A channel, a clock, a field normalization and a wave law |
| Which output gets the signal? | A direction and conditional probability laws | Preparation, detector family and the fluctuation law |
| How much arrives? | Equality relative to a conserved total at maximal spread | The total, why the spread is maximal and why the unit would be universal |
| Why does a permanent record appear? | Tests of specific readout proposals | Physical amplification, dissipation and an account of missed events |

The surface makes the role of phase and time easier to see. The usual overlap calculation is shorter for the two-pulse prediction. The fluctuation proof reduces the number of amounts we must assume, at the cost of strong consistency across measurements. Identical photons can bunch within the occupied space and violate the steady-mode assumption. We have no new departure from quantum mechanics and no derivation of a universal action scale. The next calculation allows the supposedly steady readings to fluctuate and asks how far the inference can survive.

## Replay

From the repository root with the [recorded versions](README.md#replay), run

~~~sh
python3 -B OpticalStates/verify_receiptgeometry.py
~~~

The [verifier](verify_receiptgeometry.py) reran Notes 57Q–57X in a disposable directory and reproduced nine tables and eight figures byte for byte. These are theoretical comparisons and simulations. The individual notes link to their assumptions, literature searches, proofs, failed cases and proposed tests. No detector data were collected.
