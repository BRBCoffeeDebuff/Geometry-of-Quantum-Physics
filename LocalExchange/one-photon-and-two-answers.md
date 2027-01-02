# What can one photon reveal?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-the-angles-reveal.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**A pair of waves can carry a difference that one photon reveals only imperfectly.** The distinction matters if we want the geometry to explain a real detector record.

## Two known launches

Take the [two inputs with different winners](can-the-meters-name-the-winner.md) that give identical powers at every port. A coherent mixer turns their angle difference into a [visible reversal](phaseorder.md). Now send one photon instead. The receiver gets no access to the source setting that identifies the launch. Grant it the exact two possible outgoing states and equal prior chances.

| Observation | Chance of naming the correct launch |
|---|---:|
| Original counter positions | 50.00% |
| Two ports mixed with a quarter-turn | 54.82% |
| Best possible quantum receiver on all four modes | 58.36% |

The two normalized waves point in almost the same direction. Their overlap is about .986. The optimal decision uses their sum and difference directions. [The calculation and full detector records](onecopy.md) show why even that receiver needs 59 identical ideal copies to reach 95% accuracy. With one photon and the illustrative losses and noise, accuracy in the same receiver falls to 55.56%.

## A fresh preparation every time

Now choose the hidden shares uniformly in a three-branch apparatus with equal gains. An observer gets a single photon and must name the smallest share. In simulations at duration 4, direct counting averaged 33.02% correct on new data. The [optimized coherent receiver](unknownchoice.md) averaged 52.38%. Those percentages describe a different experiment from the two-choice table.

![Receiver performance on launches kept separate from calibration](unknownchoice.png)

There is a simple physical picture for the fitted receiver. Combine the three branches equally to isolate what they have in common. Mix that wave with the center to get a reference. Add this reference back to the branch differences, then count. The reference direction still needs calibration. The repository includes the full optical matrices and the uncertainty calculations.

## Where the end-to-end program stands

| Question | Conclusion at this checkpoint |
|---|---|
| Can phase geometry simplify the calculation? | Yes. A [single rotation](twomirrors.md) predicts repeated totals at common half-turns. A [single angle comparison](phaseorder.md) orders any pair on short sweeps. |
| Does the smooth wave deliver all its action to one port at finite time? | With a density of shares it [almost surely leaves power in every branch and the center](nonzero.md). Near-complete transfer can look exclusive within finite resolution. |
| Does knowing all the output powers determine the hidden label? | [A certified counterexample](sameall.md) rules out that general claim. For calibrated short sweeps [relative angles can recover the shares](solveangles.md) in an analog experiment. |
| Does this derive quantum measurement? | No. We supplied the initial ensemble, frequency assignment, coherent evolution and the photon counter law. The pulse action remains rescalable. Stable records and a universal spacing remain open. |
| Is there evidence for a physical extra time direction or a holographic source of quantization? | These calculations concern wave components and observed records. They give no such evidence. See the [time and boundary program](../RESEARCH_PLAN.md) for independent tests. |

These are mathematical and simulated results. The next simplification to test is whether the pulse itself fixes a useful reference without training on the hidden answers.
