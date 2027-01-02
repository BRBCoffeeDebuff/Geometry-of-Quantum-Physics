# 54J · When nothing arrives, where is the qubit?

[Proof](silentletter-proof.md) · [Checks](silentletter-check.md) · [Literature and protocol](silentletter-protocol.md)

A source with two different internal states at the same energy can send an unknown qubit at an average cost of **three quarters of a photon**. This is the exact minimum in the model below. The field has three independent ways to carry one photon and one way to be empty. There is no second line from the sender to the receiver.

There is a catch. The receiver must handle a coherent combination of silence and light. A receiver that first asks whether anything arrived can lose the message.

![Minimum mean in several dimensions and the effect of counting before using the same inverse](silentletter.png)

Here is a way to see the accounting. Prepare an entangled pair of auxiliary qubits. Leave one half at the source. Combine the other half with the message in the four directions used in quantum teleportation. Encode one direction as vacuum and the other three as different one-photon waves. Keep the four alternatives coherent. Undo the change of coordinates at the receiver and the qubit is back. The source pair is generated as part of the encoding, with energy supplied as in the [proof](silentletter-proof.md).

What if someone measures the number and gets zero? **In this example, the message is then at the source.** The alternative directions together erase all dependence of the unconditioned source state on the message. Only a comparison of records reveals that conditional recovery. Sending a message by doing nothing is impossible here.

The [one-step result](quietqubit.md) counted only one store state at each energy. That restriction mattered. This cheaper construction requires an additional physical resource at the receiver, a calibrated phase reference. Its price is still missing from the end-to-end account.
