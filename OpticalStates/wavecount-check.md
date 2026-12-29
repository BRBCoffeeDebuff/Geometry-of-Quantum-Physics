# 41B · Counting the waves independently

[Reader](wavecount.md) · [Fixed design](wavecount-protocol.md) · [Proof](wavecount-proof.md)

## A proposed comparison

Prepare independent copies of the matched particle and vacancy of [41A](onepole.md) from a calibrated pair of channels. Fix the same time width $\tau$ and reference center. Mix the underlying fermion channels by either zero or 45° before reading the two diagonal currents. Rotating the two bosonic density outputs **after** forming them would conserve their total occupation and fail this comparison. Apply the same high-pass acceptance to both density channels, $2\tau k\ge .5$ in angular frequency. For $\tau=100$ ps the cutoff would be about 398 MHz. Use a number-resolving measurement of the combined outputs with independent .8 efficiency and no ideal dark events. If converting to radiation, one would need a calibrated linear swap from the neutral density modes to initially empty electromagnetic modes across the accepted band, preserving their frequencies and independent of net channel charge. We have no such hardware result.

For $w=0$ at alignment or $w=.5$ at 45°, define $s=.8(1+.5)\exp(-.5)$ and $\mu=1.6 E_1(.5)$. The predicted blank probability is $w(1-s)+(1-w)e^{-\mu}$. The one-count probability is $w s+(1-w)\mu e^{-\mu}$. The rest have two or more counts.

| Analyzer | Blank | One | At least two |
|---|---:|---:|---:|
| Aligned | .408347 | .365731 | .225922 |
| Rotated 45° | .340255 | .546784 | .112961 |

[Data](wavecount-data.csv). A calibrated single in-band boson would give .2, .8 and zero. A classical field followed by conditionally Poisson counting cannot exceed $1/e$ for exactly one even with random intensity. This last comparison assumes linear counting without saturation. A saturating detector could fake a high one-count rate. For the actual charged source the conventional quantum calculation is exactly the one above.

**One test.** Count complete valid trials with exactly one recorded quantum. Score all other trials zero, keeping blanks, multiple counts, misses and malformed acquisitions. Use 926 independent preparations at each angle, randomized in balanced order and separated sufficiently to reset. An excess of at least 84 singles in the rotated sample rejects equal rates. A smaller excess challenges the calibrated pair prediction. The [midpoint](wavecount-test.csv) of the predicted contrast .18105286 and zero is .09052643. With an absolute contrast bias budget of .02 the two-sample Hoeffding bound is $\exp[-926(.09052643-.02)^2]<.01$ in either direction. The filter optimization and other settings generate no extra decisions.

Check initial filling, orientation, waveform, channel charge sensitivity, bandwidth, pulse tails, background, number resolution, delayed counts and recovery independently. With independent Poisson background $d$ per trial the one-count probability becomes $e^{-d}(P_1+dP_0)$, exposing the importance of also measuring blanks. Bound high-frequency losses, mode mixing, finite acquisition windows and false singles from merged double counts in the total contrast budget. Independent calibration failure adds to the statistical risk. No trials were observed. The sharp mathematical filter and threshold are idealizations.

## Independent calculations

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/wavecount.py
python3 -B OpticalStates/wavecount_plot.py
python3 -B OpticalStates/verify_counts.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. NumPy default generator seed 412026 for the [frame checks](wavecount-axes.csv), otherwise deterministic. The combined verifier reproduced 47 tables and seven figures for 40V–41B byte for byte in a disposable directory.

1. **Same channel.** At integer total grade $N$, form the uniform particle-hole amplitude. The [fermion calculation](visible_modes.py) builds every normalized density occupation of this grade by actual signed orbital moves. The [resolved table](wavecount-modes.csv) puts all weight in the single oscillator, including grade 16 with 231 partitions. An alternating relative phase at even grades gives zero in that oscillator. This violates the common pulse assumption and checks sensitivity to signs.
2. **Different channels.** Approach the time line with spacing $h$ in the dimensionless coordinate $x$. Each orbital has geometric level probabilities $(1-r)r^j$ for $r=e^{-h}$, $j\ge0$. At total grade $j+1$ there are $j+1$ choices. In separate charge sectors the two shifted ground states use the first energy step and partition the remaining $j$ steps into density modes. By [32P](../Receivers/ripples-proof.md) a partition in one arm with multiplicities $k_l$ has oscillator weight $\prod_l(l^{k_l}k_l!)^{-1}$ after extracting the common geometric factor. The signs disappear on counting. Multiply the two partition series marking a detected quantum by $y$. The generating function for the coefficients at residual grade $j$ is
$$
 A(z,y)=\exp\left[2\sum_{l\ge1}\frac{z^l}{l}(1-\eta_l+\eta_l y)\right],\qquad
 \eta_l=\eta\,\mathbf1_{l\ge K}.
$$
   The code computes the coefficients of $y^0,y^1$ by differentiating in $z$, multiplying back by $z$ and using prefix sums over earlier grades. It then sums with weights $(1-r)^2 r^j$. This retains unresolved waves without enumerating a divergent number of soft modes. At $y=1$ the grade coefficient is $j+1$. The same-channel sum tests the threshold directly at grade $j+1$. Neither computation calls the continuum count predictions to set the evolved weights.
3. **Grid errors.** [Grid](wavecount-grid.csv). Cutting total dimensionless grade at four loses about 8.81% of the weight at $K=16$. Forty suffices to isolate the effect of level spacing here. Place the cutoff between levels with $h=.5/(K-.5)$. At $K=8192$ the largest checked absolute discrepancy is below $4\times10^{-10}$ for efficiencies .8 and one. With $h=.5/K$ the first accepted level lies right on the threshold and the $K=4096$ discrepancy is about $4.84\times10^{-5}$. These grids do not count as repeated experiments.
4. **Filters.** [A scalar root solve and an independent quadrature optimization](wavecount-best.csv) agree on the optimum rate to $10^{-10}$ and the location to $10^{-8}$. [Threshold curves](wavecount-curve.csv) include the lossy control. A [mode projection](wavecount-filter.csv) uses log-frequency quadrature separately from the analytic norm formulas. The lowest edge in the last row is $e^{-500}$ in dimensionless frequency, an impractical resource. Its near-saturation illustrates why a supremum is different from an available device.
