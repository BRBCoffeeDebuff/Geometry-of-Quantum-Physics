# 30M · When two photons look like one

[Research record](README.md) · [Screen and proposed test](triple-protocol.md) · [Mathematics](triple-proof.md)

The [previous argument](lamps.md) started with one excitation. Can we check that condition if neither lamp tells us how many photons arrived?

Imagine two photons traveling together in a coherent superposition of both taking A and both taking B. With the lamps at the ends of those paths, a perfect instrument always reports one lamp. Mix the paths at a balanced splitter and it can still report just one. Two different checks have missed the extra photon.

**Give one path a quarter turn of phase before mixing again.** The same pair now separates with certainty. That third setting tests what the other two miss.

## A three-setting guarantee

Choose one of these at random after the preparation has been fixed.

| Setting | What the two exits compare |
|---|---|
| Direct | A versus B |
| Balanced | Sum versus difference |
| Balanced with a quarter turn | Sum versus difference after turning B by 90 degrees |

These are the three perpendicular axes of the two-mode state sphere. For any pair of photons that respond to the same optics, **at least one third of the trials on average must light both lamps** with perfect detectors. This applies even to different frequencies if the whole apparatus treats them the same. With more photons it still holds. Whenever the first two detected photons go to different exits, both lamps already have a reason to light.

![One or two settings can miss every double. Three equally weighted perpendicular settings detect at least one pair in three. Loss can raise the apparent single-photon score.](triple.png)

The drawing on the left compares the hardest two-photon state for each arrangement. No choice of axes beats the three perpendicular directions at this task. The guarantee assumes the state cannot anticipate the setting. With light entering one trusted port and vacuum in the other, a single balanced splitter already provides the familiar stronger check. This study lets both inputs be unknown.

## Count the empty gates too

Use two independent threshold counters, each responding to each incident photon with probability .8. Suppose the four frequencies per 10,000 launches are close to these model predictions.

| Neither | B only | A only | Both |
|---:|---:|---:|---:|
| 2,352 | 2,565 | 5,019 | 64 |

Give one point for a single report, subtract 3.5 for a double, and give zero for neither. The mean score is .736. Divide by .8. **At least 92% of the input in this ideal probability table must have contained one photon.** A mixture with 5% vacuum, 92% one photon and 3% pairs attains the bound. A finite sample would need a confidence allowance.

If both detectors have the same unknown efficiency, the weaker score is the fraction of any click minus three times the double fraction. In this example it is .7456, which still certifies at least 74.56% single-photon weight at the population level. Lower scores require care. Two photons with half efficiency can yield a score of .5 with no single-photon input at all. The loss curve on the right was obtained in [earlier work on single-photon benchmarking](triple-protocol.md). The proof shows how it bounds this three-setting experiment with arbitrary photon number.

## One test and two ways it can fail

At the calibrated 80% efficiency, **45,000 points in 65,536 independent launches** challenges a source with at most 80% single-photon weight. Allowing .005 adverse mean score error gives [size below .000014 and power above .99999](triple-cost.csv) against the proposed mixture. The detector efficiencies, absence of extra light, response to multiple photons, recovery, time gate, mode coverage and analyzer phases need independent checks.

Two [counterexamples](triple-break.csv) defeat the inference. A second photon in a frequency band the detectors cannot see can go missing every time. A source told the setting can send both photons to the same exit every time. Neither the test nor an efficiency estimate from one calibration pulse excludes those possibilities by itself.

**Assessment.** The geometry replaces a search over optical input states by three directions. Conventional quantum optics gives the same proof. It uses a number description of light and a particular local law for turning photons into counts. Coherent classical fields with independent Poisson counting cannot reach the worked score. A different microscopic readout remains a separate hypothesis. A high score cannot tell us how a single launch acquired its outcome or its unit of action.
