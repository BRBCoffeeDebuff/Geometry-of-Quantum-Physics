# 44D · Predict a 70/30 rate using two different angles

[Program](../RESEARCH_PLAN.md) · [Prior results](halfturns-protocol.md) · [Proof](halfturns-proof.md) · [Simulations and test](halfturns-check.md)

Put the target setting 66.42° from the start of a semicircle. We want to predict what a yes/no detector will do at this separation **before taking that measurement**. Instead measure the two half steps going from the start to the target, then the two half steps going from the target to the opposite pole. The calibration uses separations of about 33.21° and 56.79°. These are angles between points on the sphere of states.

Assume that the opposite poles never match and that the angles calculated from binary rates obey the [triangle inequality](localangle.md). For each of the two step sizes average the two yes rates and translate the average into a contrast by doubling it and subtracting one.

| Step | Example yes rate | Contrast | What follows |
|---|---:|---:|---|
| 33.21° | 91.833% | 0.83666 | Target at least $0.83666^2$, about 70% |
| 56.79° | 77.386% | 0.54772 | Target at most $1-0.54772^2$, about 70% |

The two predictions meet. These example rates are conventional qubit values. The calculation works with measured rates too, in which case it usually gives an interval. It needs no common set of arrows, differentiability or infinitely fine scan. A conventional calculation for a known qubit takes the squared overlap immediately.

![Two midpoint comparisons and the held-out rate predicted for a variety of response tables](halfturns.png)

Try an artificial device that changes only a narrow range of angles around the target. The two measured rates stay put and the target rises to 80%. That breaks the triangle test. The target frequency is genuinely held out of the calibration data. It still enters the **hypothesis** that the distances fit together.

## A single statistic for a whole globe

Draw a random number uniformly between zero and one. Take its cube root and use that as the cosine of the separation. Place the pair with a fresh, uniformly random orientation and score a miss. Under the geometric assumptions, **the long-run miss rate is at least one eighth**. If it reaches that lower limit and the responses are continuous, every pair on the globe has the usual qubit match probability. Some trial orientations have to be separated by very small angles, but no trial receives a huge numerical weight.

There is a catch. This recipe tests only acute separations. A table that changes only obtuse angles passes it, at the price of violating one of the geometric comparisons. Finding a reason for those comparisons is still necessary. A lower limit also leaves open why the physical apparatus would reach it.

This test concerns frequencies of binary readings. Next return to the two separate deposits and ask whether the cost of changing the splitter and the fluctuations of the deposits could explain both *where* and *how much*.
