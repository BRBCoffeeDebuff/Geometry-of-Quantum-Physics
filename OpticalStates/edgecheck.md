# 58T · Can we test the recording cost without checking every sequence?

[Proof](edgecheck-proof.md) · [Checks](edgecheck-check.md) · [Literature and protocol](edgecheck-protocol.md)

There are more than a billion strings of 30 yes-or-no answers. Fully checking such a table in the lab looks hopeless. Can we learn what a wave must do from two averages instead?

First try the measurements that [exposed the cost of moving the contents](weakcurrent.md). A controller remembers just the latest sign to set the amount, and uses the clock to fade the phase contrast. It matches **every neighboring pair and the mean fringe at every time**. Yet it can write the changing amounts in time bins with bounded mean action as the number of bins grows. Counting the movement did not count the cost of a surface.

![The reference and the imitation give the same mean phase contrast. A mixer adjusted to past reports distinguishes them.](edgecheck.png)

Here is a more demanding choice. On some launches take the entire string of reports. From it calculate how much the predicted shares differ between earlier and later bins, giving closer pairs more weight. On other launches interrupt at an unpredictable time. Use the earlier signs to adjust a mixer so the predicted wave would leave one output dark. Record the fraction there, including failures.

The ideal probe gives zero there for every history. In the 64-bin simulation the last-sign controller gives **23.98% on average**. Even small leakage places an upper limit on how far the stored share can be from the predicted share. The two averages together give a lower limit on what it costs another wave to write the actual share over time. This test does not need to assume the reference probability of a single string.

The simplification comes with a hardware cost. The mixer must be set correctly for the earlier reports without giving the controller a chance to change the wave after learning the test. An ordinary quantum instrument predicts the same darkness. This is a way to test physical models of the record, with no new prediction about fundamental light propagation.
