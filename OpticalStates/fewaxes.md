# 44O · A finite dial can test the information bound

A source is given a direction. Before it knows what a second person will ask, it must send a classical record. The person chooses another direction and asks for a yes or no. The goal is to imitate a single ideal qubit, which says yes with probability $\cos^2(\theta/2)$ at angle $\theta$ between the two directions on the Bloch sphere.

**Could one classical bit always do this if both people shared an unlimited stack of random numbers?** Even with just 128 choices of direction on each side the answer is no under the independence assumptions below. That claim concerns the distribution over many trials. Each individual answer is still just yes or no.

![Angular grid and guaranteed information as resolution increases](fewaxes.png)

Think of a globe divided into latitude and longitude boxes. Choose a random point uniformly over its surface and use the center of its box. The polar boxes are smaller, so use them less often. Both people use the same globe, with independently chosen points. Only the scorer needs the precise points. In the left panel the dot area indicates how often a box is used.

A pessimistic calculation charges every point for the worst possible rounding. That costs us the result at 128 directions. Averaging the alignment is enough to guarantee over 1.10 bits. At 2,048 directions we can guarantee over 1.261 bits by elementary arithmetic. The dashed reference is the [published 1.238-bit numerical bound](fewaxes-protocol.md) for a different collection of directions. Our grid can demand substantially more settings. The right panel takes the best of five mathematical bounds at each resolution. Only one test was chosen for a possible experiment.

The conventional calculation is shorter. Take the squared overlap of two qubit states, or the transmitted intensity fraction of matched classical polarization modes. The cost enters when we require a classical message in advance of the later question. A freely transmitted analog wave can itself carry a continuous description. No one-bit restriction applies to such a wave.

[Proof](fewaxes-proof.md) · [Instrument, uncertainty and failures](fewaxes-check.md) · [Settings and weights](fewaxes-settings.csv) · [Plan](../RESEARCH_PLAN.md)
