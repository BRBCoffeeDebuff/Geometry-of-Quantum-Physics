# Who knows the angle?

[One pulse](../ONE_PULSE.md) · [Previous guide](how-the-answer-is-chosen.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Two light-sensitive pads start with different amounts of a wave. For this thought experiment we require one pad to receive the whole amount at the end. The receiver can move action between pads, but cannot borrow any. How little can it move while getting the usual quantum probabilities?

**What the receiver knows changes the answer.** Suppose its source has 99% mean polarization along the intended axis. Vary the analyzer uniformly after launch. These two recipes have the same polarization average and the same probability for every analyzer direction. Their incident waves have different distributions.

| What the decision device can use | One recipe | Mean fraction moved |
|---|---|---:|
| Initial intensities and information set before the analyzer choice | On 97% of shots use a fully aligned wave and a random threshold. On 3% use a particular distribution of tilted waves and choose the fuller pad. A source flag chooses the rule. | **33.0833%**, the minimum in this class |
| Also the current analyzer direction and the tilt of the wave | Keep the tilt fixed in size and random in direction. Compare its sideways component to an angle-dependent threshold. | **30.9548%**, an attainable example |

The difference amounts to about **2.13% of the whole pulse**. It is a comparison between two specified classical receiver models. It would be misleading to call this the difference between classical physics and quantum mechanics. Neither conventional model imposes our rule for moving the entire initial pulse.

![Model ranges at high polarization, with the simulated test of access to the angle](justtheshares.png)

## Why the angle helps

Point a pencil almost straight up. When you tilt it slightly, its tip moves sideways much farther than it moves down. A receiver that knows which way the analyzer points can exploit that sideways shift and still reproduce every frequency. [The full calculation](almostaligned.md) finds the best saving for very small tilts. It uses a distribution of tilt sizes.

If all you see is the split between two pads, many different settings look identical. For a given incoming direction the settings that give the same split lie on a circle. Averaging round that circle cancels the sideways advantage. [The shorter proof](justtheshares.md) uses this cancellation to bound the amount moved. It remains valid if the device remembers which recipe the source used.

## An experiment with a programmable receiver

Record the initial split, the randomly chosen angle and the winning pad on the same launch. Compare those three numbers by the [registered test](justtheshares-protocol.md). The demonstration uses 2,048 launches per batch, accurate classical intensity readings and a separate bound on how polarized each input is. In simulations it detected the rule that used the angle in all 640 batches. One rule with incorrect answer rates passed just as easily as the correct ones. Always check the frequencies separately.

A violation could mean that a signal about the analyzer setting reached the decision circuit by another route. It could also indicate inadequate calibration. A single photon counter cannot supply these three simultaneous undisturbed readings simply by recording its clicks.

## A decision about the larger idea

A rule described as choosing the shortest transfer is incomplete until it says what can be measured, stored and moved. This matters for a time-based or holographic model too. A boundary that tells the receiver the new angle supplies a physical resource. A representation of the same data on a different surface does not explain how that resource reaches the device.

For predicting one ideal count, the usual squared projection still requires fewer ingredients. Here we gained a test of a receiver's access to information. The one-unit source and the exclusive final record remain assumptions. Next remove the source flag and ask what one monotone intensity response can achieve.
