# 89Q · What one signed average can tell us

[Index](README.md) · [Prior work and test design](signedcube-protocol.md) · [Program](signedcube.py) · [Data](signedcube-data.csv) · [Samples](signedcube-grid.csv) · [Checks](signedcube-trials.csv) · [Controls](signedcube-controls.csv) · [Precision](signedcube-budget.csv) · [Replay](README.md#replay)

Send a pulse through a voltage meter that preserves the sign of the wave. Cube the voltage before averaging over one period. A narrow positive spike gets much more weight than a broad shallow trough. A pulse made from equal harmonics lining up at one instant gives the largest possible reading. **A nearly maximal reading guarantees that the whole waveform is close in mean square to that pulse, shifted in time.** The number alone cannot locate that instant.

![Aligned, phase-rotated and inverted pulses on the left. The signed reading depends on the reference phase and disappears in a high band on the right.](signedcube.png)

The catch is important for light. Suppose all frequencies lie between 400 and 500 THz. Adding two of them always takes you outside the band. The long-time signed cubic average vanishes even for a perfect pulse. A reference that translates the spectrum to harmonics 1 through $d$ changes the experiment. Its phase and gain calibration then belong in the claim.

## What the meter measures

Let $x=\omega_0 t$, $g(x)=\sum_{k=1}^d z_k e^{ikx}$ and $f=g+\overline g$, with $|z_k|=1$ and $d\ge2$. Divide physical voltage by the known magnitude of one positive-frequency coefficient. Write $\langle\cdot\rangle$ for a uniform average over a period. Let $f_*$ have all $z_k=1$. By Parseval, the relative squared waveform distance is

$$
F=\min_\theta\frac{\langle |f(x)-f_*(x+\theta)|^2\rangle}{2d}
=\min_\theta\frac1d\sum_k|z_k-e^{ik\theta}|^2 .
$$

For a direct waveform the reference is this aligned pulse. For two arbitrary holograms first extract and normalize the relative phases as in [89P](wraptime.md) and synthesize $f$. That uses two complex records. A raw reading on just the second pulse cannot make the arbitrary-reference comparison.

In $f^3$ only products with two positive frequencies and their negative sum, or their conjugates, can average to a constant. Hence

$$
C=\frac{\langle f^3\rangle}{3d(d-1)}
=\operatorname{Re} S,\qquad
S=\frac{2}{d(d-1)}\sum_{i+j\le d,\ i,j\ge1}z_i z_j\overline{z_{i+j}}.
$$

This is the familiar third-moment sum, normalized by its aligned maximum. Each unit product $v$ satisfies $|1-v|^2=2(1-\operatorname{Re}v)$. The loss $L$ of [89P](wraptime.md) is exactly $2(1-C)$. Its two inequalities prove

$$
\boxed{\quad (1-C)/6\le F\le 5\frac{d-1}{d+1}(1-C).\quad}
$$

For example $C=0.999$ on 16 equal tones gives relative RMS error at most 0.0665 before measurement error. This is a sufficient guarantee. The exact delay fits have $C=1$. The forward prediction takes one Fourier expansion. The reverse implication uses the wrapped-phase proof. No inverse propagation model enters.

A second reading with all positive coefficients multiplied by $i$ gives $-\operatorname{Im}S$. With a free common phase $\beta$, replace $C$ by $|S|$ and the fit by that to $e^{i(\beta+k\theta)}$. Apply the two inequalities for every rotation of the record and take the minima of each side. A global sign flip sends $C$ to $-C$ and leaves $|S|$ fixed. A common phase is an extra freedom for this real field. It generally cannot be made by a delay.

## Where the assumptions matter

* For known coefficients of magnitudes $0<a\le a_k\le b$, normalize by the aligned cube with those magnitudes. The deficit is a weighted average of $1-\operatorname{Re}v$ with weights $a_i a_j a_{i+j}$. It differs from the flat deficit by at most a factor $(b/a)^3$ in either direction. For a relative waveform fit with those amplitudes, another factor $(b/a)^2$ suffices by the same comparison. Missing lines can erase every comparison. A list of odd harmonics alone gives zero cube. A single tone always has zero cube and no normalization.
* For $M>3d$ equally spaced samples over a period, no nonzero frequency of $f^3$ can be divisible by $M$. At $M=3d$ the measured numerator gains $2\operatorname{Re}z_d^3$ for a grid starting at zero. At $M=d$ the aligned 127-tone reading is 2.688, outside the true range. Clipping the reported answer at 1 would hide the calibration failure.
* A conventional coherent-state mean voltage gives the same formula as a classical wave after gain calibration. Raw nonlinear measurements can include extra noise terms. For additive zero-mean noise, the expectation of the cubed sample acquires $3 f(x)\operatorname{Var}(\eta_x)+\mathbb E\eta_x^3$. Constant variance and symmetric noise cancel on averaging a zero-mean wave. Saturation or phase-sensitive noise need an independent test. An ordinary intensity meter loses the sign.

## Checks and one proposed decision

Run **python3 -B LocalExchange/signedcube.py** in the [pinned environment](README.md#replay), seed 89017. Direct time sums at $3d+1$ and twice as many samples were checked against independent frequency convolution. The Fourier fit grid has excess at most $\overline{k^2}(\pi/M_{\rm fit})^2$ by the second derivative at a best shift, holding any fitted common phase fixed. The 508 binary profiles, six sizes of programmed pulses and held-out 127-tone run met the registered tolerances. The chirped 127-tone value changed from 0.79424 to 0.80950 after an 18% amplitude ripple and renormalization. The two measurements agree on perfect alignment while weighting defects differently. These are deterministic comparisons.

For the registered 16-tone test, use an independently calibrated voltage source, phase reference, linear bandwidth, peak headroom and period clock. Inject known delayed and reversed pulses. Check noise and drift with the same gain settings. For one stable waveform, average 400 independent normalized period readings. With sub-Gaussian noise proxy 0.02 per period and total absolute calibration bias bounded by 0.002, subtract $0.002+0.02\sqrt{2\log(200)/400}$ from the mean. Reject $F\ge0.04$ if the mean exceeds **0.996189**. This is one-sided at 0.005, reserving 0.005 for the envelope test. For a measured mean of 1 the resulting upper bound on $F$ is 0.02319. A drifting delay can give 1 on every period while having no single common clock across periods.

The detector compresses a large set of phase comparisons to one real observable for one chosen template. It supplies no energy scale, no path through the interior and no individual photon record.
