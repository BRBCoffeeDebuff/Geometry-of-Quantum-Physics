# 31F · How to set a finite clock

[Research record](README.md) · [Prior art and comparison](menu-protocol.md) · [Proof and calibration](menu-proof.md)

The [previous clock test](advance.md) needs a continuously random delay to cover arbitrarily high energies. A laboratory controller usually has a list of times. Can it still tell us something reliable?

**Use the input measurement to narrow the question.** On the part of the state that carries just one excitation overall, an initially empty detector with no external power can keep anything between zero and that one unit. We only need to recognize deficits in this range to say something about that part of the state. We can keep every other launch in the analysis, even if it had a great deal more energy.

## A simple recipe

Give the clock 99 settings, spaced by half a period, from half a period to 49½ periods. Draw a semicircle. Mark 99 equally spaced angles along it, leaving out the two ends. Use the height of each mark above the diameter as its relative chance of being selected. Pick one setting at random. Advance the marked pad alone by that amount relative to a reference turning at the original frequency.

![The 99 choices favor the middle of the interval. Equal weighting allows the alarm rate to slip below half on some deficits.](menu.png)

The semicircle weights give every shortage from 1% through 100% at least an even chance of raising an alarm in the ideal model. [The mathematics behind the drawing](menu-proof.md) is an established result about sums of cosines. It also shows that **no earlier deadline works on this half-period clock** for that exact guarantee. A controller with different spacing can do a little better.

## Why keep all the other launches?

The clock is blind to some large errors. Three units look just like one at every half-period tick because the two extra units make a whole number of turns. We cannot use this schedule to certify an unknown, unlimited energy distribution by itself. But extra launches can only add to the average warning score, provided the control does not mix energies across the sectors. We never have to decide which launch was which.

In the [first simulated block](menu-sample.csv), the receiver keeping a full unit on capture scores .0644. The one losing 1.5% scores 1.413. The cutoff is .095. With the separate input tests, validated timing and energy conservation, passing the proposed comparison supports **over 49.1% of launches** having one excitation overall and more than 99% of its energy on the one marked pad.

The picture explains how to choose a delay. It does not explain why the field carries energy in units. The apparatus still needs the difficult operation of turning the chosen pad without turning everything else along with it.
