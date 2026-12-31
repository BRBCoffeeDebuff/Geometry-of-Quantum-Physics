# 58F · Two trips through a four-door sorter

[Proof](returnmodes-proof.md) · [Checks](returnmodes-check.md) · [Literature and protocol](returnmodes-protocol.md)

A light pulse can have many shapes that look identical to a slow meter. Imagine a device that recognizes six shapes and splits each equally between a different pair of exits. Send the six shapes equally often. Every trial gives two whole readings out of a total of two. Even standard averages of how the four groups of modes overlap match those for three copies of the [tetrahedral sorter](sameinstant.md). We have just built a classical imitation. The six shapes already contain the choice of pair.

There is a way to catch it. Put a phase reversal on two outputs, send the wave backwards using the inverse optics, and keep the part that returns to the input channels. Repeat the operation on that part. With the ideal sorter the wave now has **one third of its original amplitude**, shape and phase intact. In the imitation the whole wave returns. Interfere the result with a negative one-third reference. Measure the remaining power. Try all three ways to divide four exits into two pairs.

![The ideal sorter and classical imitation agree on average overlap and summed first returns. Their residual powers disagree. Bounds hold for arbitrary unresolved modes.](returnmodes.png)

Sum the three residual powers as fractions of the original power. If the average sum is at most 0.01, any linear lossless wave device can give whole pairs on at most 2.25% of the trials. That falls to 1.5% if no single port can take more than half the total from any input. The result also bounds imperfect pairs.

The test assumes accurate reverse optics and the same input statistics during calibration and operation. Send a different shape for calibration and the device can pass. The comparison concerns continuous power readings. Two actual particle counts can occur at an ideal sorter without any conflict with this bound.
