# 35W · Can one geometry explain the joint probabilities?

[Mathematical argument](gram-proof.md) · [Numerical test and cost](gram-check.md) · [Research plan](../RESEARCH_PLAN.md)

Imagine giving every preparation of light a point on a map. Each has a matched test. It passes its own test with certainty. If preparation A passes B's test with probability $P$, put their points a distance $\sqrt{1-P}$ apart. Allow as many directions on the map as needed.

**Suppose all those distances fit in a single Euclidean space.** With calibrated one-input wave propagation and energy division, this is enough to recover the ordinary probabilities of counting identical bosons in a passive network. It is a conditional reconstruction. The map describes preparations and tests. It is a different mathematical object from the [sheet spanned by a light history](../ActionScale/boundary.md).

## A balance point

Compare two ways to prepare a set of pulses. In one, put definite numbers in each input and choose the numbers with the calibrated splitting probabilities. In the other, divide a single occupied input into several paths and randomize their relative phases. [We previously assumed](scramble.md) the two procedures gave the same final probabilities.

The one-input laws let us compare a random member of either set with a matched test drawn independently from either set. The average pass probabilities within the first set, within the second and across sets all agree.

What does that mean on the map? Place a weight at each point equal to how often it is used. **The two balance points must coincide.** The squared distance between them is half the sum of the two within-set pass rates minus the cross-set rate. Once the balance points coincide, both sets give identical average probabilities in any complete matched measurement on the map. The [phase calculation](scramble-proof.md) then gives the full distribution. It can do so even when light enters through several ports.

## A way for the picture to fail

Take the [three-detector alternative](reverse.md), which preserves each individual histogram. It passes **every triangle inequality** on a list of 24 preparations. Yet the two balance points would have to be both coincident and distinguishable. Combining the individual comparisons gives a negative squared length. The map is impossible.

![Every triangle test is positive. A comparison of two weighted groups produces a negative squared length for the alternative.](gram.png)

The [direct test of this geometry](gram-check.md) has a severe cost, about 10.8 billion launches in the conservative design. The [single joint measurement](reverse-check.md) tests that particular rival with far fewer launches. No experiment has been performed.

The balance-point argument helps explain why phase scrambling can be equivalent to a mixture. What gives actual detectors this geometry? Standard quantum theory supplies it by representing pure preparations with projectors. The converse here assumes that all the distances are consistent, plus an energy record and a calibrated wave law. It leaves the action scale and the actual occurrence of a single lasting result open.
