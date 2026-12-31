# 44R · How much would the shared arrow have to know?

Two distant laboratories choose directions independently. Each records one of two signs. For an ideal singlet, either side alone sees a fair coin. At equal settings their signs are always opposite. At 60° they disagree three quarters of the time.

Give both laboratories a common random arrow. One reports the sign of its projection and the other reports the reversed sign. A uniform arrow gives only two thirds disagreement at 60°. The known way to get the singlet curve is to favor arrows pointing along or against the first laboratory's setting. The closer to perpendicular, the less weight they get.

![Uniform and biased arrows compared with singlet correlations and the information gap with noise](oneside.png)

That bias has a price. The arrow and the first setting are statistically dependent. Our proposed proof gives a minimum of **0.278652 bits of mutual information** for independent uniform directions when just the first setting can affect the distribution of the shared record. This matches a [published construction](oneside-protocol.md). Its sharpness and the equality argument rely on the repository's unreviewed lower bound. The graph on the right shows how much remains undecided when the contrast drops.

Why is this exactly one bit below the single-system result? Imagine putting the first laboratory's sign beside the shared record. Now the second laboratory has all it needs to answer a single question about whether the signs disagree. This is the original qubit probability problem. One sign can contribute at most one bit.

The usual quantum calculation is shorter. The singlet fixes the correlation to minus the dot product and either local result is fair. The hidden-arrow representation gives up independence of the record from a setting. It supplies no explanation of how separated choices and an earlier source become correlated. No message between the laboratories, influence from a future boundary or new geometry of spacetime follows from the calculation.

[Proof and equality cases](oneside-proof.md) · [Tests, timing and missed events](oneside-check.md) · [Plan](../RESEARCH_PLAN.md)
