# 59N · Independent field and trajectory checks

[Reader](rotatingdrive.md) · [Proof](rotatingdrive-proof.md) · [Literature and protocol](rotatingdrive-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B rotatingdrive.py
OPENBLAS_NUM_THREADS=1 python3 -B rotatingdrive_plot.py
~~~

[72 schedules](rotatingdrive-data.csv) · [68 spectral checks](rotatingdrive-fft.csv) · [Program](rotatingdrive.py) · [Figure](rotatingdrive_plot.py)

The time calculation advances unresolved amplitudes by midpoint power and separately accumulates the probability of a first declaration. It compares tick masses, whole-cycle restoration, total probability, energy and zero signed integral. Refining 16 to 48 points within a pulse preserves the peak intact miss. Along a single tick the changing amplitude moves monotonically between its endpoints and the squared projection error is convex in it. The maximum is at an endpoint. The largest exact-identity or quadrature-refinement discrepancy was below $2\times10^{-14}$ at tolerance $10^{-9}$. Includes two and five paths and an idle test. Deterministic calculations.

The continuum action estimate integrates the logarithmic field kernel $-\log|t-s|/\pi$ against each line. The unit tick autocorrelation at lag $x$ in $[0,1]$ is $(1-x)\cos(2\pi x)+\sin(2\pi x)/(2\pi)$. The additive logarithmic constant integrates to zero. The program combines the two lag signs, includes every repeat on the same line and uses Gauss quadrature with a fourth-power change of variable. An independent padded Fourier sum uses sampled waveforms. An initial 64 samples per tick and padding factor 64 missed the three-tick continuum estimate by 0.000043, above the chosen $2\times10^{-6}$ check. The retained table shows successive refinement. At 512 samples and padding 64 the difference is below $3.2\times10^{-7}$. The longer schedules pass at 128 samples and padding 64. The rectified control rises with increasing low-frequency resolution. These convergence tests are not certified quadrature bounds.

### One possible measurement

Use twelve ticks at $m=3,q=1/2$. With the units $E_*,L$, relative control energy is 2.07944, peak power 5.35545 and action about 0.03796. Calibrate $E_*$ by survival on each definite path and unrelated pilot envelopes. Capture signed line voltages and bound unobserved spectral tails and detector recovery. Use the [59L score](firstlabel-check.md) with schedule registration fixed in advance. A path-independent clock gives zero and this model gives 1/3. On 500 independent launches the 95% two-sided radius is below 0.061. With 0.03 allowed for total timing, label and missed-event errors reject a specified implementation at deviation above 0.091. The energy and action readings are control checks, not additional significance tests. The result tests the engineered rate law over calibrated durations only.
