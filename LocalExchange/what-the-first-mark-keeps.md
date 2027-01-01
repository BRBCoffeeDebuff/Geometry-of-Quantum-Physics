# Can one turn give one detector record?

[Research plan](../RESEARCH_PLAN.md) · [Follow one pulse](../ONE_PULSE.md) · [Research record and replay](README.md)

**A rotation can explain the order of the signals and give a distribution of waiting times. We still need to explain why only one detector makes a lasting mark and why it receives a fixed amount.** One version of our original idea runs into a stronger problem. Its two analog readings reveal information that a fixed quantum detector cannot get from an unknown state.

## Put two meters behind a screen

Suppose we can prepare light in two modes, left and right. On half the launches the left intensity fraction is .70, and on half it is .30. Randomize the relative sign. In a second experiment use .02 and .98 in the same way. Do not tell the receiver which preparation was used.

For one excitation the two recipes are indistinguishable. The random sign cancels the interference term and the random swap averages the two diagonal entries to one half each. Both preparations therefore have exactly the same two-by-two density matrix. Any fixed quantum measurement gives the same statistics, including the joint readings on the two meters.

In our original oscillator model each launch starts with another hidden number. At fixed gain this number traces out a curve of possible deposit pairs. Changing the gain moves the curve. Here is the result for a sweep of duration 32. Each point represents two simultaneous action changes divided by the initial action.

![Local readings from the two gain recipes trace different curves and the predicted ranges of split rates do not overlap.](gaincurve.png)

Count all launches on which **both meters reach 20%**. Even with one percentage point of error in each reading, the first recipe requires at least 55.54% of launches to qualify. The second permits at most 12.38%. An [integer calculation](checks/gaincurve-bound.csv) covers the entire range of the hidden number.

The difference makes sense if a controller receives the actual gain and programs the branch frequencies. We had to supply that information. Treating the two readings as a fixed measurement of the unknown ray fails. The [remote version](gaincurve.md) makes the problem especially clear. It would reveal the basis chosen at the other end of an entangled pair. We reject that extension. There is no evidence of remote signalling.

The [local proof](localcopies.md) goes further. At any positive finite sweep duration, ideal readings from the whole family of gains cannot come from one fixed quantum meter, even with extra copies. Ordinary fixed additive noise cannot make the entire family fit exactly at any finite copy count. A coarse statistic can be much easier to imitate. Three copies fit the two chosen split rates on the simulated grid but miss a third one by about five percentage points.

## Keep only the order

There are two simpler ways to ask which signal comes first.

**Hold the center frequency fixed.** Contributions from a branch closer to the center add more nearly in phase. Conservation of energy limits the change of phase even as the center loses some of its action. For [one short constant interaction](stillcenter.md), this argument ranks every branch correctly, arbitrarily close to a tie. The original short sweep can rank them incorrectly. At 70/30 it gave almost the right overall frequency while disagreeing with the intended winner on about 59% of the grid at duration one.

At least 84% of the action stays in the center in the short constant interaction. Choosing the largest reading is still a separate operation. This version still needs the gain-dependent branch frequencies.

**Turn the incoming field into an empty mode.** Attach one empty companion to each input. A common rotation fills those companions. Let an independently prepared reference field divide the same total intensity among the arms. The first companion to reach its own reference level wins. The gain now enters through the incoming field directly.

![For 70/30 and a reference divided 35/65 the first crossing occurs halfway through the turn. The waiting curves depend on the number of reference modes.](turnclock.png)

In a constant-speed quarter turn, at fraction $u$ of the allotted time a companion has received $\sin^2(\pi u/2)$ of its input. The earliest equality minimizes reference share divided by input share. That selector and its statistics are [prior results](../RELATED_WORK.md). What the rotation adds is a possible physical schedule. For $m$ reference modes the probability of still waiting is
$$
 \cos^{2(m-1)}(\pi u/2).
$$
Ordinary quantum mechanics gives exactly the same joint label and time law by measuring the arm and adding a delay with this survival probability. The clock remains an assumption. In [the rotating model](turnclock.md), two arms can even turn at different speeds. With three or more reference modes, matching a single fixed quantum meter for every input requires the same exposure schedule on all arms. Revealing the intensity at the crossing fails the fixed-meter test even for two arms.

## Who stops the other readers?

With two arms and matched totals, one final intensity is above its reference and the other is below, except at a tie. With three arms more than one can cross. Consider three fixed readers. A fresh random choice activates a pair. Each selected station receives the same half-strength signal regardless of its partner. Let the first mark send a message to inhibit the other reader.

| Delay as a fraction of the gate | Both mark under rotating thresholds | Least possible with shared timers and the same first-time law |
|---:|---:|---:|
| .10 | 12.15% | 0% |
| .50 | 44.63% | 20.63% |
| 1 | 50% | 33.33% |

These are predictions under the [specified timer assumptions](stopdelay.md), with perfect inhibition as soon as allowed. Arbitrary prearranged randomness is allowed. A station that learns its partner early, or a source that sends one preselected instruction, falls outside the proof. A fast display is no help if both marks have already committed. As a separate caution, [a moving analyzer](driftangle.md) can imitate the entire interference curve using just one occupied arm when it knows the switch setting and shares the preparation memory.

## Does this simplify physics?

| Task | Geometric model | Conventional comparison |
|---|---|---|
| Find the first port and time | Two normalized fields, an empty companion per arm, a rotation clock, a threshold comparison and first-event selection | One input state, the arm measurement and a calibrated delay law |
| Predict both analog deposits | One extra hidden share in the binary case, a programmed Hamiltonian, duration and incident action | Ordinary coupled waves give the same programmed intensities. A fixed single-excitation detector fails the two-recipe comparison. |
| Obtain a permanent mark of one size | Still needs inhibition or another exclusive mechanism, a source and a scale | A sharp quantum readout supplies exclusivity as a measurement rule. Energy calibration and amplification depend on the detector. |

For $m$ incoming modes the ray has $2m-2$ real coordinates. The rotating comparison uses only $m-1$ incoming intensity fractions and another $m-1$ independent reference coordinates. It ignores the incoming relative phases at this stage. A physical interference calculation must retain them through recombination. The turn duration and relative intensity calibration are independent of the action in an individual mark. Scaling both fields together preserves all comparison times and labels while scaling every intensity.

The [time-space hypothesis](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) still has a useful mathematical role. A boundary wave history can be compared by its minimum extension cost, and a rotation supplies a possible clock. Those are different operations. Nothing here establishes an extra physical time coordinate, a shorter route through spacetime or a holographic origin of the action unit. A [minimum over individual arms too early](../TemporalPaths/minimum.md) already fails the interference test.

**Next question.** The best shared timers above were tailored to half inputs. Can one device accept unequal inputs too, preserve the first label and time, and leave only one mark without learning the complete setting?
