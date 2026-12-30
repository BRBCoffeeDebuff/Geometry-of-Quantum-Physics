# One small clock instead of a trillion angles

[Research plan](../RESEARCH_PLAN.md) · [Prior work](phasewitness-protocol.md) · [Proof](phasewitness-proof.md) · [Tests](phasewitness-check.md)

Imagine a small clock with two arms. One arm feels the energy held in the receivers. The other gets the turn we expect for the input we sent. Recombine them so the expected result leaves one output dark.

Try just two patterns for coupling to the receivers. For each receiver draw a point on a quarter circle. In one pattern its coupling is the horizontal coordinate. In the other it is the vertical coordinate. Randomly choose one pattern on each run. Use the same maximum turn, a quarter cycle, every time.

**A known upper bound on the average energy and the dark rate now tell us about both the total amount and how much is in the wrong place.** The energy can move during the hold if the control preserves each total. The argument fits in a few lines of [geometry](phasewitness-proof.md).

![Predicted clock failure rates and a deliberately hard case with neighboring receivers](phasewitness.png)

## A device that used to look perfect

The [49-path example](shortmask.md) returned the right optical output for every tested input at a quarter turn. It could hide a phase in the unobserved part of its apparatus. With the new clock, that phase appears as **about 41 dark outcomes per 10,000 launches**. We could look for it before recovering any light. At the assumed accuracy a [test of this particular device](phasewitness-check.md) requires 2,939 launches.

But a different device can leave one fifth of the energy in the wrong place and give only **about four dark outcomes per billion**. Give half the misplaced amount to each nearest neighbor. Their two points sit on either side of the right point. Their average falls just inside the circle and gets very close to the right answer as more receivers are added.

## What changed physically?

We gave the clock coherent access to the interaction itself. Reading the returning light more carefully cannot supply that access. If the apparatus remembers which arm felt the interaction, a correct device can light the dark output half the time.

There is a simple reason for using the circle. Its two squared coordinates always add to one. The two required turns use all the available speed if the energy is right. A wrong receiver makes the energy less effective along the intended direction. The experiment uses that fact to *test* a deposit. It still requires a phase calibration, ordinary quantum probabilities and a prepared input. It has yet to explain why light should arrive in a fixed unit or where an individual record comes from.
