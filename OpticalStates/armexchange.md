# 54W · A phase reversal exposes a hidden exchange

[Proof](armexchange-proof.md) · [Checks](armexchange-check.md) · [Literature and protocol](armexchange-protocol.md)

A pulse goes to two sites with probabilities 70% and 30%. Both detectors can swap energy with a shared store. Imagine that the store already contains a second copy of the pulse. When the devices exchange the two copies locally, the outputs look exactly right, and the store is still in its initial state. Nothing in that measurement tells us which copy we received.

Now reverse the phase of one arm. Both local meters still report energy on 70% and 30% of the launches respectively. Bring the store halves together later and test whether the original wave is back. Direct delivery passes every time. Exchange passes just **16%** of the time, the square of $0.7-0.3$.

![The direct, exchange and mixed devices have different joint returns under phase change. A mixed device can also retain energy on both sides.](armexchange.png)

The blue curve shows a third possibility. At phase reversal the sites both receive energy 21% of the time and neither receives energy 21% of the time. The store supplies or keeps the difference. Counting only runs with a single receipt would erase this evidence.

The same calculation works when a separate timing mark changes. One geometric distance between the two marks, together with measurements made by illuminating each arm separately, predicts the entire scan under an exact reset assumption. Even a complete scan can be ambiguous. In a balanced example, different devices change the left meter's answer on 25% and 75% of the separate-arm trials and give identical plotted quantities. The observed distance is between possible waves in a register. It provides no evidence for a faster path through space.
