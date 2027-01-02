# 52S · Five turns to check an interval

[Proof](clockwindow-proof.md) · [Checks](clockwindow-check.md) · [Literature and protocol](clockwindow-protocol.md)

Two clocks can be perfectly synchronized with each other and both run fast. To check their common pace, we need an outside reference. In [the relative rotation test](spinread.md), turn both paths by the same extra angle. Set the reference to expect twice that angle. The remaining phase is proportional to the error in the total order.

Draw the turn at random. If we want an order within 0.1 of two, the sine curve on the left tells us how often to use each turn. It favors two and a half turns and never asks for more than five.

![The sine sampling law keeps the response nonpositive outside the central interval](clockwindow.png)

Only the green response stays at or below zero everywhere outside the shaded interval while retaining the exact central reading. That sign is valuable. Ten percent unwanted weight can no longer hide behind a very large order that happens to line up again. In an ideal run, 80% bright would guarantee **at least 90%** weight in the correct relative wave with total order strictly between 1.9 and 2.1. On that part of the wave the first order lies within .05 of two and the other within .05 of zero.

The clock limit follows from an established result by Logan. It gives the shortest **maximum** common turn for this full-strength comparison. It leaves open weaker tests. It cannot turn an interval into an exact unit, explain the supply of action or produce a detector record.
