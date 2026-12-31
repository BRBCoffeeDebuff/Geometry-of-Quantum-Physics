# 44Q · Can a locally perfect calibration choose the full law?

Imagine a hidden arrow inside a globe. For a yes answer it must lie in the half of the globe facing the analyzer. At first the analyzer points straight at the preparation. Every arrow lies in the yes half. Turn the analyzer just a little and only arrows near the rim can cross to the other side.

That rim is all that nearby tests can see. Redistribute the arrows at the center of the hemisphere and every small turn still gives exactly the same answer rate. Even a perfectly calibrated range of angles leaves room for a different law.

![Response after calibrating the first and last fifteen degrees and information cost of wider calibration ranges](endbands.png)

Suppose the calibration covers the first and last 15° of the Bloch sphere. In the remaining interior, spreading the arrows uniformly uses the least information among rotationally symmetric arrow models with the stated yes rule. At **60° it predicts 70.41% yes**. An ideal qubit gives **75%**, the squared cosine of half that angle. The altered model uses 1.198 bits per preparation on average. The full law requires at least 1.279 bits to this precision under [the earlier classical record bound](bias-proof.md).

So the proposed principle fails even when it is allowed to choose among more general classical records. There is already a cheaper competitor than every exact classical simulation of the full law. The green line is a lower bound for arbitrary records. The exact optimum for a fixed partial calibration outside the arrow family is open.

[44B](localangle.md) does recover the whole law if the distances inferred from triples of probabilities obey a triangle inequality. The example here violates it. The next physical question is why three tests should fit a common distance geometry. Local calibration and economy alone cannot do that work.

[Argument](endbands-proof.md) · [Numerical and possible experimental tests](endbands-check.md) · [Screen](endbands-protocol.md) · [Plan](../RESEARCH_PLAN.md)
