# 58O · How much was really left after the early gate?

[Proof](twolate-proof.md) · [Checks](twolate-check.md) · [Literature and protocol](twolate-protocol.md)

Suppose a late store has half a unit on average. Was it half full each time? Two gentle meters can tell under quite specific conditions. Each says yes 20% of the time for an empty store and 80% for a full one. Between those marks the chance grows on a straight line.

With a steady half and fresh noise the meters agree half the time. If the store arrived empty or full with equal chances, they agree 68% of the time. Each meter alone says yes half the time either way.

![Three explanations for 68 percent agreement and the cost of changing a half](twolate.png)

Now let the first answer move the amount. Change a half to 0.8 after yes and to 0.2 after no. That reproduces the **entire** empty-or-full table, including both ways of disagreeing. The mean absolute move is 0.30 units. Under the calibration and independence assumptions that is the least possible. A second meter that learns something about the first answer through a different route can do it with zero movement.

In a one-excitation quantum calculation multiply the two likelihoods for each occupation and then average. An ordinary random choice of empty or full gives the same readings. These meters cannot reveal a relative phase. An instrument would have to measure both labels on every stored pulse, check its response at intermediate loads and independently limit disturbance and shared noise. The readings alone cannot establish that the apparatus has a fundamental unit of action.
