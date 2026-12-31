# 33P · Two launches to choose from, three waves in the proof

[Research record](README.md) · [Protocol](three-protocol.md) · [Derivation and statistics](three-proof.md) · [Input pulse](onepeak.md)

Send either vacuum or one known pulse. Write down the first reading halfway through the pulse and keep it. Write down a second reading later. Can both numbers come from one quantum receiver if each looks just like a sample of an undisturbed noisy wave?

The answer depends on how the two numbers go together. **Two input settings suffice to test the proposed joint record.** The test allows a receiver that saturates, behaves nonlinearly or has complicated noise. It requires a calibrated source and a first answer that truly cannot depend on future light.

![Only vacuum and one pulse are physically sent. A virtual prefix contributes a phase that changes the two-record test.](three.png)

## Why imagine a third wave?

Imagine a version of the pulse which agrees with the real one until the first reading, then drops to zero in the action coordinate. Whatever the receiver wrote down at the first deadline must have the same distribution in both cases. We can therefore use the early readings of the actual pulse in place of the early readings of this imaginary one.

A perfectly sharp cut would require infinite energy. Smooth cuts can approach it while leaving the earlier waveform unchanged. The limiting argument is made on the page. Neither the sharp cut nor a future intervention is part of the experiment.

The three coherent states form a triangle. Each edge supplies a distance. Following the three overlaps around the triangle also gives a phase, about **.07053 radians** in this example. An ordinary change of phase convention at any corner cancels around the loop. This phase tells us something the three distances miss.

Keep all three distances but replace the early and late parts by independent physical modes. The loop phase disappears. A [concrete receiver](three-proof.md#what-the-phase-adds) then reproduces the target readings with ordinary commuting field measurements. That counterexample shows why the phase matters to the proposed explanation.

## What an instrument would measure

Randomly select vacuum or the positive half-amplitude pulse of [33N](onepeak.md) with equal probabilities. On each launch keep the two readings as a pair, rounding each to the nearest quarter unit from −3 to 3. Keep extreme values in the end bins. Fix the assignment for a missed reading in advance. Each pair chooses a row of [this table](three-cells.csv). Average the indicated score separately on vacuum and pulse launches and add the means for a descriptive comparison.

| Record model | Sum of mean scores |
|---|---:|
| Any one-copy causal quantum receiver under the stated input assumptions | At least 3.660370 |
| The specified classical recorder with simultaneous access to both noisy components | 3.654552 |
| A receiver silently given a second independent copy | 3.653363 |

The last row is a deliberately broken control. Separate runs of the two measurements can look like a violation. Check the source label, extra copies, retained first record and timing before interpreting any low score. A different classical apparatus that adds noise or disturbs the wave can evade the comparison.

## A smaller experimental bill with a demanding calibration

The [fixed decision rule](three-proof.md#statistical-cost-and-calibration) uses both measured values and the randomly chosen input on each launch. It combines the scores as a product so the relevant fluctuations matter more than the worst possible readings. Allowing the specified small calibration deviations, **3.84 million independent launches** suffice to bound each model's risk of an incorrect decision by 1%. This is a prospective guarantee. No measurements have been made.

The [previous finite-bin design](bins.md) used nine preparations and a conservative 282 million launches. The new proof changes both the statistic and the treatment of errors. In particular it allows at most .000582 systematic shift on the quantum mean and imposes a tight distributional tolerance for the stated classical power guarantee. The [linear Gaussian design](onepeak.md) still needs fewer launches if its additional assumptions can be trusted.

We have used conventional coherent states and the quantum probability rule. The benefit of the geometric account is that it identifies one missing quantity in a distance-only picture. The loop phase restricts what can be recorded together. It does not explain why one particular outcome occurs.

[All design variants](three-data.csv) · [Control scores](three-controls.csv) · [Distribution checks](three-grid.csv) · [Random measurement checks](three-random.csv) · [Sample sizes](three-test.csv) · [Code](three.py) · [Figure](three_plot.py) · [Replay](README.md#replay)
