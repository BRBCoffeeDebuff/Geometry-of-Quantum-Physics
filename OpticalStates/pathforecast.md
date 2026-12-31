# 58Y · Can information about the path explain the prediction?

[Proof](pathforecast-proof.md) · [Checks](pathforecast-check.md) · [Literature and protocol](pathforecast-protocol.md)

An early meter can help predict later reports simply because all the meters are looking at the same path. But if it knows the path too well, the two waves can no longer produce a strong fringe. This familiar complementarity gives a useful test of [the signed recording](signedhistory.md).

Consider two explanations. In the first, a register contains information about which path is occupied. Later probes have their own fresh noise. In the second, the register also has clues about the very noise that later probes will use. Both can fit the entire list of yes and no probabilities.

The test compares two numbers. Measure how well the written history follows the estimate from earlier signs, relative to a recorder that writes this estimate exactly. On other runs measure how much of the expected interference survives, giving more weight to times at which the next answers are informative. **The first number has to be at least the square of the second** if all the early register knows comes through the path and the register is calibrated.

![The shared list falls below the necessary limit set by its own interference](pathforecast.png)

At 64 bins in the example, the shared list retains a weighted 54.46% of the ideal fringe. Squaring gives a required score of 29.66%. Its score is only 15.40%. At eight bins this test misses the problem. Passing the bound alone cannot certify a device.

The experiment assumes a physically readable register with an independent measurement of its signed history. Ordinary quantum theory allows apparatuses with memory. A violation would question the restricted description of the apparatus, without establishing a failure of quantum physics.
