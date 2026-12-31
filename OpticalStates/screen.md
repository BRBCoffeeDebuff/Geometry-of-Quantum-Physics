# 36L · Can two detector responses force a quantum state?

[Previous obstacle](parity.md) · [What was already known](screen-protocol.md) · [Mathematics](screen-proof.md) · [Instrument and tests](screen-check.md)

Imagine recording two real components of a pulse, each measured against the same reference. Repeating the experiment gives a cloud of points on a screen. Bright pulses can move the cloud away from the center. Its detailed shape can also carry information about interference.

**Which clouds are possible?** A camera can draw any nonnegative probability distribution. A cloud that is going to describe light in other experiments has a harder job.

## A failed cloud

Calibrate a second meter at a chosen point on the screen. Give it two specific responses, a blank and a first mark. The rest of the outcomes can be lumped together. In the adopted units the blank probability is the local height of the cloud. The first-mark probability is that height plus one quarter of its Laplacian, the sum of the two curvatures. For a wave centered on the chosen point the blank probability is one and the first-mark probability is zero.

Here is a cloud that passes **every** such test on one port, even when we move the point anywhere on the screen.

![Blank and first-mark probabilities remain valid but the joint prediction crosses below zero](screen.png)

Split the signal equally with an empty input. Ask for one first mark on each output. Apply the same local response rule on both coordinates of the joint cloud. The predicted probability is **−0.005**. That is impossible. The circuit rules out the candidate. Noise can conceal this failure, as the right panel shows.

## What survives every test?

Require the same calibration on joint events in every finite passive optical circuit. Assume independent reference readings on independent inputs, and that the optical mixer rotates the reading coordinates as it rotates ordinary waves. Then every normalized cloud that passes has an exact description by a positive quantum density matrix of trace one. The result works even when we begin with a probability measure and assume no smooth shape. The mathematical reason is that the circuits can ask whether the predicted probability is positive in every finite direction, including directions with sensitive cancellations.

In one mode we need only ordinary wave and blank reference inputs. With several modes the proof also uses independently prepared copies of one calibrated first-mark input. No detector needs to tell two from three or any larger number for this result. The [earlier derivative hierarchy](screen-protocol.md) and [optical polynomial construction](rays-protocol.md) do essential prior work.

The earlier argument had to ask if a signed odd–even average was a probability. This proof bypasses that question for the state of the light. It also bypasses a common geometric map for arbitrary detector labels. The price is explicit. The entire local curvature rule, its use on joint readings, passive mixing and access to reference sources have to hold. Ordinary quantum theory predicts all these relations once the apparatus is given.

We have a conditional account of the observed optical states. We have yet to explain why a real detector obeys that curvature rule, what fixes the action scale, or why a particular launch leaves a permanent mark.
