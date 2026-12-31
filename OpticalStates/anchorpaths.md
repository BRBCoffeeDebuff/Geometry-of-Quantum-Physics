# The same average can hide different destinations

[Plan](../RESEARCH_PLAN.md) · [Prior work](anchorpaths-protocol.md) · [Proof](anchorpaths-proof.md) · [Tests and data](anchorpaths-check.md)

The [two-receiver argument](movingmean.md) has an important limit. Give a memory 32 possible paths. Use the same two local delay patterns that [worked with a fixed energy](arcaddress.md). Keep an upper bound of one target unit on the average energy when each path is used equally often.

**The light can look perfect while the intended receiver gets less than a third of its energy.** This happens even with equally spaced points on the quarter circle. The memory stores a little extra on the end paths and saves enough on the interior paths to balance its books.

![Where the energy goes for the second path of 32, and how a different mixture reveals an excess.](anchorpaths.png)

Look at the second path. The intended receiver holds either 17.45% or 30.79% of target. In the first case most of the energy goes to the first neighbor and in the second to the third. A hidden part of the apparatus carries the same response to a given delay whichever path entered. Comparing just the returning light cancels that common response.

## Two ways to close this loophole

* **Change the independent energy calibration.** Give 40% of its weight to each end path. Spread the other 20% over the remaining paths. This already exposes the particular deceptive device. To get a general theorem with two patterns, also use shorter delays, a maximum phase of .25 radians at the target energy.
* **Keep equal weights.** Give each receiver three delay coordinates instead. It should have one large setting, one small setting and one zero, with the axes themselves included. A suitable arrangement works with a maximum phase of .10 radians. The zeros provide paths on which the concealed phase would have to cost energy.

These results use ideal data, a baseline comparison, an optical reference for the labels and a genuinely conserved total during each intervention. The energy calibration and optical state test different things. The mixture bound must hold for the same capture operation as the optical experiment. There is no postselection of favorable trials.

The geometry explains how to expose a poor measurement. It does not explain why the device should obey the ideal response law. The three-pattern design can also crowd many directions near one another and be difficult to implement. We have no general proof that two patterns are impossible under equal weights.
