# Field propagation, sector bounds and broken controls

[Reader](fourlamps.md) · [Proof](fourlamps-proof.md) · [Literature and protocol](fourlamps-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fourlamps.py
OPENBLAS_NUM_THREADS=1 python3 -B fourlamps_plot.py
~~~

[Budget sweep](fourlamps-data.csv) · [Allocation checks](fourlamps-splits.csv) · [Click patterns](fourlamps-patterns.csv) · [Controls](fourlamps-controls.csv)

The code applies the four real rows to the complex vectors and enumerates all sixteen on/off records for each input. The coherent calculation uses independent Poisson counts at the outputs. For a single photon it uses exclusive detection probabilities plus common loss. It compares the closed ceiling to [direct sector optimization](paidref.py) for 672 settings including extreme allocations and reversed area. At 151 budget values it checks the coherent score with and without common loss and a mean-constrained adjacent-count mixture, all within $10^{-10}$. No random sampling.

At $B=1$, optimal single-path and balanced scores are .762186 and .816060. With common efficiency .90 the latter becomes .796715. Independent dark mean .001 per port per gate lowers it to .796166 when choosing uniformly among clicked ports. A fixed quarter-cycle error **between signal and reference** makes the signs useless. Reversing the phase without relabeling gives .183940. This differs from an arbitrary shared time shift.

The source control at the same mean, blank half the time and twice as bright otherwise, gives .716166. The fixed-one-photon model gives 1, or .95 under common efficiency .90. Compare all launches, including no-click, double-click and dark gates. A heralded subset would need a separate resource ledger. These numbers characterize engineered receivers. No new exclusion of standard physics follows.
