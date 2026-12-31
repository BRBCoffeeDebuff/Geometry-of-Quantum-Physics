# 59T · An ordered pair of intervals on each arm

[Reader](markcell.md) · [Proof](markcell-proof.md) · [Literature and protocol](markcell-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B markcell.py
OPENBLAS_NUM_THREADS=1 python3 -B markcell_plot.py
~~~

[81 settings](markcell-data.csv) · [Program](markcell.py) · [Plot](markcell_plot.py)

Use the sixteen-cycle, unit-decay example of [59Q](selftimer-check.md). Take arm plus and compare quarter four of each cycle against quarter two. For arm minus compare quarter three against quarter one. Score +1 in the later interval, −1 in the earlier, zero otherwise including silence. A nonincreasing law on each arm gives a nonpositive mean with any arm prior. The degenerate implementation gives **0.06826**. At 8,000 independent launches a one-sided 95% Hoeffding allowance is 0.02737 or less. Reject monotonicity above 0.0374 if the aggregate absolute instrumental bias is independently at most 0.01. Fix the order and frequency in advance. Check equal cell durations, recovery, losses and timing registration with known events. A positive result could also come from unaccounted silent memory or explicit scheduling changes.

The calculation multiplies the completed unitaries on the live density matrix with a new cell and checks each report against analytic survival differences. Initial bare energy 8, receipt 0, 1 or 6, 4, 16 or 64 cells per cycle and 4 or 32 cycles held out. The split control has energies 8 and 9 and diagonal rates 0.25 and 1.75 exchanged between arms. Its input is dephased. The zero coupling control removes arm dependence. All unitarity, conservation, probability and survival residuals are below $4.58\times10^{-14}$. The counterfactual commutator column tests the original gate against the changed bare energy before replacing it. No sampling noise.

At sixteen cycles and 64 cells per cycle the report rate is 0.63212. Raising the receipt from 1 to 6 changes the mean cell energy gain from 0.63212 to 3.79272. The timing score stays fixed because all quarter boundaries are resolved. Tape entropy rises from 3.682 to 5.431 nats as the resolution rises from 4 to 64 cells per cycle. Readability here means an untouched outgoing cell. Any cost of physically advancing, protecting or clearing the tape is extra.
