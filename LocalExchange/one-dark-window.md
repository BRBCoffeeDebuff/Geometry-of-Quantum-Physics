# What one dark window can hide

[One pulse](../ONE_PULSE.md) · [Previous guide](when-dimmer-gives-more.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

A pair of light pulses reaches a junction. On a randomly chosen trial the junction either mixes the paths or sends both pulses straight through at reduced brightness. Two counters report yes or no. With one matched photon per path, ordinary quantum optics predicts many more simultaneous counts when we turn the brightness **down**. Could waves alone tell the same story?

**Yes, if a counter can remember which parts of a pulse went dark.** We found a classical construction that copies the entire table of count probabilities. It even keeps the energy of each incident wave and the integrated interference between them fixed on every trial. It needs a tailored pulse ensemble and an unusual detector. That makes it a useful way to expose what the experiment has actually assumed.

## Try the counterexample

Imagine a counter that checks ten short time windows. It fires only if every window contains enough light. Each row below shows what one possible output port would receive from the same input pair. Only two rows are used on a given trigger.

![Eight possible output ports and ten windows. A cross marks a failed window. At right, the required energy precision becomes tighter as the two inputs approach identical shapes.](everytable.png)

Read the first two rows. The first counter fires. The second has a dark window, so stays silent. In the bottom two rows both fire. The pulse can be prepared before the choice of route. Choosing the route determines which of the cancellations actually occur.

For any desired miss we can place one carefully timed cancellation. The other possible ports still receive light in that window. Two extra windows bring the total input energies and their mutual coherence back to the prescribed values. The [proof and one actual pair of simulated inputs](everytable.md) cover all 256 lists of possible answers for four routes. Changing how often each prepared pulse appears sets the count probabilities. We supplied those probabilities from outside. The construction explains **why the records are ambiguous**. It cannot tell us which probabilities nature will pick.

The statement has exact limits. The two waves may be prepared together, the possible port directions are known and distinct, and the measured record is the pair of gate flags. A measured time profile, independently tested sources, or a verified detector response adds information. At identical pulse shapes the construction itself breaks down. Making the shapes very similar demands increasingly faint thresholds.

## Two ways to recover a comparison

**Ask what leaves the counter silent.** Suppose two signals are too weak to trigger it, even after changing their overall phases. If every weighted average of them stays silent, [three phases](threequiet.md) suffice. Any two mixtures seen by one counter can be averaged with phase corrections to reconstruct its dim signal. So if that signal fires the counter, the counter can miss only one of the three mixtures. Two counters cannot miss all three between them.

This is the shorter proposal. Conventional filters followed by an energy threshold have that property. Requiring every window to pass does not. A [nearly perfect filter](pulsearcs.md) alone gives no guarantee. A separate [phase dial at each output](twodials.md) can help with a counter sensitive to one wave component. The [finite angular error calculation](silentgaps.md) shows the cost of that repair.

**Change the timing pattern after the paths have interfered.** Pass each output independently through a fresh random mixer of all its temporal modes. Any classical wave with the same total energy now has the same distribution of shapes. The sensitive ten-window counter can still react to a dark window, but the input can no longer choose that window reliably. At one of [four path phases](mixhistory.md) both outputs can be made at least as bright as the direct ones in a comparison using the same random shapes. If increasing the energy of any window cannot suppress a count, we recover a bound on simultaneous clicks. Even a single untouched mode can spoil this argument.

## What to measure

For the first proposal choose among three mixtures and a 33% direct route. For the second use four mixtures and the same direct transmission. Randomize after preparation. Record every trigger, including two silent counters. For either design the ideal classical bound is that the direct probability of a double cannot exceed the **sum** of the mixed probabilities. The analysis budgets additional errors before testing it.

| Forecast for one matched photon per input | Three mixtures and a threshold on filtered energy | Four mixtures and complete random mode mixing |
|---|---:|---:|
| Direct double probability | 5.340% | 5.340% |
| Double probability in each mixed setting | 0.00910% | 0.00910% |
| Triggers in the design | 2,500 | 4,000 |
| Fixed-end power at 70% net efficiency | 99.993% | 99.9997% |
| Fixed-end power after 1% loss of squared overlap | 96.1% | 94.8% |

These are [source and receiver assumptions](threequiet.md#proposed-comparison) and [calibration requirements](mixhistory.md#instrument-and-decision-rule). Nothing in this table was measured. For the second design a drop to 40% net efficiency gives only 30% power. The ten-mode error specification is demanding. Choose at most two registered tests before looking at data. The smallest useful laboratory check is to inject repeatable, phase-controlled pulses and see what a single dark time window does to a counter.

## Where this leaves the geometric explanation

The short quantum calculation is still the best prediction here. With a matched photon in each input, the two amplitudes for leaving separately cancel at equal mixing. Straight routing separates the pair. A lossless mixer within a port preserves its photon number. Calibrated losses and accidental counts give the table.

The geometric argument does a different job. It identifies the parts of that comparison a classical field and a particular detector can imitate. With four settings there are twelve independent measured probabilities. The ten-window construction can put all twelve into its source weights. The photon calculation uses the incident pair, its overlap, the measured path transformations and the two counter calibrations shared over settings. Fitting all twelve probabilities is a worse explanation.

A distance between histories in time or a description of the wave on a boundary still has to say which features persist inside a material detector. Two histories can agree on their integrated energies and phase overlap and leave different records. This is a constraint on any proposed compressed description. It shows no extra time direction, shorter path for light or universal action unit. No experiment here distinguishes the geometry from standard quantum mechanics.

The next physical question is what a real absorber with finite recovery does to the silent region. A linear filter gives a simple geometry. A counter that needs energy at several separate times may have a different one. Deriving the response from energy exchange with matter would reduce the number of assumptions.
