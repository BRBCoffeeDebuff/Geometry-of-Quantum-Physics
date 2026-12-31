# 58U · How finely must a wave record what a meter learns?

[Proof](softrecording-proof.md) · [Checks](softrecording-check.md) · [Literature and protocol](softrecording-protocol.md)

A good recorder need not chase every little change of an estimate. Give it a fixed error allowance and it can draw each new change as a short ramp. As the number of reports grows, the ramp spans more readings but about the same amount of physical time. Only past reports enter the drawing.

**With any fixed positive root mean square error allowance, both the mean action and the mean energy of the writing wave can stay bounded.** At 8,192 readings with a tolerance of 0.05 of the total share, a 319-bin ramp achieves error 0.04986 and action 0.42779 in the chosen units. The exact-writing example uses 0.95190. Neither example is guaranteed cheapest at this finite resolution.

![A universal lower bound and an actual causal recording, with exact and inexact targets](softrecording.png)

The number of time slices that matter to the leading cost is the smaller of the number requested and the reciprocal of the squared error allowance. Halving a sufficiently small error allowance can therefore expose about four times as many effective slices. The cost grows with their logarithm. The sharp statement concerns the leading term, with a bounded offset.

This concerns a **physical recorder** that writes a number as a wave height averaged over each bin. It says nothing yet about how precisely the actual stored signal must follow a probability, or how a detector chooses an individual outcome. An ordinary calculation updates a probability without paying for this extra wave.
