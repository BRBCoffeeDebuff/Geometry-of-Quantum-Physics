# 59A · Can the cheapest record choose the detector?

[Proof](jumpcost-proof.md) · [Checks](jumpcost-check.md) · [Literature and protocol](jumpcost-protocol.md)

Imagine a meter watching two equally bright paths. In one version it occasionally tells you the path with certainty. In another it sends many unreliable hints. Both can wash out the same fraction of the interference at every time. Now ask a separate wave to draw a graph of the meter’s estimate. Does the [least action on the time surface](../ActionScale/boundary-proof.md) pick a winner?

**What we ask the wave to draw reverses the answer.** Set zero at a half share. Put complete certainty at either end of a scale of length one. We can space the marks evenly in probability, or evenly in the angle of the two real amplitudes. At a 75% estimate the first scale reads 0.25 above center and the second reads only 1/6 above center.

![The sudden choice lies between the two weak-probe costs](jumpcost.png)

For an interference amplitude falling to $1/e$, the fine-resolution numbers on the graph approach **0.19225** for weak hints recorded as shares, **0.15803** for a sudden choice on either scale and **0.10134** for weak hints recorded as angles. Multiply by the squared height calibration and by $\log(n)/\pi$ to get the leading action for $n$ updates. At finite resolution the bounded terms also matter.

Even the winning share score admits another history. A meter can favor one side partway through, then sometimes take that hint back. It ends up just as economical to leading order. Insist on the minimum **at every deadline** and the ambiguity goes away in this balanced, phase-preserving case.

Ordinary diagonal quantum measurements give all these histories. So can an ordinary calculation about which of two alternatives is true, supplemented by an amplitude rule for interference. Random phase kicks can erase fringes with no path information at all. No actual detector must draw a graph, and the writing wave carries an added cost of its own. The [earlier grouping argument](../RayGeometry/jumps.md) needed a different physical requirement.
