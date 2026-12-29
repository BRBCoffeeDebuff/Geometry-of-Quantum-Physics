# 34C · Can we calibrate each path separately?

Send a tone down the first path alone. Now send it down the second alone. Suppose both carry the full mean energy allowed by the wave. Is there anything we can predict about a mixture without having tested that mixture?

**At the first change away from silence, yes.** Keep the same clock in every path. Require the distance between quantum states to grow no faster than the distance between wave inputs, including combined inputs. At equal frequencies the direction of the first change is then an ordinary linear combination of orthogonal one-unit states. The result holds in any finite number of modes.

Picture a triangle joining silence to a change along each of two axes. We know what happens on its sides from silence. The sides start at right angles in the space of states, because different phase choices must all respect the distance limit. An interior point cannot stray far from its ordinary position without becoming too far from a corner. This becomes exact as the triangle shrinks. The [proof](basis-proof.md) puts an explicit error on the picture.

## When the picture fails

A source can limit the **sum of the two amplitudes' magnitudes** to one. Each path by itself passes the calibration. A full-strength 70/30 combination crosses the limit. In one such [clipping model](basis-proof.md#5-limits-and-independent-checks), the first path's share among genuine one-unit projections becomes 76.67%. Thus the theorem is about the weak direction, with finite bounds for small inputs.

![Bright mixtures escape a basis check while high-fidelity weak preparation has a rate cost](basis.png)

An ideal, nondestructive instrument that flags total energy one without recording the path could isolate the direction. For balanced inputs in two modes, an amplitude .04988 gives a guaranteed squared overlap of at least .99 at the precise amplitude in the [table](basis-precision.csv). With independent attempts 2,307 launches suffice for a 99% chance of a flag. In 64 modes this particular conservative guarantee takes more than 4.5 million launches. A false flag rate or path information can invalidate the conclusion. Unflagged launches matter.

## A directed failure test

Prepare a unit-amplitude 70/30 superposition with a quarter-cycle phase difference. The ordinary coherent source predicts a vacuum probability of .367879. The clipped preparation predicts .581734. In a calibrated full-mode vacuum test, score a confirmed vacuum one and all other launches zero. Verify amplitude, polarization, relative phase, bandwidth, dark response, efficiency and recovery independently. Bound bias including missing attempts to .005 in each prediction.

On 222 independent launches, reject the ordinary comparison in favor of this specified clipping model if the mean exceeds .47480659. Reject the clipping model otherwise within this two-model design. The [one-sided Hoeffding risks](basis-test.csv) are below .01. No decisions use the other amplitudes or shapes. Both models are conventional quantum preparations. A classical energy measurement can already detect the clipping.

## Assessment

The number of exact energy calibrations falls from an entire sphere to one per mode for this narrower question. The distance bound still covers every input. We assume quantum probabilities, one common action unit and a clock. We can deduce the direction that a successful ideal flag would prepare. The derivation neither supplies the instrument nor ensures a particular output on a given trial.

[Prior work and test design](basis-protocol.md) · [Derivation](basis-proof.md) · [Research record](README.md)
