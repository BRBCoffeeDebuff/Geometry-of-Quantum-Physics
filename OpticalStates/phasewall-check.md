# Testing a diagonal interaction between arbitrary passive mixers

[Reader](phasewall.md) · [Proof](phasewall-proof.md) · [Literature and protocol](phasewall-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B phasewall.py
OPENBLAS_NUM_THREADS=1 python3 -B phasewall_plot.py
~~~

[Random devices](phasewall-data.csv) · [Local fits](phasewall-search.csv) · [Controls](phasewall-controls.csv) · [Precision](phasewall-power.csv) · [Code](phasewall.py)

Use the symmetric tensor square of each programmed matrix, multiply the intermediate occupation amplitudes by random phases, and measure all final patterns. Seed 5207, sixty trials for each width 3, 4, 5, 6 and 9. Pre- and post-phase compressed number matrices agree within $10^{-9}$. Optimize separate objectives with four local BFGS starts each using Hermitian matrix exponentials. All converged by the chosen gradient tolerance, with one lower local result in the six-phase objective. The largest local values 0.8012243 and 0.7974608 are achievable estimates only. The unrestricted bunched map has 100% Fourier success and 90.8248% game success. The complementary split map routes the correct patterns on the Fourier probes yet gets zero whole credit. The one-body diagonal test alone is necessary and insufficient.

**Instrument comparison.** Probe the device with the three equally weighted Fourier challenges, independently chosen, without a separate label channel. These require preparation of a general two-photon wave and independent calibration of its relative phases. Record the three total occupations with number resolution. Count any wrong group, incomplete detection or excess as failure. A passive loss path can be retained as an auxiliary output. Verify model support, empty ancillas, dark counts, timing window, recovery, cross-talk, absence of feedback and single use of the phase device. Reserve a 0.003 upward probability allowance covering the entire calibration with failure probability at most 0.025. Phase labels or a spurious record could invalidate that bound.

The null success is at most $1-1/54+0.003$. On 2,000 independent launches reject at 1,980 successes or more. The binomial size before the calibration allowance is 0.02277. Power at true success 0.995 is 0.99846, falling to 0.55909 at 0.99. This needs exceptionally efficient collection of both photons. It tests an architecture within quantum mechanics and requires no assumptions about a new spacetime geometry.
