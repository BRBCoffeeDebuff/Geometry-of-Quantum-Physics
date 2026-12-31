# Block measurements and a tail check

[Reader](clockfuel.md) · [Proof](clockfuel-proof.md) · [Literature and protocol](clockfuel-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B clockfuel.py
OPENBLAS_NUM_THREADS=1 python3 -B clockfuel_plot.py
~~~

[Widths](clockfuel-data.csv) · [Controls](clockfuel-controls.csv) · [Mean](clockfuel-mean.csv) · [Program](clockfuel.py)

Compute the sector effects independently by singular vectors and orthogonal completion, then sum measured probabilities over the six inputs. Seed 5201 supplies complex Gaussian factors for positive matrices with ranks bounded by 1, 3 and 7. Scrambling, repeated levels, gaps, a single order, a driven mixer and an unseen width 17 are included. The largest risk discrepancy was below $10^{-14}$ against tolerance $10^{-8}$. In the deliberately driven case even an idle reference allows the free scores. Its error column compares with that different prediction. This would defeat the energy premise.

At 128 levels the lower and upper mean estimates are 1.60506986965 and 1.60506987067. The finite solution aims $10^{-10}$ above threshold. At 16 levels the Bessel profile still differs by about $7.2\times10^{-8}$ in a component, falling below $10^{-12}$ at 24. The tail inequalities are analytic. Decimal evaluations use floating point without outward rounding. There is no trial sampling uncertainty in these tables.

**Instrument comparison.** Use the [51Z score](sixclock-check.md) with a freshly prepared reference per launch. Calibrate the signal, reference order populations and neighboring coherences independently. Test total conservation and drive leakage with reference eigenstates and reversed phases. Keep misses and multiple reports under the same uniform fallback. A six-level sine reference gives a 0.01427 error margin against the unrestricted common bound before imperfections. A bare ideal benchmark for 10,000 independent trials rejects that bound at 1,394 mistakes or fewer. With scipy.stats.binom.cdf the size at 0.14644 is 0.02346 and power at 0.132181 is 0.98356. Even 0.135 gives power 0.90317. The tiny rounding slack on the null makes this a sensitivity calculation only. For actual source contamination use a separately justified lower risk and recompute the cutoff, reserving 0.025 for calibration. No tests in this series are combined as independent discoveries. This comparison cannot exclude quantum mechanics or identify an elementary deposit.
