# 57Y · What if the steady modes themselves fluctuate?

[Proof](unsteady-proof.md) · [Checks](unsteady-check.md) · [Literature and protocol](unsteady-protocol.md)

**A little noise can hide unequal signals. If we can bound the noise everywhere, it cannot hide a large difference indefinitely.**

The [earlier comparison](commonheight.md) needed inputs that give perfectly steady readings when sorted in any direction within their occupied space. Now allow them to fluctuate. Divide one input equally with an empty channel and save both numbers on every trial. If both numbers rise together, the input itself may have become brighter. If one rises as the other falls, the splitter may be redistributing what arrived.

Use minus four times their covariance, a measure of how much they move oppositely. Call this squared amount $D$. At a balanced splitter it equals four times the variance on one output minus twice the variance of the undivided signal. The latter variance can be measured from the sum of the outputs. No hidden choice of winner is involved.

## A meter that fools two tests

Let two modes normally receive one unit each. On 4% of preparations concentrate both units in the first mode. Let a fixed fraction of the reading come from steady average wave power. The [construction](unsteady-proof.md) obeys conservation and consistency under changing unused detectors.

Adjust that fraction one way and the output spread is exactly 0.5. Adjust it another way and $D$ is exactly 1. Either test in isolation can suggest equal signals. **The true means are 1.04 and 0.96.** The split readings in this example are allowed to be fractional. This is a counterexample to the inference from a statistic, not evidence for a new particle.

![A constant split score hides diverging aligned means. The proved lower limit approaches the true value only at very low noise.](unsteady.png)

## What survives

Suppose every occupied direction has standard deviation at most $\sigma$, empty directions stay dark and the total is always $L$. As before we require at least four complex modes, all orthonormal settings, nonnegative readings and unchanged statistics at unchanged outputs. Then every occupied **mean** is at least

$$
\sqrt{\max(0,D-32L\sigma)}.
$$

The calculation rotates an almost fully occupied output slightly in opposite directions. The difference in correlations limits how much two split tests can disagree. Comparing both inputs to their halfway direction takes just two steps, even in a large space. One empty mode suffices.

With total two and score one, a guaranteed noise ceiling of 0.0001 gives a lower mean of 0.99679 to five decimal places and an upper mean of 1.00321. At a noise ceiling of 0.02 this bound says only that the means are nonnegative. The plot shows why finding the correct noise dependence matters.

Conventional particle counting starts with a microscopic splitting rule. The present result tolerates continuous signals and gives a weaker prediction. It neither makes the full means equal at positive noise nor fixes their unit. For an apparatus with just a few modes, directly measuring the full means is simpler.
