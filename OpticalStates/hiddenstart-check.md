# 59R · Resolving two very different time scales

[Reader](hiddenstart.md) · [Proof](hiddenstart-proof.md) · [Literature and protocol](hiddenstart-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B hiddenstart.py
OPENBLAS_NUM_THREADS=1 python3 -B hiddenstart_plot.py
~~~

[105 runs](hiddenstart-data.csv) · [Simulation](hiddenstart.py) · [Figure](hiddenstart_plot.py)

Take $\nu=0.75$. Diagonalize the three-level generator at 48 decimal digits with mpmath and compare the spectral expansion evaluated in double precision to independent high-precision matrix exponentials at three times. The maximum state discrepancy was $2.86\times10^{-14}$ or less. No draws. Check the input lies at the energy floor. The energy column at half time uses the nearest grid node and is descriptive.

Resolve the first sixty fast lifetimes separately, then the internal beats. At 32 samples per fast lifetime, refining from 32 to 128 to 512 per beat reduced the largest absolute discrepancy change relative to the finest calculation from 0.000475 to 0.000027 to less than the printed precision. At 512 per beat the largest histogram change from the finest result was below 0.00000406 and 0.000000239 for 32 and 128 samples per fast lifetime. Final worst probability closure error below $7.25\times10^{-8}$. These are grid checks, independent of the analytic limit.

With 256 cycles the score is 0.23658, mean miss $6.86\times10^{-8}$, unmarked distance 0.00195 and time-averaged silent energy 506.4 in frequency units. Removing the arm coupling gives zero score and miss despite the energy increase. Removing the fast absorber leaves a score below $5\times10^{-7}$ and a miss about 0.0231. Its overall arm bias can still contribute to $V$.

### Test design and limits

The 16-cycle version predicts 0.22977 on the preselected signed cosine. In a programmable analogue independently calibrate two decay matrices, spectral offsets, the initial superposition, label errors and response to a known timed pulse. Require 500 independent launches and absolute score bias at most 0.02. Under balanced independent labels reject at magnitude above 0.142 by a two-sided 95% Hoeffding test. Keep silence at zero. Check energy and interruption separately on random stops. Omitted fast jumps, phase drift and inadequate response of a finite reservoir threaten the model. Even at 16 cycles the initial rate is about 4.87 million in inverse run durations. A simulation of that bandwidth is far easier than a physical realization. The sign test alone makes no inference about an exact exponential time law. Both the jump instrument and classical simulation of its conditional rates reproduce these timestamps.
