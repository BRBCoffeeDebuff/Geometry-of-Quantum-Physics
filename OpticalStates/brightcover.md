# 45I · All the paths carry the signal

[Plan](../RESEARCH_PLAN.md) · [Previous](manyshutters.md) · [Literature and frozen comparison](brightcover-protocol.md) · [Proof](brightcover-proof.md) · [Checks and experiment](brightcover-check.md)

Imagine a light pulse taking fourteen routes to two detectors. With all routes open, half the power comes out on each side. No power is lost. On the left, two routes carry reversed waves. They can erase the contributions of **any** two ordinary routes. On the right these same two routes supply half the final wave amplitude. They earn their keep twice.

What if you measure the rate of simultaneous clicks when at least one side should be completely dark? With just 72 shutter settings, including the all-blocked reference, zero doubles there imply zero doubles at full transmission **if the double-click rate itself contains at most single-route and pair terms**. The apparatus stays fixed. There is no need to declare in advance that exactly one quantum entered. There is a need to explain that restriction on how paths combine.

![Each route's signed contribution to the two fields, then the tight bound on all-open coincidences as errors increase.](brightcover.png)

For instance, permit up to one double in ten thousand launches in probability at each dark setting. The worst allowable all-open rate is **4.81%** under that path rule. The error multiplier 481 is sharp. Knowing only that the dark rates are small leaves considerable room for mistakes.

## Try breaking it

Send **two** ordinary photons in the same incident mode. At every dark setting they still cannot divide between the two watched ports. With everything open each photon has the same two possible exits. The probability of one at each is $2(1/2)(1/2)=1/2$. Multiplying the two optical powers can introduce four-route terms. The table falls outside the hypothesis.

Even measuring both individual rates for every setting would leave a loophole. Use two independent coins with probabilities given by the two optical powers. They reproduce ideal single-photon individual rates, including all cancellations. They produce 25% doubles and 25% blanks at full transmission. That classical rule fails the very same joint test.

Standard single-photon optics is shorter if we know the source. A passive device preserves excitation number across its output and loss modes. With one incident quantum and ideal detection, a simultaneous click is impossible. The geometric argument replaces knowledge of that number with an assumption about the *joint* statistic. It does not yet make that assumption cheaper.

**Status** — Conditional proof and numerical checks. The device gives a clean link between cancellation and exclusivity. A pair of complementary rates plus exclusion would imply exactly one record. Even that would leave the amount of action carried by a record unexplained.
