# 57W · Five mixers put a price on keeping two labels apart

[Proof](finitecollision-proof.md) · [Checks](finitecollision-check.md) · [Literature and protocol](finitecollision-protocol.md)

**If two separately readable amounts always travel intact, can they be kept apart at every exit?** Try five settings of a lossless four-mode device. Each uses the same two inputs, A and B. The other two inputs are blank. The settings deliberately keep some outputs fixed while changing the rest.

Suppose the individual tag rates have their ordinary calibrated values, and that the joint readings of untouched detectors stay the same. Then at least one of these settings must let the two amounts end up together on **at least 1.47% of launches**. The proof allows arbitrary correlations between the two destinations.

![Five mixers with repeated output directions and the effect of dropping each mixer](finitecollision.png)

One output, called $w$, occurs in every setting. Follow trials in which B goes there. If A cannot join it, two auxiliary settings force A toward one particular direction. Two more settings force it toward a second direction. The fifth setting contains both directions at once. A cannot go to both. The [proof](finitecollision-proof.md) works with unconditional probabilities, so no launches are lost to selection.

The 1.47% is a floor under weak assumptions. Ordinary propagation of two independent readable tags gives a largest collision rate of **18.08%** across these settings. If the only goal were to test independence, the [balanced splitter](tagcollision.md) is easier. The five settings test something weaker. They ask how well arbitrary correlated routes can preserve what two unchanged meters see.

A larger list can dispense with the individual tag rates except when both inputs go straight through. Conversely, the familiar Peres set of 24 complete bases failed for each of six input orientations checked. The number of settings alone was a poor guide.

**Physical limit.** For two identical electrons that leave no local evidence of their origins, there is no observation called “B alone went to $w$.” Applying this test to unobservable names would be a mistake. Different amounts can be labels only when they are conserved and locally resolvable. This conditional obstruction leaves open where the amount comes from.
