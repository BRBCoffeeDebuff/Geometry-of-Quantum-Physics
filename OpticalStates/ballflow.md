# 43V · Does the simplest filling make the device simple?

[Research index](README.md) · [Question and literature](ballflow-protocol.md) · [Proof](ballflow-proof.md) · [Test](ballflow-check.md)

Think of programming a device at every possible pair of complex input amplitudes. Keep their combined strength fixed. Four real numbers subject to one constraint put the settings on the surface of a four-dimensional ball. Each setting specifies a unit vector of outgoing waves. The surface records **how the machine responds to different preparations**.

Give a common phase turn at the input exactly the same effect at the output. Now extend each real output component inside the ball as smoothly as possible in the sense of minimizing integrated squared slope. With a simple change of scale and zero, that one energy gives exactly the mean cost measured by sweeping the phase controls in all possible input bases. No physical interior was assumed. This is a mathematical example of holography in control space.

## Try to make the device relax

Allow each programmed output to move downhill in that energy while keeping its length fixed. Imagine a response with equal power in a straight copy and a cubic distortion of the input, carried by different outputs. After two calibrated units of adaptation the fraction in the distortion falls from 50% to 1.80%. A phase meter can pick this up. Its chance of recording anything outside the two desired shifts falls from 25% to 0.90%.

![Cost during relaxation and probability of shifts outside the two desired labels](ballflow.png)

Start instead with **only the cubic response**. The filling pulls everywhere along the local vector. Preserving length cancels that entire pull. Even after unlimited adaptation this exact response stays put. It is unstable to a small admixture of the linear copy. This rules out selection from every starting point. It leaves selection from typical starting points open.

## What changed

One interior calculation replaces a family of disks for these two controls. The usual account of the same example would simply evolve two amplitudes with different decay rates and keep them normalized. It gives the same answer in fewer steps. The value of the ball is that it also treats deformations outside this example, including a sharp small-distortion rate.

The device would need a memory of responses across settings, a means of implementing the coupling between them, a power supply and an adaptation clock. This time is distinct from light travel, the phase sweep and any wait for a count. No detector outcome is selected during this calculation. Next remove the need to compare common phases by studying the output **ray** directly.
