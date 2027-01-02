# Coincidence patterns and a prospective whole-pair test

[Reader](pairpay.md) · [Proof](pairpay-proof.md) · [Literature and protocol](pairpay-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pairpay.py
OPENBLAS_NUM_THREADS=1 python3 -B pairpay_plot.py
~~~

[Angles](pairpay-data.csv) · [Controls](pairpay-controls.csv) · [Search](pairpay-search.csv) · [Power](pairpay-power.csv) · [Code](pairpay.py)

The program evaluates complex amplitudes for every two-photon occupation, groups by physical receiver and compares the result with the squared single-particle likelihood. Seed 5205 generates 48 isometries per size and five local optimizations at each of 3, 4, 6 and 11 modes. Eleven fits stopped without a convergence flag and are retained. The largest candidate success was 0.59374999999998. The aligned direct comparisons pass $10^{-9}$. A $\pi/2$ shift on the middle component changes success from 0.59375 to 0.34375, invalidating the independent-draw shortcut. The equal trine gives 0.42162 whole correct and 0.03672 whole wrong. Ignoring the remaining 0.54167 would give a misleading conditional success of about 92%.

### One all-launch comparison

Use three receiving groups with number-resolving detectors and a common gate long enough for both photons, shorter than the pulse separation. Confirm recovery before the next independent launch. Set the switch before interference, record the three counts, then disclose the diameter. Select the group only on a permutation of $(2,0,0)$. All other records fail, including single, zero, higher and coincidence records. Photons of the same frequency carry a stipulated energy per photon. A binary click is insufficient.

The null is passive optics on the aligned input. Require independent calibration with failure probability at most 0.025 bounding *all* upward shifts by 0.005, giving ceiling 0.59875. Budget 0.004 for unrestricted preparations including extra photons and 0.001 for phase, timing, spurious counts and all other favorable errors together. Confirm the preparation phase by interference, check ancillary modes, randomize settings independently, monitor polarization and delays, and calibrate number resolution, cross-talk, dark gates, pileup and recovery. The allowance is a proposed requirement.

For 4,000 independent launches reject at **2,457 or more** whole correct. The exact binomial tail at the ceiling is 0.023454 or less. The planning joint receiver has 0.996 good inputs. For those, assume independent per-photon efficiency $\eta$ and dark probability $10^{-5}$ per group. The no-dark contributions to zero, single and double records are $0.996(1-10^{-5})^3$ times $(1-\eta)^2,2\eta(1-\eta),\eta^2$. The two-photon records from the ideal joint isometry all land in one group. Treat every other trial as failure for a power lower bound. At 84% efficiency predicted success is at least 0.63827, with power 0.99922 or higher. At 80% the corresponding power calculation is only about three in a million. Entries printed as one reflect numerical rounding. This proposal stands alone. It tests the passive class under calibrated assumptions. Ordinary quantum mechanics predicts both cases.
