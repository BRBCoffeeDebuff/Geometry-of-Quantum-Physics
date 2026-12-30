# A whole wave can go wrong while each path looks nearly right

[Plan](../RESEARCH_PLAN.md) · [Literature](coherentfault-protocol.md) · [Proof](coherentfault-proof.md) · [Checks and data](coherentfault-check.md)

Put 64 optical paths into two banks of 32. Build a storage device that exchanges the **uniform wave** of one bank with the uniform wave of the other, with one sign change. Leave every wave orthogonal to these two alone. Undo the exchange on retrieval.

Try sending the light down one path. Only a little of that input belongs to the uniform wave. The mean fraction outside the intended receiver at storage is **6.15%**. Now feed all 32 paths on the left with perfectly matched phases. The entire energy goes to the right. An ordinary return check sees nothing wrong with either input.

![An exchange of two spread-out waves can evade individual checks. Binary delay patterns expose it.](coherentfault.png)

## What the delays reveal

The [on or off patterns](crowding.md) are designed so any two paths get different delays often. The exchange no longer cancels on the way out. A local delay can mark the group that actually held the wave. At 16 paths the example fails the randomized optical test on 11.72% of launches. There is a [38-launch comparison](coherentfault-check.md) against this particular exchange.

More generally, under the stated quantum assumptions these patterns bound the error of **every** input, including combinations we never tried separately. The trick is to compare the same question about stored energy before and after a delay. Its true answer cannot change under a local phase. If the returned light is also nearly right, this limits interference between the paths in the answer to that question. We give the algebra in the [proof](coherentfault-proof.md).

The good news is the scaling. For fixed tolerated error the ideal launch count can grow linearly with the number of paths. The current constants are poor. At 16 paths one conservative sufficient test to guarantee a worst error below half would need **over 21 billion** flawless launches and perfect calibration. That number is a limitation of the proof. It is no reason to build that experiment.

This checks what a receiver can have held given calibrated local phases and quantum interference. Continuous waves already explain the exchange and its reversal. The argument still uses a quantum energy budget, coherent storage, probabilities and a trusted link between energy and time.
