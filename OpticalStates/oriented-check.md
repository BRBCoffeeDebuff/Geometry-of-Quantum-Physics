# 37A · An optical comparison and two algebraic failures

[Picture](oriented.md) · [Proof](oriented-proof.md) · [Protocol](oriented-protocol.md) · [Solver](oriented.py) · [Chart](oriented_plot.py)

## The admissible experiment

Use a squeezed vacuum with amplitude gain $h=2$ and its low-noise component along cosine. Mix with vacuum on a balanced splitter. On the difference arm choose either a passive bypass or a **noisy** phase conjugator. Recombine and measure the fraction of launches with no signal on the original input arm. Read the other detector as a diagnostic and include the primary arm regardless of the other record. Use uniform power transmission $a=.5$ after the circuit, calibrated independently. Keep spectral and temporal mode, gate, path length, pump conditions and detection threshold fixed. Record missed gates and recovery failures. The test requires them to be bounded within the readout allowance.

The conventional quantum comparison uses covariance $V$ scaled to unit vacuum variance. A minimum-noise Gaussian conjugator sends $V$ to $ZVZ^T+2I$ at unit amplitude gain, from [Cerf and Iblisdir, Eqs. 2–4](https://arxiv.org/pdf/quant-ph/0012020#page=2). Equivalently measure both components by heterodyne and prepare the conjugated coherent amplitude. Without the added noise this would be the impossible local reflection. After recombination half the added covariance enters each arm. Thus the primary covariance just before attenuation is

| Device | Cosine | Sine |
|---|---:|---:|
| Bypass | $h^{-2}$ | $h^2$ |
| Perfect reflection, disallowed | $h^{-2}$ | $1$ |
| Minimum-noise conjugation | $h^{-2}+1$ | $2$ |

For covariance $V$ in the table the quiet probability is $2/\sqrt{\det[(2-a)I+aV]}$. The predictions are **.838628** for bypass and **.867722** for noisy conjugation. The noisy output can be quieter because it loses the large variance of the stretched sine. The formal perfect-reflection value **1.109400** violates the probability bound. At $h=1$ the ordinary blank gives one for bypass and .8 for the noisy device. At zero transmission every response is one. A device given the true classical waveform label could simply conjugate it. Such a device does not operate blindly on arbitrary unknown squeezed inputs.

Measure the two incident variances separately. Verify gain, readout efficiency, excess noise on a blank and phase locking with independent reference pulses. Misalignment mixes the large variance into the small one. Bound its effect together with dark events, dead time, unused modes and calibration uncertainty by .003 absolute probability for each prediction. Under independent trials, use the single preregistered [decision](oriented-test.csv). Above .853175 choose noisy, below choose bypass. Treat a tie as inconclusive. With $d=.02909396$, Hoeffding's bound gives $\lceil\log(100)/[2(d/2-.003)^2]\rceil=17{,}270$ launches for .01 directional risk using the full precision gap. Calibration runs are additional. If the total bias or independence requirement fails, the bound does not apply. Only two specified implementations are compared. A decision in favor of one would disfavor the other under these conditions. Neither a noiseless conjugator nor a departure from standard optics is an experimental null here.

## Independent checks

Run oriented.py and oriented_plot.py per [Replay](README.md#replay). Computations are deterministic.

* [Matrices](oriented-area.csv). Recover the signed diagonal using ordinary rotations around seven test matrices. Propagate a two-point classical distribution of complex labels through each operation and compare the zero-reference reading with direct scalar multiplication by the determinant. Nontrivial magnification and negative determinants both work on ordinary labels. The inverse restores the scan. These are exact classical countermodels, not physical quantum devices.
* [Magnification](oriented-scale.csv). A mixture of one excitation with probability $\eta$ and blank otherwise has $Q(z)=e^{-|z|^2}(1-\eta+\eta |z|^2)$ and $\chi(k)=1-\eta |k|^2/4$. A hypothetical reversible scalar gain $c$ preserving blank would send $\chi(k)$ to $\chi(ck)$. The resulting zero-setting quiet rate is $1-\eta c^2$. At $\eta=.25$ and $c=3$ it gives $-1.25$. Numerical inversion of the radial transform checks this formula. A single fixed gain below the threshold need not fail on this test. Repetition supplies larger gains.
* [Independent integration](oriented-data.csv). Propagate real covariance matrices through the actual four-dimensional splitter network. Independently use the two output variances in the table after attenuation and integrate the overlap with a vacuum Wigner Gaussian, $2\,\mathbb E e^{-(x^2+p^2)/2}$ in unit-vacuum coordinates. Compare 16, 64 and 256 Gauss–Hermite nodes per coordinate. At gain 3 and full transmission the bypass gives .55607 with 16 nodes instead of .6. At 256 nodes all comparisons, including gain 1.3, pass the $10^{-9}$ target. For the forbidden model the Gaussian integral is only a check of an algebraic expression. Quadrature nodes are not launches.

The exact theorem and experimental design have different hypotheses. The experiment compares two allowed controls at one setting. It cannot verify universal substitution of scans or arbitrarily many repeatable inverse cycles.
