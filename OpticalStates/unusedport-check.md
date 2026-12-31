# 59G · A report and a single optical output

[Reader](unusedport.md) · [Proof](unusedport-proof.md) · [Literature and protocol](unusedport-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B unusedport.py
OPENBLAS_NUM_THREADS=1 python3 -B unusedport_plot.py
~~~

[640 settings](unusedport-data.csv) · [Calculation](unusedport.py) · [Figure](unusedport_plot.py)

The solver uses unnormalized diagonal amplitude operators and a Helmert orthogonal transform on the remaining paths. It tracks the spectator, restored arm and all orthogonal ports. A separate calculation sums squared pair mismatches with the remaining share as weight. Operator completeness, pair overlap, total probability, the fixed-arm prediction and the saving identity agree to below $9\times10^{-16}$ on positive probes at tolerance $10^{-9}$. Sweeps include two through five paths and eight paths, every list length, direct reveals, soft reports and 51 mixture weights. No random seed. Rows marked phase use the observed overlap of a signed control and deliberately break the positive-probe bound. Their slack and identity error are inapplicable.

### One primary setting

Use a calibrated one-excitation input or a lossless classical wave simulator with three aligned equal paths, $C=1/2$. For a particle experiment, delay the path wave, read the meter, choose the spectator arm according to its independently calibrated posterior, undo the other splitter and collect every exit. The orthogonal count per launch has predictions 0 and 0.25. The same mean holds for normalized classical output power. The fixed-spectator control gives 1/6 in both devices. Standard diagonal quantum measurement followed by the switch gives all these predictions.

Calibrate report likelihoods with each path alone, aligned phases with pair scans and output leakage with known balanced waves and single paths. Include source impurity, lost and dark events, switch errors, phase drift and report decoding in an independently established total absolute error allowance of 0.02. Keep unresolved launches as full-range uncertainty. On 1,000 independent trials with the physical switch, the two-sided 95% Hoeffding radius is below 0.043. Reject a prespecified device if its prediction differs from the empirical unused fraction by more than 0.063, conditional on that allowance. The phase scan and other path counts are diagnostic. A low result bounds the price saving through the upper confidence limit only under the stated phase and calibration hypotheses. A register error of total variation $\eta$ in the arm probabilities changes the expected unused fraction by at most $\eta$ because every $d_j$ is in $[0,1]$.
