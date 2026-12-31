# 29Y · How good could the best finite reference be?

Let a pulse carry two frequencies. It can gain one energy gap from a surface or give one back. To recover the pulse's original timing, the two alternatives must still interfere. When can the surface end up at the **same** energy in both cases?

~~~text
Surface starts at 0 gaps  ── gains one ──┐
                                        ├── ends at 1 gap
Surface starts at 2 gaps  ── pays one ───┘
~~~

The two starting levels must be **two gaps apart**. That separates the available energies into alternating sequences. Widening the range by one gap can lengthen the shorter sequence while leaving the most useful one unchanged.

![Minimum timing error in successive pairs of energy ranges and an optimal reference using alternating energy levels](ladder.png)

## A test of the idea that more levels always help

Use the same [four inputs](translate.md) as before. On frequency trials the output changes frequency 40% of the time. On timing trials test whether an early or late state comes back as prepared. Count every trial.

| Energy range of the apparatus | Least possible wrong-time rate |
|---|---:|
| 1 gap | 27.639% |
| 2 gaps | 7.639% |
| 3 gaps | 6.459% |
| 4 gaps | 1.456% |
| 5 gaps | 1.456% |
| 6 gaps | 0.628% |
| 7 gaps | 0.628% |

These are conditional mathematical limits for any energy-conserving device in the specified class. They allow a perfectly prepared reference and arbitrary extra states at the same energy. Fractional extensions of the range cannot help until another whole gap fits. Even a full extra gap sometimes does nothing. The equality between four and five gaps is exact at this exchange rate. It need not hold at a different rate.

For four gaps, put 38.53%, 22.93% and 38.53% of the initial probability at levels 0, 2 and 4, with their amplitudes phase aligned. Always exchange at the middle level. At an outer level, exchange only in the allowed direction and then with probability about 44.29%. This reproduces the specified 40% average. Erase the relative phases of that same energy distribution and the error rises from 1.46% to 21.24%. The older fixed-profile control at this width gives 15%. Engineering the reference matters.

## What an instrument can check

The [previous calculation](translate.md) gave a conservative limit from width alone. Optimizing the full device gives a tighter trial design. Use a fresh set of launches with apparatus energy support spanning at most two gaps. Draw a time-return test with probability .8 and a frequency-change test otherwise. Pick the sign or frequency fairly, with no accessible announcement of the test choice. Score one point for a correct time return on the first test or a frequency change on the second. No other outcomes earn points. Log losses separately. The best closed device scores at most **5/6** on average.

The ideal external controller predicts .88. With total score bias bounded by .002 under either hypothesis, **945 or more points in 1,097 independent launches** challenges the closed two-gap account. Exact size is at most .984% and design power exceeds 95%. This replaces the 2,280-launch design for that task. It is one prospective comparison. Independent spectrum and phase checks must bound unwanted modes, timing leakage, loss, preparation errors and external drives. An unseen source of energy or a correlated clock would change the premise.

## Honest accounting

The proof uses ordinary quantum amplitudes, a two-frequency signal, an independent apparatus and strict energy conservation. Energy-resolved quantum mechanics gives a constrained optimization with a variable for each available level. Following the two alternating sequences reduces it to an angle. The [proof](ladder-proof.md) includes an explicit best device. A classical wave network can implement those same amplitude rotations. The geometric account simplifies the calculation. It supplies no extra path in spacetime, no reason why a particular result occurs and no derivation of the energy spacing. A good return also leaves open whether anyone could read the arrival time.

[Prior work and test plan](ladder-protocol.md) · [Proof](ladder-proof.md) · [Cumulative record](README.md#29y--how-good-could-the-best-finite-reference-be) · [Earlier result](translate.md)
