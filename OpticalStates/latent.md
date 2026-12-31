# 36V · What was there before the loss?

[Why one number survives the echo](echo.md) · [Proof](latent-proof.md) · [Tests and costs](latent-check.md)

Imagine a sheet of smoked glass over every detector. Your measurements fit that story perfectly. Can you conclude that behind the glass there is a physically allowed pulse?

Ordinarily a calculation that tries to undo the darkening can produce nonsense. Here is a two-step example.

| Number in the pulse | 0 | 1 | 2 |
|---|---:|---:|---:|
| Measured weights after half transmission | 75% | 15% | 10% |
| Weights obtained by undoing it | 70% | **−10%** | 40% |

The bottom row cannot describe a physical source. Yet every ordinary measurement of a single wave component would give a perfectly respectable distribution for it. We need a stronger test.

**Our result is conditional.** Suppose the same repeatable drive acts locally on any arm, the quiet scans obey the earlier calibration and substitution rules, and independent preparations, splitting and conditioning work together as specified in the [proof](latent-proof.md). Allow any finite number of stages, even when the required gain is enormous. Then the measured data admit one of two descriptions.

* If the effective transmission from the echo is **positive**, every available finite collection of modes has a unique quantum state that would give the observed results after that loss. The drive supplies the extra reference for this conclusion.
* At **zero**, the available signals are exactly described at the measured level by probability distributions over ordinary wave amplitudes. This endpoint refers to the parameter in the transformation law. A calibrated wave still registers.

## How the drive checks itself

A strong stretch enlarges one wave component before detector noise is added. Split the pulse with a second input. Measure the difference in one component and the sum in the other, amplifying each on its own arm. With an empty second input this gives a blurred map of the signal. With a special second input it can also test the curvature of that map.

To make the special input, stretch two empty modes in opposite directions and mix them. The two outputs come in correlated pairs. Keep one arm when its partner clicks. A weaker drive makes extra pairs less likely in the accepted trials. It also makes acceptance rare. This is the familiar method of announcing a photon by detecting its partner. The argument only needs the resulting inequalities on measured probabilities.

![Transmission hides a negative entry, a forbidden three-detector pattern at finite gain, and the cost of making a cleaner auxiliary pulse](latent.png)

In the example, a finite circuit at gain eight would require a probability of about **−0.00000841** for one herald click and two quiet outputs. No actual detector can report this. That circuit rules out the proposed table under the stated transformation law. A calculation with no heralded reference misses the problem.

## What the result means

We can now justify the state used in the optical calculation even when the ideal pulse cannot be directly seen. This closes a gap in [the echo argument](echo.md). It uses the active drive, so the [open passive-copy problem](copies.md) remains separate. A finite experiment cannot establish every sign in an unlimited family of tests. There is no physical recipe here for recovering lost light.

The common stretch and controllable rotations do much of the work. A relabeling of time has neither the power nor the measurement capability assumed here. Standard quantum optics predicts the same records directly. The size of the action unit, the physical cause of each registered outcome, and the applicability of this model to matter and other interactions are still unresolved.

[Prior work and frozen comparison](latent-protocol.md) · [Research index](README.md)
