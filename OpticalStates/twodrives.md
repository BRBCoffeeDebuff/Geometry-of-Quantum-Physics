# 43C · Two drives can fail to undo each other

[Proof](twodrives-proof.md) · [Simulation and instrument](twodrives-check.md) · [Prior work](twodrives-protocol.md)

Prepare a blank signal. Apply two controls in succession. Then reverse each control in the **same order**. If the controls add waves in two independent directions, the blank comes back. If each changes the frame in which the other acts, the second drive can turn a subtraction into an addition. Reversing in the opposite order always undoes the whole sequence in the ideal device.

Here is why this matters for a geometric theory. We have two models with the same least-slope geometry of vacuum noise in **every fixed direction**, the same correlations between pairs of readings and the same sharp budget for the energy of the mean wave. Even turning the analyzer continuously between repetitions fails to tell them apart. One model has independent waves. In the other, the two controls rotate the internal state of ordinary fermions. A third direction appears when the order changes. The rotations are in an internal state space.

![Return to the blank after four drives compared with independent fields and a spurious second edge](twodrives.png)

In the ring example a half-turn about the second axis reverses the first drive. Instead of canceling, the two copies of the first pulse double. A single pulse leaves a blank with probability .8825. The doubled pulse has four times the squared distance and a blank probability of .6065. The unrestricted independent model gives 1 after the four drives.

This is the familiar difference between adding two shifts and composing rotations. Standard quantum mechanics gives both answers once the drive generators are specified. A shared energy budget does not specify them. The next question is how little mixed information could certify independent components under the assumptions of [43B](meanpower.md).
