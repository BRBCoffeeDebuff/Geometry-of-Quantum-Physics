# 55N · One budget for every reachable state

[Proof](allstates-proof.md) · [Checks](allstates-check.md) · [Literature and protocol](allstates-protocol.md)

When two switches interact, the wave can move into a part of the apparatus where a change is much more expensive than it looked at the start. The [previous example](oneorder.md) used exactly that trick.

Require the same spending limit for every wave the apparatus is designed to handle, including coherent combinations of reachable states. Measure expense in units of absolute phase rate. The cheapest limit that permits perfect reading of the three phase patterns is **one**. At the minimum the controls act on the prepared wave like separate switches on three arms, possibly with both directions of turning. The coherent meter test again gives one mark.

**Can we just measure the average over the nine calibrations?** We tried building a smaller meter by removing a direction the original phase test did not need. It reads all the patterns. Its average cost on the nine outputs is only 0.953. Yet the chances of an incorrect number of marks are **37.3%**.

![Average and maximum meter costs, and a count test for interacting controls.](allstates.png)

The largest cost among those nine states is 1.021. A limit tested separately on each would catch this example. The largest cost over all states is 1.225. Whether the nine individual upper bounds suffice in general is open.

This result trades an assumption of independent switches for a stronger assumption about the whole apparatus. It permits both positive and negative rates and never supplies a fixed total rate. It does require a reference and control of the entire operating space, a demanding calibration. A simple one-excitation quantum model gives the same ideal probabilities with fewer steps.
