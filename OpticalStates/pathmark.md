# 52Z · The cheapest reliable way to mark one path

[Proof](pathmark-proof.md) · [Checks](pathmark-check.md) · [Literature and protocol](pathmark-protocol.md)

Suppose three or more paths can be rearranged. Put a signal on the first one. Ask a receiver to identify where that path went, even if every path also received an unknown phase change. We no longer specify how many turns the signal carries.

Under the [uniform surface budget](commonbudget.md), the least costly perfect mark has **one unit of absolute phase order**. Changing the mixer can move the unit between paths. The same detector calibrated on the unmixed paths gives the usual squared wave amplitudes as probabilities. For example, if the first column of a splitter is $(\sqrt{.7},\sqrt{.3},0)$, the marked path is reported in the first two exits with probabilities .7 and .3.

![A cheap mark that loses its phase reference, a pair that costs too much, and two winding signs with identical path readings](pathmark.png)

A cheaper idea stores part of the message in a wave shared by all three senders. It costs only two thirds as much. A half turn reduces its calibrated success rate from certainty to one in nine. Another mark uses both a wave and its conjugate. It always names the right path and has average cost one on three paths. The worst mixer costs 4/3. That difference is exactly why the choice of budget matters.

The cheapest mark can wind forward or backward, or contain both orientations. A separate clock can tell the difference. This result uses the quantum rules for an ideal measurement. It explains how a particular **representation** and a unit-sized phase response follow from an optimization task inside that framework. It does not explain why nature minimizes the budget, how many joule-seconds one turn represents, or why a single record happens.
