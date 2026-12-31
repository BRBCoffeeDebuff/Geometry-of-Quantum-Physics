# 56D · Four preparations tell us what an empty input must produce

[Proof](seenblank-proof.md) · [Checks](seenblank-check.md) · [Literature and protocol](seenblank-protocol.md)

Imagine you can see only two exits of a device. Other light might leave somewhere else. Can you still infer anything about what the two visible ports must show with the input blocked?

Yes, provided you can prepare four particular waves and measure the **field including its phase**. Mix the empty state and the one-photon state coherently with equal weights. Set their relative phase to zero, half a cycle, a quarter-cycle and three quarters. At each exit measure the mean field. Subtract the means for opposite phases and square the lengths using the normalization in the [proof](seenblank-proof.md).

Suppose the first comparison gives strengths $0.375,0.125$ and the other gives $0.125,0.375$. On a separate run with the input empty, the visible exits together must produce **at least 0.0434 photons per use on average**. This prediction works even if we know nothing about the other exits. The device can be nonlinear and can leave information in a hidden memory, provided the same channel acts on every preparation.

![The visible lower bound depends on absolute response. Explicit channels reach it. Generic quantum maps can emit much more on vacuum.](seenblank.png)

## What changed?

The [previous test](blankphase.md) needed all ports to be collected. A normalized 75/25 split could be just a tiny part of the wave. Knowing absolute strengths repairs that problem. The price is a carefully characterized source and a common reference for measuring the fields. A coin toss between the empty state and one photon would erase precisely the response we need.

If a vacuum input really gives vacuum at the visible outputs, the two difference arrows have to be exact quarter-turns of each other there. A device can throw away part of the wave, yet it still has to respect that geometry in this experiment. Higher excitations need not follow the same rule.

The argument uses ordinary quantum mechanics, including a vacuum with a specified scale of fluctuations. It exposes a connection between phase and what the instrument emits. It cannot explain the origin of that scale.
