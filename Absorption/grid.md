# 30X · How many directions must the screens sample?

[Research record](README.md) · [Screen and comparison](grid-protocol.md) · [Proof](grid-proof.md)

To inspect a shape from every possible direction seems to require a continuously adjustable dial. A real phase controller may have only a finite number of positions. An unknown field can even carry arbitrarily high energy. Could a narrow feature hide between dial positions and make the [two action tests](bracket.md) give the wrong answer?

**For the two scores we can bound the damage.** Use a menu of 8,192 angles, choose one at random per pulse and keep both screens aligned. Here this is a sufficient number. We have no claim that it is the smallest.

## The idea behind the bound

Imagine placing a fine pencil point on a spinning disk. Viewed edge-on, it travels from one side of the disk to the other and back. A point far from the center moves very fast through the middle. Yet a score that rewards being near the middle still rises and falls just a few times per revolution. A very narrow peak might be missed, but it can spoil very little of the average.

A quantum state need not be a positive cloud of pencil points. The key mathematical step is to blur the distribution just enough that it becomes positive, then adjust the two scores to **undo that blur in the average**. This adjustment has a finite cost because we left a margin in both tests. The point-by-point argument can now be averaged over the whole cloud.

![Bounds on angular error and a failure with a squeezed input that is allowed to follow the measurement setting.](grid.png)

## The deliberate failure

Aim a very narrow distribution along the measured axis. If the source must commit before the independent angle choice, most directions reveal the large spread across the other axis. If the source can follow the chosen direction, every projection looks narrow. The [simulated concentration score](grid-sample.csv) jumps from .167 to .999 even at 8,192 angles. A finer menu cannot fix that.

## What a finite instrument could report

The [worked design](grid-proof.md) still tests whether the scale falls between .70 and 1.25 in the calibrated units. It changes the shapes of the two scores, allows a common angular error of twenty millionths of a radian per menu position and uses 131,072 independent pulse pairs. In the simulation both tests clear their thresholds. The finite-angle bounds apply to every state under the stated projection law, even without a bound on photon number.

This requires the two axes to track one another. An unknown fixed offset can be absorbed as a rotation of one of the input modes for the exclusion argument. An offset that **varies with the menu position** is different. A very large wave in one mode can leak through a very small angular mismatch. The next question is whether the raw records themselves can control this loophole.
