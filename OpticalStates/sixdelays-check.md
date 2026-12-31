# Spectra, test of the switch and numerical controls

[Reader](sixdelays.md) · [Proof](sixdelays-proof.md) · [Literature and protocol](sixdelays-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B sixdelays.py
OPENBLAS_NUM_THREADS=1 python3 -B sixdelays_plot.py
~~~

[43 launches or parameter settings](sixdelays-data.csv) · [481 curve points](sixdelays-curve.csv) · [Solver](sixdelays.py) · [Plot](sixdelays_plot.py)

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 5807 for 10,000 off-grid minorant checks. Direct phase multiplication and isometries test the launches to $10^{-9}$. Two Gauss–Legendre orders, 8 and 16, integrate uniform bands up to width 0.10. Both recover the prescribed pairs to that tolerance. Moving weight 0.16 from the highest to the lowest line reduces mean cost to 0.283333 but gives a worst missed sum 0.168889. A repeated delay misses a whole unit. A stationary frequency sorter always gives half on each meter even with orthogonal inputs. These are computed cases, not experimental repetitions.

Separate linear programs impose the ten zero Fourier moments on nonnegative spectral weights. Meshes of 60 and 480 include the contacts and yield 0.41666667. With 61, 121, 241 points the minima are 0.41704226, 0.41676884, 0.41669335. The largest constraint residual was below $4\times10^{-13}$ versus the $10^{-7}$ criterion. The exact lower bound comes from interpolation. Mesh agreement alone could give an incorrectly high bound.

**One proposed clocked sorter check.** Fix the ordered pairs and program six delays on the same reproducible source. Use the measured optical spectrum and full-gate action fractions including losses in the missed sum. A total of 0.001 outside the desired pair at every delay requires $\bar x>0.374$ using the bound above. A measured upper limit 0.35 would reject the capped translation model. Verify the cap over the entire controlled subspace by independent transfer tomography, check that the source changes only by delay, measure ripple, jitter, edge and omitted spectral tails. Uncontrolled modes void the cap inference.

For example, budget 0.0003 systematic error in each missed sum and 0.01 in the mean spectral cost including timing, with joint calibration failure risk 0.005. With independent repeat errors of zero mean bounded by ±0.002 on the missed sum, 400 repetitions per delay give simultaneous one-sided allowance $0.004\sqrt{\log(1200)/800}<0.00038$ at family risk 0.005 by Hoeffding. Means at most 0.00032 and spectral estimate at most 0.34 meet the rejection rule. The numerical design assumes repeatable input fields and controlled metrology. Count invalid runs as maximal misses. This tests one analogue source and receiver, without inferring a quantum of action.
