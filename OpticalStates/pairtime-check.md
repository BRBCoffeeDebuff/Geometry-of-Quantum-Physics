# 40P · Reproduce and try to reject the common response

[Reader](pairtime.md) · [Design](pairtime-protocol.md) · [Proof](pairtime-proof.md)

## Calculation

From the repository root run

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/pairtime.py
python3 -B OpticalStates/pairtime_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic, no seed. Seven tables and one plot match byte for byte in a disposable copy. [Rational brackets](pairtime-bounds.csv) are independent of the [grid](pairtime-grid.csv). For a fresh full-directory replay see the [index](README.md#replay).

The numerical solver uses Gauss–Legendre nodes on each of the three share intervals. It extends the eigenvector to a function by the integral equation. Separately the readout integrates complex Fourier amplitudes at new quadrature orders, squares them and integrates over time and total. For the common shape, four timing nodes miss the sum by 0.02766 and a single total node by $6.33\times10^{-8}$. The finest direct checks meet $10^{-8}$ for all cases. These errors have no sampling interpretation. [Results](pairtime-data.csv) list each band's individual probabilities. For combined cases “total”, “strict_share_time” and “LP” refer to the operator averaged over both bands. The held-out center 6 scores 0.7026073 and shifting the common target to 50% gives 0.6672772. Only the first of those has a rational certificate. [Shapes](pairtime-shapes.csv) and [scan](pairtime-curve.csv) are illustrative.

[Broken controls](pairtime-controls.csv) include swapping the tuned shapes (0.61133), a flat amplitude (0.43068), adding a phase $8r$ only in the high band (0.64891), and shortening the second clock window sevenfold (0.55807, exactly the low-band optimum). The phase change preserves each spectral probability. A 0.2 time offset cuts the common optimum's observed score to 0.66506. Since the real shapes have even delay density this is also the score for symmetric random jitter of ±0.2. A 3% independent loss makes 0.68824 into 0.66759. Dropping misses would disguise the change.

## One primary test

Use two calibrated inputs with the specified total spectra. A source of pairs prepared directly can check the Fourier calculation. To test a *receiver*, send the single input through it and independently characterize all alternative outputs. Interleave the colors in randomized balanced blocks. After conversion select two spectrometers measuring the energy fraction, or two synchronized arrival detectors. One time unit could be 1 fs, giving angular frequencies $2$ and $14$ in $10^{15}$ radians per second. Sub-cycle delay resolution and near-unit collection would be demanding. A programmable wave emulator with longer time units can instead measure the corresponding joint intensities. Its analog errors require a separate noise model.

Per launch score one only on a valid pair meeting the selected criterion. Count all missed, ambiguous, extra and out-of-window records as zero. Independently calibrate path delays, time tails, source spectrum, response matrices, dead time, dark coincidences and efficiency. Include any effect of missing a finite common-time range and finite resolution at the share edges. Bound bias in mean pass probability by 0.002, including uncertainty and false records. This is an assumed budget, not a detector specification already demonstrated. In particular a small resolution width alone gives no uniform error bound for an arbitrary shape concentrated at a cut. Certify a bound on the mass near each cut or recalculate using the actual effects. Abort inference if calibration fails.

For four independent groups of 9,401 launches each, reject the common-shape model if **at least 25,512 of 37,604** pass. The [threshold](pairtime-test.csv) is the midpoint 0.67841475 between the shared upper and adapted lower bounds. For either side, subtracting the bias leaves slack 0.00782534995. Hoeffding gives $\exp(-8n\,\mathrm{slack}^2)<0.01$ per error with equal group size $n$. The power statement requires the engineered alternative to attain the lower target within budget, including losses and shaping error. Size requires only the upper target and upward bias control. Calibration risk is separate. No secondary settings enter the decision. Long memory, setting-dependent instruments or preparation drift require new bounds.

A high result challenges the specified common response plus measurement model. A low result can reject a promised optimized score with certified apparatus performance. Neither outcome distinguishes geometric notation from the same quantum propagation. No launches were made.
