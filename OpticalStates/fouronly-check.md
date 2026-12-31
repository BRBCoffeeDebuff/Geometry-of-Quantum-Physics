# Attempted alternative and two-setting test

[Reader](fouronly.md) · [Proof](fouronly-proof.md) · [Search and protocol](fouronly-protocol.md) · [1,368 rows](fouronly-data.csv) · [Script](fouronly.py) · [Plot](fouronly_plot.py)

From OpticalStates use the [recorded environment](README.md#replay). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fouronly.py
OPENBLAS_NUM_THREADS=1 python3 -B fouronly_plot.py
~~~

## A model on only part of the required measurement family

Choose a single original pair and rotate by the phase-matched signed angle of [§4](fouronly-proof.md). Write $\delta=\sin(2\theta)/\sqrt3$, take $0\le t\le1/4$, and first sample the untouched meters exactly as in the original six equally frequent patterns. The residual total $S$ is zero or two each with probability $1/6$, and one with probability $2/3$.

* If zero, give the rotated meters zero.
* If two, give the first both units with conditional probability $3t\max(\delta,0)$ and the second both units with probability $3t\max(-\delta,0)$. Otherwise give one to each.
* If one, let $h=3t|\delta|(1-|\delta|)$ and $m=1/2+3(1-t)\delta/4$. The first gets half with probability $h$, one with probability $m-h/2$ and zero with probability $1-m-h/2$. The second gets the rest. This draw is independent of which untouched meter fired.

These are nonnegative. For example the smaller endpoint probability is $1/2-3|\delta|/4-(3t/4)|\delta|(1-2|\delta|)$, decreasing on this interval of absolute angles for the stated $t$ and positive at $1/\sqrt3$. At zero the complete six-pattern law returns. The settings agree on their common untouched outputs. The construction is continuous in the probabilities but has a cusp.

Direct summation gives mean weights $p_i$ and second moments
$$
G=(1-t)\operatorname{diag}p+(1-t)pp^T+(3t-1)|P|^{\circ2}
$$
in each of the tested bases. Here the last matrix has entries $|P_{ij}|^2$. This is the necessary symmetrized formula from [57Z](noiseshape-proof.md). The calculation computes $P$ by rotating the complex analyzer rows and also computes ordinary filled-pair event probabilities by determinants, independently of the proposed table. At 45 degrees the direction and weight are checked by diagonalizing the pair compression. At $t=0$ both laws coincide in these tests.

**Boundary of the failure.** Single-pair turns leave many settings untested, including mixing both pairs independently, combining three directions, and arbitrary changes of phase. This table is not a counterexample on the required domain. It does disprove identification from just the starting histogram, the symmetrized moment checks on the selected turns and consistency within this smaller experiment.

Six pairs, four variance parameters, 49 grid angles and eight independent angles per combination. Seed 55802. Maximum discrepancy $7.78\times10^{-16}$ or less at tolerance $10^{-9}$. Each probability is calculated by summing events, with no sampling of counts. Grid points and test angles are not repeated trials.

## Conditional test design

Preselect one pair and implement the constructive 45-degree turn using independently characterized coherent probes. Occupied and blank modes, phase, total, linearity and departures from identical-mode sorting must be calibrated. Keep every launch and monitor all four linear levels. A saturated counter cannot distinguish one from two. The ideal filled pair gives no double readings. The comparison $t=0.10$ would give 2.887% if admissible. The raw rate is accessible without observing the occupied axis.

Suppose calibration establishes with failure probability at most 0.005 that the chance of registering a true double is at least 0.95 at the target setting, including readout losses. For 2,000 independent launches with zero recorded doubles the one-sided upper bound on $t$ is
$$
\frac{2\sqrt3}{0.95}(1-0.005^{1/2000})<0.00965.
$$
Thus reject $t\ge0.01$ at combined error at most 0.01 in this one primary test, conditional on the ideal premises. False positives weaken a zero-count decision. Invalid or missing launches must be included in the efficiency guarantee or scored conservatively as possible doubles. No postselection. The exact six starting frequencies and universal consistency are theoretical premises. A finite check of the initial setting cannot certify them, and a tolerance theorem for their errors is still needed. A nonzero observed rate would require its own false-positive and apparatus analysis. No physical experiment was performed.
