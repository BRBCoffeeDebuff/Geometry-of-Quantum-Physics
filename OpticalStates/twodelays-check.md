# 44U · Endpoint timing, full-band power and a decision rule

[Explanation](twodelays.md) · [Proof](twodelays-proof.md) · [Frozen design](twodelays-protocol.md)

## Numerical checks

The solver constructs passive columns first. It estimates group delay from a four-point frequency derivative, reconstructs a discrete impulse response by Fourier transform, sums its coherent tails, then computes the error integral on a separate grid shifted by half a cell to avoid the endpoints. The feedback arm is also checked by solving the internal linear equations of [44T](passdial.py). No fits.

| Circuit | Delay sum in steps | Signal error integral | Missing-power integral |
|---|---:|---:|---:|
| One pass | 1 | 0 | 0 |
| Three passes | 3 | 2 | 0 |
| Five passive delays | 1.017088 | .017088 | 0 |
| Unequal endpoint delays | 1.666667 | .666667 | 0 |
| Narrow resonance | 1.01 | .01 | 0 |
| Auxiliary output retained | 3 | 2 | 0 |
| Same output omitted | 3 | 1 | 1 |
| Extra common delay | 3 | 2 | 0 |

The omitted amplitude is $(1-z^2)/2$. It vanishes at the endpoints and its squared magnitude is exactly $\sin^2 t$. With nonorthogonal endpoint vectors $(.8,\pm .6)$ the baseline is .72 and this smaller bound is attained. Artificially advancing the one-pass response by a slot gives a sum of −1 and an identity residual of −4. It has a negative delay tap. The intensity is unchanged, so an intensity scan cannot settle the choice of time origin.

[Derivative increments](twodelays-step.csv) run from .02 to .0001 radians. [Spectral grids](twodelays-grid.csv) and [impulse tails](twodelays-pulse.csv) range from 96 to 393,216 points. The latter use a periodic inverse transform, so a long feedback tail aliases on a short grid. The finest mesh passes the $10^{-8}$ absolute checks on the valid cases. The [power curves](twodelays-data.csv) give illustrations. No grid sample is an independent experiment.

## Proposed independent comparison

Calibrate the step duration $\tau$ and reference planes using through lines. Use a lossless network or include all relevant loss ports. Measure the complex transmission column and its derivative at two settings separated by $\pi/\tau$ in angular frequency. Independent timing calibration must bound the total normalized delay above by 1.01, with each endpoint leakage at most .0001. Include frequency resolution, phase unwrapping, the settling of feedback and any stray long paths. A few phase samples cannot certify a derivative bound without a linewidth, regularity or storage constraint. If that information is unavailable the numerical sensitivity claim does not apply.

On fresh independent launches, select phase uniformly on the entire circle, separately from calibration. Count a positive result $D=1$ for the first output alone. Count everything else as zero while preserving every output, loss, double count, miss and time flag. For a coherent power measurement one may instead use the normalized fraction as $D\in[0,1]$. For single excitations the comparison assumes the usual probability readout. Predefine the gate and allow absolute .005 aggregate probability bias, including timing, loss, source purity and phase registration or their equivalent effect on the score.

Compute $W=(2D-1)\cos t$. Its expected value for one pass is .5. The [leakage inequality](twodelays-proof.md) gives at least .353179 after bias for the stipulated short-delay model. For the three-pass case $p=(1+\cos 3t)/2$, so the ideal mean is zero and the biased mean is at most .01. For 500 independent trials reject the short-delay prediction below .18, favor it against the three-pass alternative above .18, and leave exact equality unresolved. Since $|W|\le1$ and the margin is at least .17, each conditional tail is at most $\exp[-500(.17)^2/2]<.00073$. At 300 trials the conservative bound fails .01. [Power calculation](twodelays-test.csv) preserves both sizes. This tests a consequence of the calibration and network assumptions. The three-pass control would also fail the independent timing test. Success alone cannot certify exact minimality.

## Replay

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Deterministic. Five tables and a figure reproduced in a fresh temporary directory.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B -W error OpticalStates/twodelays.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/twodelays_plot.py
~~~
