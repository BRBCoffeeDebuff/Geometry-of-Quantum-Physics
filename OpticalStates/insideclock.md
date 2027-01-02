# 52B · A clock that lives between two waves

[Proof](insideclock-proof.md) · [Checks](insideclock-check.md) · [Literature and protocol](insideclock-protocol.md)

Put two waves in a box. Their orders can be $(0,2)$, $(1,1)$ or $(2,0)$. Keep all three possibilities coherent. The total is always two. Although neither arm alone shows a phase, a delay applied to one of them changes what the pair does when recombined. A shift applied equally to both only changes an overall phase.

Take amplitudes in the proportions $3:\sqrt6:1$. Send the two arms together to the [six-phase detector](sixclock.md). The right switch lets it reach **9.18% mistakes**. If we first learn which of the three order pairs was present and discard that record, the mistakes rise to **50%**. The order probabilities in each arm are unchanged. A separate coherent product with these probabilities gives **25%** mistakes. Randomizing its overall clock origin still gives 25%.

![The best error as the total grows, and preparations with the same order probabilities](insideclock.png)

We let the source choose the preparation subject to a mean signal order of at most half. A mean total just above **1.17447** now suffices to beat even a perfect earlier reading. Reaching the full 9.18% performance takes mean total at least **two**. A separate clock with finite mean never quite reaches that ideal. The source has changed. To get the advantage, the signal can no longer be required to be the old pure wave on its own.

This is the same calculation as adding amplitudes in a two-mode quantum interferometer. A classical three-component field with one normalized random sample also reproduces the ideal three-path statistics. Calling the arms quantum subsystems and interpreting their order as a count requires additional physics.
