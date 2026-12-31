# 40Q · How to test a hidden mark

[Reader](sheettime.md) · [Frozen comparison](sheettime-protocol.md) · [Derivation](sheettime-proof.md)

## Measurement

Prepare pairs in the high total band of 40P. Use angular frequency units inverse to the clock unit. A photon experiment assumes energy $\hbar\omega$ per output excitation. An emulator can use scaled Fourier coordinates and a measured squared joint amplitude. First calibrate the total, share and single-pair support with a separate, randomized sample, including missed, stray and multiple events. A programmable phase step across the share midpoint and an orthogonal memory tag allow the two controls. A frequency cut independent of total is only an approximation to a share cut. Bound the discrepancy or implement the joint cut at preparation. The signal predicted for traced orthogonal marks is the same as for an incoherent classical mixture of paired wave amplitudes.

For each test launch record both arrival times. If the pair is valid and $|u|\le10/0.7007$, assign $\exp(-0.7007|u|)$. Assign zero otherwise. Do not condition on detecting both. Use independent timing pulses to establish path offsets, jitter, finite common-time acceptance, false pairs, collection and recovery. The uncut score is Lipschitz with constant 0.7007. A mean absolute delay error of 0.001 costs at most 0.0007007 plus $e^{-10}$ for possible boundary crossings. Include spectral response uncertainty, losses and false records within the agreed directional error budgets. Clock rate and time windows are fixed. A direct observation of exponential weights in a continuous wave emulator requires its own error analysis.

**Single primary decision.** Reject the specified perfect-tag hypothesis for a mean score above 0.3816465 in 610 independent launches. Under the [bounds](sheettime-test.csv), either one-sided error is at most $\exp[-2(610)(0.0614785)^2]<0.01$, given the 0.005 bias budget. Power is for the specified calibrated flat coherent alternative. The opposite decision can exclude that high score under the same error budget. It cannot establish that a label existed. Only the projected state's two-sector incoherence is tested. Assigning a label earlier and erasing it coherently is outside that hypothesis.

The sample size excludes calibration. For example, zero violations in 11,511 independently verified support trials give a one-sided 99% binomial upper bound below 0.0004 under ideal verification. An unresolved energy bin touching a boundary must be charged conservatively. If calibration cannot resolve this, the numerical limit cannot be used. Calibration error probabilities add separately. Even a 10% independent pair loss reduces the coherent reference to 0.40358 and voids the stated power guarantee. At 30% the reference is 0.31390. Masking misses would invalidate the comparison. No physical data were taken.

## Numerical checks

From the root run

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/sheettime.py
python3 -B OpticalStates/sheettime_plot.py
~~~

Uses the local [40P solver](pairtime.py) for the profile under test. Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Deterministic. Eight tables and the plot were reproduced byte for byte in an empty directory with copied scripts.

* [Three independent evaluations](sheettime-data.csv) compare the analytic rectangle integral, Fourier propagation in each half followed by integration over both delay signs, and the squared Poisson filling integrated over the real line after a tangent substitution. The direct comparison truncates at exponent 48 with error below $e^{-48}$. [Grid changes](sheettime-grid.csv) separately vary delay, spectral and spatial orders. All refined tests agree within $10^{-7}$ including the $\pi/3$ phase and additional depths. Restricting the sheet integral to the band gives 0.38960 in place of 0.44868 at $h=1/2$ for equal phases. The [profiles](sheettime-profile.csv) show why.
* [Per-launch scores](sheettime-launch.csv) average over uniform probability in the high band, varying quadrature order for the total alone. The phase reversal and the mixture have different scores. The held-out phase gives 0.36379. These controls have no extra hypothesis tests. A grid provides no independent trials.
* [Jumps](sheettime-jumps.csv) predict a logarithmic coefficient 2.97287 for the numerical common maximizer. [Truncated means](sheettime-tails.csv) integrate the wave directly up to 512 periods, using 480 and 820 spectral nodes per interval. The spectral magnitudes are even for the real examples. These plots use $w=1$. For the triangle [longer integration](sheettime-tent.csv) reaches a cutoff of $8192\pi$ and agrees within $10^{-7}$ with $12\log(2)/\pi$. A four-point integration per period fails this tolerance. The proof of infinite mean uses the analytic jump argument independently of quadrature.
