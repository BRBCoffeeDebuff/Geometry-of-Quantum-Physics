# 32K · When does a branch choice leave a record?

[Running record](README.md) · [What was already known](deadline-protocol.md) · [Derivation and tests](deadline-proof.md)

In [the divided-beam test](divide.md) an ordinary photon reaches a blue detector 62.5% of the time. A wave that always hands its energy to a brightest final pad can manage only 50%. Perhaps the wave chooses blue **before** the final split, but only on launches where that shortcut would help.

Keep the three beams away from the detectors a little longer. After they have passed a reference plane, make an independent choice.

* Send them to the original pads and count a single blue report.
* Or undo the blue split and interfere blue with orange. Sometimes turn blue through half a cycle first. Count a single report at the same designated detector in either case.

This gives two numbers. $B$ is the direct blue fraction. $D$ is how much the designated detector's rate changes when the phase flips. Every launch counts, including the quiet ones. The phase change occurs **after** the proposed decision time.

## A choice that can help only once

Allow the mechanism as much freedom as possible on each side of that plane. Early decisions can return any color but have lost sensitivity to the later phase. Other pulses can give any interference result but have to pay a brightest final pad on a direct test.

Suppose blue wins on 62.5% of direct trials. Only 50% could have done so by the final brightness rule. That means at least 12.5% of the launches needed the early route. If they have truly lost the phase, even perfect switching on the other trials can change the designated rate by at most 87.5 percentage points.

One coherent photon gives **96.82 percentage points** before losses. Its relative phase survives in both arms. In general the combined rule requires **$B+D\le1.5$**, versus **1.5932** for the ideal photon. The rule can even use the first switch position to rescue just the losing launches. Forgetting this freedom gives a stronger and false restriction.

![Tradeoff for adaptive and fixed timing and predictions of different recording laws](deadline.png)

## What a mark means

Imagine writing blue or orange on a small memory as the light passes the plane. If the two memory states are perfectly distinguishable and remain beyond reach, the photon rates after recombination lose all dependence on the relative phase. Coherently undoing the writing before recombination restores the effect. Merely ignoring the memory does not.

A proposed hidden variable could record a label for itself while leaving both wave components available. That control reproduces all measured probabilities in this experiment. It needs a rule for when the label matters. A signal revealing the later choice in advance also breaks the argument. This test cannot establish when an invisible decision occurred or that light used the future to choose its route.

The [simulated photon run](deadline-test.csv) passed the registered test. It is sensitive to lost photons. With 1% vacuum contamination the expected score fell below the cutoff, even though one simulated run fluctuated above it. The experiment tests a specified account of timing and readout. Quantum mechanics predicts the effect with ordinary addition of amplitudes followed by the usual counting rule.
