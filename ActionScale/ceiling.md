# 33J · How much can a nearly phase-insensitive meter report?

[Research index](README.md) · [Protocol](ceiling-protocol.md) · [Derivation](ceiling-proof.md) · [Why exact symmetry fails](blind.md)

Suppose a recorder works with signals carrying at most one unit of action. It can see only the past. It promises never to credit more than the whole signal contains. Turning all frequencies by a quarter cycle is allowed to change its answer by at most **five percentage points of the budget**.

For the example below half a unit has already accumulated in the causal memory. The largest credit satisfying all the promises is **about .13293**. The limit depends strongly on the shape of the pulse.

![Six example pulses with the same past action have very different ceilings. Two comparisons with a little spare source capacity give a practical ceiling of 13.59 percent.](ceiling.png)

## How to limit a meter without knowing its design

1. Play a signal and its quarter-turned partner. The promise limits how different their readings can be.
2. Keep the partner's past fixed and change its future. A causal reading at the deadline must stay the same.
3. Turn the new signal. The two turns together can change the original reading by at most ten points.
4. Stop with a past containing very little action. Give it a silent future in the **filtered coordinate**. The credit now has to be small.

The final amount plus ten points limits the original reading. The calculation tries every allowed choice of futures and every useful chain length. It proves a sharp rule for one deadline. A real meter has many deadlines and additional physical restrictions.

## The same amount, different histories

To look more closely near the deadline, label past times by the logarithm of how long ago they occurred. Use a smooth bell multiplied by a cosine on that scale. All six pulses have the same past action. The [exact specification](ceiling-proof.md) fixes their signs as well as their powers.

| Oscillation rate | Maximum credit with .05 tolerance | Maximum credit with .01 tolerance |
|---:|---:|---:|
| 0 | .0763 | .0200 |
| .5, primary | .1329 | .0386 |
| 1 | .3572 | .1440 |
| 1.25 | .4620 | .2392 |
| 2 | .5000 | .4990 |
| 3 | .5000 | .5000 |

This is a limit on the best rule for a specified tolerance. For the last pulse even a simple meter adding the squares of two projections can credit the whole past at .01 tolerance. The exact zero-error result in 33I still holds. Extrapolating from zero error to a small laboratory error loses this distinction.

## A comparison with spare capacity

For the primary pulse, exact cancellation in one turn would require **26 times** the source budget. The [two programmed pairs](ceiling-design.csv) with future amplitudes scaled by .96 use only .961 and .938 of the budget. The ordinary running credit would fall from .5000 to .1496 and then .03585. The original report can be at most .03585 plus .10, approximately **.13585**, if both pairs satisfy the phase promise, the shared past agrees, and the final short completion meets its budget.

Calibrate normalized action independently from signed waveforms. Check the two paired reports, the equality of the two middle histories through the deadline and the final completion. With simultaneous errors of at most .002 per reading including preparation, an observed discrepancy above .054 on either turned pair rejects the .05 promise. The direct running rule predicts drops of .3504 and .1137. Both clear that threshold even after adverse errors. Alternatively a certified upper bound .036 on the short completion and an initial report above .138 including the .002 allowance contradict the combined assumptions. An uncertain completion bound must be raised by its own calibration error. For genuine equipment the pair test is preferable if the last short completion is difficult to realize.

These are deterministic designs. The waves can have long tails, and achieving the report tolerance on approximations may be difficult. A positive result would concern an accounting rule in a wave instrument. A quantum click probability need not be bounded by classical action in these units. No new law of photon detection follows.

[Results](ceiling-data.csv) · [All chains](ceiling-scan.csv) · [Control values](ceiling-path.csv) · [Independent tests](ceiling-check.csv) · [Grid](ceiling-grid.csv) · [Bounds](ceiling-bracket.csv) · [Solver](ceiling.py) · [Plot](ceiling_plot.py) · [Replay](README.md#replay)
