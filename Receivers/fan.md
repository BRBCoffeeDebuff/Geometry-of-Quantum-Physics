# 32M · The same payment rule on both sides of a switch

[Research record](README.md) · [Earlier results and fixed choices](fan-protocol.md) · [Proof and experiment](fan-proof.md)

A wave can miss the correct exit with part of its energy and still leave that exit the brightest. A meter that reports only the winner would miss this failure. [That defeated our last test](returngap.md). What if we spread the correct exit over several smaller pads so the unwanted light has a chance to win?

Allow **any** light at the three-path surface. It can have hidden components and any earlier history. Ask whether it can reproduce a single photon if the energy always ends at one of the brightest final pads. Use the same rule on both sides of a late, independent coin toss.

## A test by counting alone

* **Heads.** Send the three paths straight to the pads. Score a success for a single hit in either of the first two paths, called blue. A photon prepared for this comparison gives 4% to each blue path and 92% to orange.
* **Tails.** Sort the exact returning wave into one path and any mismatch into two others. Split the exact return equally among four pads, with three extra input ports kept empty. Score a single hit at any of those four pads. The reference photon always returns perfectly in ideal optics.

The photon succeeds on **54%** of launches before loss. For a wave that awards everything to a brightest final pad, the ceiling is **50%**.

![Six pad probabilities and the effects of changing the two residual directions](fan.png)

## Why it works

Measure amplitudes in units where the matched part of the wave has length one. Each quarter of its energy has amplitude one half. If that side is to win, neither of the two other exits can have amplitude greater than one half.

Now work backward. How large do those two other waves have to be to turn the original 4%, 4%, 92% distribution into one where blue can win? In the chosen optical arrangement at least one needs amplitude **0.55855** or more. Those two requirements are incompatible. The [proof](fan-proof.md) covers unresolved modes, complex phases and ties, including the case of no matched wave at all.

The way we separate the unwanted light matters. Using the ordinary sum and difference of two paths lets an example through with a ratio of only 0.45509. Turning the two outputs once more closes the gap. A single extra empty port already suffices at smaller blue rates in perfect optics. Four return pads give more room for inefficiency.

## What would count as evidence

Keep every gate, including misses and multiple hits. With 96% registration and small independent dark probabilities, the predicted photon score is **51.84%**. In the [simulated run](fan-test.csv), 34,004 of 65,536 launches succeeded. The registered rejection threshold was 33,489. The comparison requires that the same incident wave reaches the switch regardless of the later setting, all relevant light sees the specified transformation and a paid pad does not create unrelated hits.

A coherent field entering through the supposedly empty inputs can defeat the test. An [explicit example](fan-leak.csv) needs about 0.61% of the signal energy. Advance knowledge of the switch works too. These controls matter more than increasing the number of launches when the optics are poorly characterized.

**Decision.** Retire the claim that minimizing the energy moved to a final pad explains all single-photon probabilities. It fails under the specified passive optics even with an arbitrary wave history before the choice. Standard photon optics needs the preparation, two transformations and the probability law. No hidden optimization is needed. A model in which the boundary itself adapts to the later choice, the detector uses another rule or the input ports carry extra fields must make those additional premises testable. This result gives no explanation of the amount of action and no experimental departure from quantum physics.
