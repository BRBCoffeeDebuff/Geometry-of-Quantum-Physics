# When dimmer light gives more double clicks

[One pulse](../ONE_PULSE.md) · [Previous guide](what-the-whole-run-keeps.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Suppose we send light down two paths to two counters. Sometimes we mix the paths. Sometimes we send them straight through, first turning the brightness down to 40%. Could both counters fire together far more often when we turn the light down?

With one identical photon in each path, quantum theory says yes. In the straight setting the photons go to different counters. At equal mixing there are two ways a pair could emerge separately. Their amplitudes cancel. The photons leave together, and ideally only one counter fires.

There is a good classical objection. Two ordinary waves can also cancel at one output. Could they create the entire pattern, even if we change the phase inside the mixer?

## Four turns give a test

Choose among five settings at random after the input is ready. Keep the same two output ports and record every trial.

| What we do | How to score a trial when both fire | Predicted double rate per setting |
|---|---:|---:|
| Mix equally at phase 0°, 45°, 90° or 135° | −1 | 0.0091% each |
| Route straight at 40% transmission | +1 | 7.8440% |

All other trials score zero. The predictions assume well-matched single photons, 70% efficiency and a one-in-ten-thousand accidental probability at each counter. These are **design numbers**. The [simulation](dimroute-records.csv) is a separate illustration.

The key is that, for any pair of classical waves, at least one of the four full-power settings makes **both** outputs brighter than their dim straight counterparts. Which setting works can change on every trial. We don't have to guess it. With equal chances of each setting, every chance to earn a positive point is balanced by at least one chance to lose a point. This works even with coordinated detector thresholds and memory, provided the present setting is fresh and the probability of a double can only increase as either gated energy increases.

The reason is a simple tradeoff. Equal input strengths can give deep interference, but then both direct outputs are dim. A large imbalance can make one direct output brighter, but then cancellation is weaker. [The geometry of that tradeoff](dimroute.md) gives a sharp ceiling of 42.68% transmission for this choice of angles. The hardest classical input is unequal.

![How a wave imbalance limits the dim setting and why photon pairs give a dip at equal mixing](dimroute.png)

The proposal uses 2,000 triggers. The [trial rule](dimroute.md#reproduction-and-decision) allows a calibrated amount of bias and protects against falsely rejecting the wave model by checking the running score repeatedly. No laboratory data were taken.

## A counterexample worth keeping

Build a counter that examines two arrival times in each gate. It requires enough energy at **both times** to fire. Feed the mixer two classical waves with different relative phases at the two times. The first two mixer settings suppress the earlier signal at one port. The last two suppress the later one there. The dim straight paths leave enough power at both times at both ports.

[Here are all five power readings](dimroute-bins.csv). The dim pair always gives a double, the bright pairs never do. Increasing any one of the four powers can only help. What broke was our assumption about how much of the wave history the receiver keeps. This example violates the classical score bound under a different readout. It does not fit every observed statistic of a real photon experiment.

This is a reason to investigate the detector before building a more elaborate theory of light's path. If a receiver can resolve differences in pulse shape, we need to know which shapes it actually sees.

## How we got here

| Question | What survived | What failed |
|---|---|---|
| [How much can a random pair reveal?](cappedpairs.md) | With a full total histogram, equal complete bands make the leakage multiplier grow linearly in photon number. At 25 photons it falls from 300 to 34.62. | Very unequal bands can restore the larger cost. |
| [Can one receiver compare many frequencies?](pairdrain.md) | A monitored output collects the aligned signal at one common gate length. | Frequency drift can make even the wrong pair register if we wait too long. |
| [Can ordinary mixing replace that converter?](shiftflags.md) | Shifting the frequencies of one input before mixing gives a direct error flag. The optimal sensitivity falls only logarithmically with bandwidth. | Ignoring the edges of the band can make a perfect input look wrong. |
| [Is a quarter-turn enough?](quarterflags.md) | Empty trials give a sharp comparison for Poisson detection. An extra dimmer test covers matched monotone counters. | Seven pairs of correlated thresholds reproduce both complete probability tables. |
| [What if we deliberately distinguish the photons?](taggedcontrol.md) | An orthogonal polarization label defeats that imitation under a common energy response. | A detector that sees the polarization label can defeat the test. |
| [Can we avoid the label?](dimroute.md) | A path switch preserves polarization. The two-path ball supplies the power comparison above. | Separate time bins defeat an argument based only on integrated power. |

## Where the end-to-end explanation stands

**Proof.** The optical comparisons spell out which readout assumptions conflict with conventional photon statistics. The shortest conventional prediction at equal mixing is a two-term cancellation. The geometry earns its place by explaining what the competing classical wave can do under *all four* phase choices.

**Physical distinction.** The proposed experiment distinguishes a restricted family of classical wave and detector models from conventional quantum optics. It supplies no disagreement with quantum mechanics. The work assumes the photon pair and an instrument to count it. It does not derive a discrete action, a unique outcome, or a reason for light to take a shorter path through spacetime.

**Time and boundary information.** A total at the detector boundary can hide a history that matters to the detector. This is a concrete reconstruction question. Connecting it to physical holography would require a separate derivation. The next practical question is whether filtering or measuring the pulse shape can control the two-bin failure.
