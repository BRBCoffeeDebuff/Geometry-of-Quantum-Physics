# 27R · How much does a good calibration tell us?

[Research index](README.md) · [Search and comparison](gain-protocol.md) · [Proof and failures](gain-proof.md) · [Instrument and data](gain-test.md)

Imagine nudging a light pulse by a known amount. The average on the display follows the nudge exactly. The readings still scatter. Suppose the scatter is as small as a geometric limit on distinguishability permits. **Does that determine the entire shape of the scatter?**

Yes, in an exact sense. Do this for every nudge in a small interval. Assume two nearby input waves cannot produce reading distributions more distinguishable than their wave angle allows. Now the only possible shape is the familiar bell curve. We did not have to assume that the meter responds smoothly or even that it produces continuous numbers.

## Where the shape comes from

Think of taking a little probability from the left side of a histogram and putting it on the right. That moves the mean. Swapping probabilities back and forth in other ways can spend some of the same change without helping the mean move. At the geometric limit there is no room for wasted change. The increase in a bin's probability must be proportional to its distance above the mean, times the probability in that bin. Bins below the mean lose in the same way. This condition, applied at every setting to arbitrarily fine bins, forces a normal distribution. This is the efficiency principle familiar from statistics.

A change in the definition of a unit would be a cheap way to make the noise look right. Here the input scale comes from **overlaps between prepared waves**. The response slope connects input and output units. Only after those choices is the measured noise a test. Inferring the overlaps from the very distribution we are trying to explain would spoil that test.

## Two ways an actual test can fail

![Wide bins hide the gaps in a rounded distribution. Another meter can agree exactly on a pair of calibration pulses and disagree on a new state.](gain.png)

1. **Nearly minimal noise.** Round to the neighboring marks, choosing the upper mark more often when it is closer. Add a very small continuous blur. On the left the rounded readings and a bell curve look almost identical. Magnification reveals that almost all possible positions between marks have gone missing. In this example the variance increases by 0.67%, while one selection of narrow bands changes its probability by about 92 percentage points. The distinction needs fine resolution.
2. **Only finitely many settings.** A device can let the tested waves pass unchanged and reverse the sign of every component perpendicular to them. This leaves *every detail* of their histograms untouched. On a different wave the reversed part can interfere differently. In the last panel each orange bar is a separate device, verified on the pair of settings below it. The held-out wave is one excitation. We count readings within half a unit of zero.

## What this saves

Previously [two ways to prepare the same difference](intersect.md) used a whole family of bell curves as input. Now exact mean and minimum noise on any open interval suffice in their place. With the separate mixture and angle assumptions that pins down the coordinate distribution for all waves in one mode, including complex waves. The interval argument can be extremely unstable. It is not a proposal for extrapolating from a handful of points.

The ordinary explanation is shorter. A translated vacuum has a Gaussian wavefunction. Squaring it gives the reading law. A classical normal noise source added to a displacement also gives that law on the calibration pulses. The gain here is identifying **which exact assumptions force the statistics**, and which ones an instrument can evade. Neither the choice of an individual reading nor a fixed amount of action has been explained.
