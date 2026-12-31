# 35V · One comparison of two source preparations

[Explanation](scramble.md) · [Derivation](scramble-proof.md) · [Preselected test](scramble-protocol.md)

Use the three-port device of [35U](reverse-check.md). Calibrate the complex wave transfer through the entire apparatus. Let $p=(.7886751346,.2113248654,0)$, using the exact [optimal values](scramble-proof.md#which-division-exposes-the-three-port-failure).

* **Divided input.** Start with three matched units together and prepare the specified two-path power ratio with a lossless splitter. Select the second path's phase independently and uniformly from $0,\pi/2,\pi,3\pi/2$. Retain the setting in the log and average all launches.
* **Mixed input.** Draw the occupations from the binomial law for three units at that same division. Prepare one of $300,210,120,030$ as specified, with all internal labels matched. These are freshly prepared occupation states. There is no invasive intermediate observation in the divided arm.

Randomly interleave equal group sizes. Measure all three outgoing energies on every trigger in fixed time windows. Use score $+1$ for $210,021,102$, $-1$ for $120,201,012$, zero otherwise. Use zero for unreadable launches and include their frequency in the error budget. The statistic is the mean in the mixed group minus that in the divided group.

The divided prediction is $-.0320750$ for both hypotheses, which grant one-input propagation. Ordinary bosonic mixing gives the same mixed score. The specific rival of 35U gives $+.0106917$ in that group. Its contrast is $2\sqrt3/81$. Choose the rival above the [midpoint](scramble-test.csv) $\sqrt3/81$ and ordinary optics otherwise. For $n$ independent launches per group and .002 total adverse score bias in each group, Hoeffding bounds each directional error by
$$
 \exp[-n(\sqrt3/81-.004)^2/4].
$$
Thus **60,960 launches per group** suffice for .01 risk in this fixed comparison. At .002 allowed bias, even .1% arbitrary corruptions can consume the budget. Separately validate sources, heralds, temporal, spectral and polarization matching, phases, splitter powers, collection, energy response, dead time, saturation, dark counts, readout windows and the setting randomizer. Do not condition away missing energy. Include each uncertainty or withdraw the numerical guarantee. Other settings were numerical checks. A failure challenges the equivalence or one of these calibrations. It is not a unique signature of new physics.

For a direct test of the **named table alone**, [35U's 1,774-launch test](reverse-check.md) is less costly. The new comparison asks why we might expect one table by comparing it with a separately controlled physical preparation. It sacrifices statistical power because only a fraction of the prepared mixture probes the missing direction.

## Controls and replay

[Code](scramble.py) averages ordinary complex waves followed by a one-input law at each phase. It separately uses [occupation amplitudes](reverse.py) to check the reconstructed table. [Power settings](scramble-data.csv) include a held-out vector with contrast $1/150$. The [independent simplex scan](scramble-grid.csv) uses 91 to 296,065 grid points, approaching the analytic optimum within $1.2\times10^{-7}$ by the finest step. Grid points are not trials.

[Phase checks](scramble-phases.csv) use grids from one to 64 points. At the optimum, three phases from zero have the correct signed score but a probability law differing in total variation by .03360. Shifting that grid by .37 radians changes the score error to $-.05417$. Four or more points match the continuous average for three units by the polynomial proof, numerically checked against denser grids. [Hidden labels](scramble-label.csv) break the two-unit comparison.

[Rank checks](scramble-rank.csv) cover two modes through level two, three through level four and four through level three. Each row records the condition number, inversion errors, residual dimension, a choice of integer compositions indexing fractions divided by the total and evidence of a null direction when one is omitted. QR pivoting chooses linearly independent rows. Full and restricted reconstructions agree to $10^{-9}$. Use the [replay instructions](README.md#replay). No trial data or pseudorandom seeds.
