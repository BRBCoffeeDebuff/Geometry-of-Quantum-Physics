# 37O · Did the whole payment go to one receiver?

[Argument so far](chain.md) · [Proof](joint-proof.md) · [Finite error bound](joint-finite.md) · [Measurement and data](joint-check.md) · [Prior work and protocol](joint-protocol.md)

**Count the silences.** Imagine many faint copies of a light pulse. Each is small enough that most trials give nothing at all. Suppose adding the readings from independent copies gives the same distribution as the original pulse. When a faint copy does register, how many receivers respond?

If one payment reaches two receivers, each registers activity. The apparatus as a whole was active just once. So compare the rate of activity inferred from each receiver with the rate inferred from the whole apparatus. The proper rate here is minus the logarithm of the probability of silence. Independent copies multiply silence probabilities, so these rates add.

For a 70/30 split, consider two ways to pay out one unit.

| First only | Second only | Half to each | Average fraction on first | Chance second stays silent at strength one |
|---:|---:|---:|---:|---:|
| 70% | 30% | 0 | .70 | 74.08% |
| 60% | 20% | 20% | .70 | 67.03% |

Even if we measure the **entire distribution of the total** and both average deposits, these devices look alike. Their individual silence rates differ. The second device has rates .8 and .4, adding to 1.2 while the whole apparatus has rate 1. That excess counts shared increments.

![Silence probabilities, coincidences and a bound for one finite subdivision](joint.png)

## Where the geometry enters

The [minimum surface over a time history](clock.md) assigns an action distance to each output wave. Orthogonal outputs add their squared distances. If silence follows the proposed exponential rule at the individual outputs and the whole instrument, their rates must add **exactly**. There is then no room for one increment to activate two outputs. Two different increments can still do so on one launch.

Another check is needed to find the amount. Give a report of one unit a score of one half. Two units score one quarter, and fractional readings use the same exponential scale. The average score and its average square tell us whether each increment has the proposed size. The [proof](joint-proof.md) uses no assumed quantum meter, exact one-unit indicator or initial independence of the ports. It does assume independent subdivision, exact zero readings and the calibrated relation between the wave and silence.

## Does that explain one click?

Only conditionally. In the first device at strength one, about 37% of launches are blank, about 37% give one unit and the remaining 26% give two or more. Among exactly one-unit launches, the first receiver gets it 70% of the time. That fraction was already encoded in the relative wave actions used for the blank calibration. A bright pulse can activate both receivers even when each increment has exactly one destination.

This is the familiar coherent-wave prediction, equally available to a classical random arrival model. Nothing here makes the pulse deliver **exactly one** payment every time. An independently heralded single excitation requires a separate preparation model. We have a way of checking two distinct features of a receiver. The action unit, the existence of records and the mechanism forming them remain open.
