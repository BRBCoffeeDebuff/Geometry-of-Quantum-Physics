# An estimator that covers every incoming brightness

[Reader](nocap.md) · [Proof](nocap-proof.md) · [Design and prior work](nocap-protocol.md)

Run [nocap.py](nocap.py) and [nocap_plot.py](nocap_plot.py) using [Replay](README.md#replay). Python 3.12.14. Nine tables and a figure reproduced byte for byte.

## Attempts and failures

* [Generator fits](nocap-rates.csv) use $t$ in increments of step/40 and $\rho$ in increments of step/20. SciPy status 2 indicates infeasibility reported on the grid, 4 numerical difficulty, 0 success. The silence-only grid supplied no usable certificate. This does not contradict the unrestricted density argument. Numerically summing [bounded generating weights](nocap-generator.csv) at the coarser grid achieves uniform error below .021 after exact checking, at absolute weight sum 189.83, versus 181.64 on the finer grid. The finite check increases the last total until the weight sum times the largest argument to the next power falls below .01.
* [Count fits](nocap-data.csv) minimize the sum of per-setting maximum absolute coefficients with constraints through 42 photons. HiGHS primal and dual tolerances $10^{-9}$. The table preserves infeasible grid attempts. [Six nonzero contrasts with scores through 12](nocap-failed.csv) looked better during fitting but can give bias .0920 at 68 incident photons in the relaxed spectral model. [Physical failures](nocap-bright.csv) put all 68 in the smoothest mode. Even a length-eight pulse gives .07459 error.
* [Certified profile](nocap-profile.csv) for three contrasts. After rounding the integer recursion checks every split of each total through 247. A separate probability tail bound covers all larger totals. [Optical checks](nocap-check.csv) use seed 4824 to compare direct two-particle amplitudes with sine-mode weights at 3, 7 and 12 slots. Also compare the asymmetric transfer with a separate marked-path implementation on 48R's mixtures. Differences below $10^{-8}$. The relaxed arrays give upper bounds, not all attainable at one fixed length.

## One fixed precision test

Take the [score table](nocap-score.csv) and use a calibrated first splitter with early fraction $(1+\sqrt{1-\rho^2})/2$ and final balanced recombination. Choose $\rho$ independently per launch with probability $s_\rho/S$, where $s_\rho=\max_k|g_\rho(k)|$ is the repeated weight column, $S=\sum s_\rho$. Choose the global phase sign fairly. Count the entire observed exit with .90 efficiency. Record $Sg_\rho(K)/s_\rho$, including zero for overflow. Average without discarding any launch.

Require the combined systematic error on each **normalized** score $g_\rho/s_\rho$ to be below .0001. This contributes at most .002925 to the final average. Using the conservative .021 approximation allowance leaves .02607564275 for sampling. For independent launches Hoeffding's two-sided bound $2\exp(-N u^2/(2S^2))$ gives [13,327,810 launches](nocap-test.csv) for half-width .05 at coverage at least 99%. The design is fixed before data. To challenge a ceiling $p_1\le p_*$ require the estimate minus .05 to exceed $p_*$. This bound is conservative and assumes the stated apparatus. The other attempted designs are not additional decisions.

**Calibration matters at high power.** Replacing overflow by the number 12 sends the bright-limit estimate to −3.8409195. Independently verify overflow, stability, vacuum response, phase and splitting ratios, gate losses, internal-state response, simultaneous count resolution and recovery. No finite calibration scan by itself proves an arbitrary high-power response law. The cap-free theorem is conditional on that law extending to all brightnesses. No experimental data.
