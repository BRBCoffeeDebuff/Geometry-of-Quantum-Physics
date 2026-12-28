# 26V · Four unknown curves collapse to one

[Research record](README.md) · [Prior work and test plan](axes-protocol.md) · [Proof, exceptions and accuracy](axes-proof.md)

[The last experiment](verify.md) broke an assumption. A wave identified by a distant tag can respond differently from a wave prepared locally, even if both pass the same test perfectly. So set the local comparison aside entirely. Keep every launch from the pair source and ask what its **own** records must look like.

A left station can choose one of two settings. Each prints either + or −. That gives four possible tags, each associated with a direction on the sphere. The four directions make [a square](square.md). The right station can aim an analyzer anywhere. Think of its reading as the answer to a question about direction.

Make a weaker promise **about agreement between preparations**. Each tag can have its own rule for the chance of answer A. The rule may depend on the angle from its assigned direction, with any shape at all. It must give A when aligned and B when reversed. There is also a new symmetry restriction. Walking around a circle of equal angles must leave that tag's response unchanged.

![Exchanging two projections, the common angular response forced by the hypotheses, and an example that fails the equal-angle check](axes.png)

## How to weigh a tag without assuming a coin

Choose two analyzer directions that exchange the angles to the first two marks and leave the other two angles alone. In the second left setting the total A rate cannot change. If changing the left setting cannot send a signal, the first setting must also keep its total. Three such exchanges connect the aligned and reversed tests. They force equal tag frequencies, provided the receiver setting also leaves the tag frequencies alone. This uses [six concrete analyzer positions](axes-settings.csv) for each pair at the chosen geometry.

Now use every orientation. One can break each unknown angular curve into its constant part, a slope in the cosine and finer ripples. A ripple pointing one way generally cannot be canceled by three others pointing in the other directions. At the chosen square height all the finer ripples must disappear. There is just one possible slope shared by all four. The two endpoint checks fix it.

**Result.** At sphere angle $\theta$ the chance of A given the tag is $\cos^2(\theta/2)$. At 60° it is 75%, so that particular tag and A occur together on 37.5% of launches with its left setting. If the assumptions hold for the complete right log ending in A or B, the whole record has the same two endpoint laws across the four tags, mixed in these proportions.

The ordinary quantum calculation squares two amplitudes and reaches this answer immediately. The longer argument explains which symmetry and consistency tests force that answer **within this experiment**. It no longer needs an independent preparation with the same response. It still needs the square of directions, correlation with perfect endpoint verifications, a direction-only response for each tag, both marginal checks and an ordinary probability model for records. The two derivations differ in their assumptions. We have no evidence of a departure from quantum mechanics.

## What breaks the argument?

Keep the right analyzer perpendicular to the first pair of directions. Move it from the north to the south of the sphere. Both positions are 90° from each mark of that pair. In the deliberately altered example on the right, the chance of + together with A changes from 37.5% to 12.5%. The total A rate stays at 50% and so does the total + rate. All aligned and reversed tests still work. An extra dependence on which way the analyzer points around the tag defeats the proof. [Simulated joint counts](axes-counts.csv) · [Error budget](axes-test.csv).

Two special square heights also hide genuinely nonlinear angle laws. The [technical note](axes-proof.md#when-the-result-fails) gives examples and distinguishes a matching test from an exact relabeling of the two outputs under reversal at every angle.

**Decision.** The direct comparison can be dropped for this narrower question. The remaining issue is physical. Does a real receiver following a common rotation necessarily have the required symmetry about each tag? Or can a quantum device pass the endpoint tests and still carry another direction?
