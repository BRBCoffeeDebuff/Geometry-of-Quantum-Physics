# 33H · The largest amount safe to credit by a deadline

[Research index](README.md) · [Frozen assumptions](credit-protocol.md) · [Proof](credit-proof.md) · [The minimum surface](boundary.md)

A short wave has just passed your instrument. Its electric field is now zero. Can you put its whole action on the books as an irreversible payment? A later pulse can reduce the total, so promising the isolated amount now can leave you overdrawn.

There is a sharp answer for the model in [33G](boundary.md). Keep a running memory of the **signed** field, giving each past value a weight proportional to the inverse square root of its age. Square that running value and accumulate it. The result is the largest amount guaranteed to fit within the total action, whatever admissible field arrives next.

![Guaranteed action reaches 92.15 percent when the example field stops. Approaching the lowest possible total costs diverging energy in a family of continuations.](credit.png)

## Try stopping at the end of a pulse

Use a field of +1 for one unit of time, then −1 for the next. When nothing follows, its eventual action is .88254 in the chosen units. But at time 2 the guaranteed amount is only **.81326**, or **92.15%**. As further silence rules out more continuations the guaranteed fraction rises.

| Time reached | What has been seen | Guaranteed fraction of the isolated total |
|---|---|---:|
| 1 | First half of the field | 72.13% |
| 2 | Entire pulse so far | 92.15% |
| 3 | One further silent unit | 98.77% |
| 4 | Two further silent units | 99.48% |
| 8 | Six further silent units | 99.91% |

Why does the score grow in silence? The memory is still responding to earlier values. The score describes what a later wave can no longer undo. It is not a power meter reporting a new supply of energy after the field ends.

## Try to break the answer

A computer was given the recorded past and asked to choose [1,024 additional field values](credit-continuation.csv) to minimize the **complete** action, with no knowledge of the proposed running score. A continuation lasting 32 time units reduced the final action to **.81769**. Relative to an early credit of .88254 that is a 7.35% overpayment. The additional wave costs .394 units of energy. Total energy increases even as total action decreases.

The absolute limit .81326 can be approached but cannot be reached at this deadline by any finite-energy continuation. To silence the memory immediately, the required field starts with an inverse square-root singularity. Squaring that field makes the required energy diverge. At the earlier deadline $4/3$ the memory passes through zero. A finite-energy continuation can then attain the limit exactly. It generally has a long tail.

## An instrument comparison

Program a calibrated traveling-wave line with a fixed prefix. On one run let it end in silence. On another apply the [specified continuation](credit-continuation.csv) after the deadline. Monitor the signed field to bound any leakage that changes the supposedly identical prefix. Record the instrument's cumulative irreversible assignment by time 2 and independently integrate the complete spectral energy divided by angular frequency on the second run. Use a known launch normalization and include every channel carrying the proposed action. If each reading is accurate to .5% of the isolated total, a difference larger than 1% rejects a rule promising never to exceed the total. The full-at-end proposal would leave a margin of at least 6.35% in the measured difference on the modeled continuation. These are deterministic precision requirements, without a claim of laboratory error control.

A weak second triangle looks easier to generate, but its 1.75% reduction does **not** guarantee rejection after allowing both errors and the threshold. The calculation preserves this unsuccessful comparison. A restricted source, band limit, bounded follow-up energy or known last emission can change the set of possible futures.

## What this explains

The complete surface calculation from 33G needs both past and future. The running calculation needs only the past. The two agree on the eventual total. A causal way of accounting for wave action is therefore possible even though action is not a sum of independent pulse contributions.

Neither statement specifies when an actual quantum detector must click. The score is continuous, its normalization comes from the power scale, and a coherent state's mean photon number fluctuates from trial to trial. Equating a single detection to an irreversible subtraction from this continuous account would be a new assumption.

[Replay](README.md#replay) · [Calculation](credit.py) · [Deadline checks](credit-check.csv) · [Time curve](credit-data.csv) · [Finite optimization](credit-grid.csv) · [Energy cost](credit-energy.csv) · [Simple control](credit-test.csv) · [Primary test](credit-rejection.csv) · [Plot code](credit_plot.py)
