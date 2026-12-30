# 52L · A return test that sees the whole wave

[Proof](orbitreturn-proof.md) · [Checks](orbitreturn-check.md) · [Literature and protocol](orbitreturn-protocol.md)

The [single missing frequency](weakline.md) was a bad experimental target. Instead prepare the same pure wave, mix its occupied path with an empty one, and ask whether the entire wave has returned to its original state. Choose the transmitted fraction uniformly between zero and one on each trial. The angle of the mixer itself should **not** be uniform.

For the usual order-two wave, the return probability is the square of the transmitted fraction, averaging **one third**. Any alternative in the tested class with at least 10% of its weight in higher rotations gives at most **27.2%**. This test does not need a detector that recognizes negative energy. It needs a trusted test for the whole initial state.

![Sharp upper envelope on return and the negative orders hidden from a single line](orbitreturn.png)

The idea is simple. An ordinary order-two wave occupies three independent directions when we mix the two paths. The hidden alternatives need at least five. Randomly turning the wave spreads its weight over those directions and makes it harder to come home. This is conventional quantum symmetry. It explains why a measurement of the whole state is useful.

There is also a geometric statement about the time history. Turn one path smoothly through a cycle and draw the evolving wave on a circle. The smoothest extension of that drawing to the inside costs more for every higher rotation, on average. The ordinary wave is exactly the cheapest, given the assumptions. Neither random mixing nor this minimum explains why the source began with order two.
