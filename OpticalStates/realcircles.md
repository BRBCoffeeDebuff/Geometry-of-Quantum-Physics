# 55T · One surface rule for every input direction

[Proof](realcircles-proof.md) · [Checks](realcircles-check.md) · [Literature and protocol](realcircles-protocol.md)

Imagine varying two real input waves of equal strength. Start with one, move smoothly to the other, then to the negative of the first and back around. The pair must be perpendicular in the ordinary geometry of the input controls. Draw the response of a machine during that trip. Fill its outline with the smoothest disk and charge for the squared slopes. Repeat with pairs drawn uniformly in every orientation.

**If the output always has unit length, its mean is zero and its average surface cost is the least possible, the machine must be a real linear map preserving lengths.** We need no prior decision about which pairs of inputs are the real and imaginary parts of a wave. This strengthens the [separate circle result](signeddisk.md). The physical reason any machine should minimize this cost is still missing.

## What a reader sees

Divide the input into perpendicular groups. Give each group a reversible switch that can change its sign. Interfere all combinations of switches. In the minimum model exactly one switch is marked. The fraction in each possible answer is the squared length of that group. So two pieces of lengths $\sqrt{0.7}$ and $\sqrt{0.3}$ give 70% and 30% of output intensity.

For an ordinary linear machine the proof takes one line. Flipping one group changes only its contribution, so adding and subtracting the outputs isolates each contribution. The minimum argument explains when we can infer that linear rule from a requirement on all input circles. Interpreting the fractions as probabilities of individual events is a separate step.

![Cost by spherical harmonic degree and the quadratic response that nearly minimizes cost in high dimension yet always fails](realcircles.png)

## A dangerous near miss

Let the machine form every pairwise product of input components and remove the constant average. Normalize the result. In 256 real dimensions it costs **only 0.39% extra**. Yet it is insensitive to reversal of the whole input. The switch reader can only report an even number of marks. It fails on **every launch**.

One short comparison is much harder to fool. Pick a starting point on a random great circle and move the same random distance in each direction. The two new input arrows add to twice the starting one times the cosine of the angle. Compare the corresponding output arrows by interference. A linear machine cancels perfectly. The quadratic machine puts about 31% of the power into the comparison port. No observation of every fine wrinkle of the surface is needed.

## Where the complex numbers went

A real length-preserving map transports any supplied quarter-turn to its output. It even works in three real dimensions, where a quarter-turn squaring to sign reversal on the whole space is impossible. In four dimensions two allowed choices predict opposite answers in a ray comparison. A surface can recover linear propagation and still leave open what counts as the same physical phase. That is the next missing input.
