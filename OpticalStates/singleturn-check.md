# A rational certificate, explicit rotations and one rejection rule

[Reader](singleturn.md) · [Proof](singleturn-proof.md) · [Literature and protocol](singleturn-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B singleturn.py
OPENBLAS_NUM_THREADS=1 python3 -B singleturn_plot.py
~~~

[Interval certificate](singleturn-cert.csv) · [Direct exponentials](singleturn-checks.csv) · [Scan](singleturn-data.csv) · [Power](singleturn-power.csv) · [Code](singleturn.py)

The analytic proof uses only the preselected interval and the rational low-spin certificate. For visualization the code separately scans spins 2 through 128. SciPy Jacobi evaluation, the Legendre identity and direct exponentiation of the spin rotation agree to $1.6\times10^{-13}$ or better including held-out spin 127 and transmissions 0.7469 and 0.7537. No samples or seeds are involved. At 75% the exact higher-spin maximum is $729/4096=0.1779785$. A meter accepting all nonpositive orders at spin three reports 0.54052734. At exact balance spin two passes the ordinary test. A shift in a diagonal phase convention cannot fix that failure.

**Stand-alone design.** Use a two-path source of order two with an independently verified zero path and the [orbit assumptions](onearm-proof.md). Fix the mixer beforehand. Check its intensity transmission using independent classical calibration, interferometric delay and polarization controls, verifying that the same group controls apply to the tested wave. Require 0.745 through 0.755. Test the event that the previously empty path has generator exactly zero. Count missing launches as failures. Calibrate the zero projection on both signs of candidate order, independently of any positive-only photon model. If unavailable, a calibrated full-ray projection gives the same conservative test on the pure orbit. Choose one readout before data collection.

Reserve 0.025 probability for failure of calibration, including the interval, and require at most 0.005 residual absolute shift in the rate for all other imperfections together. With at least 10% higher weight, the null rate is at most $0.9(0.755)^2+0.1(0.43)^2+0.005=0.5365125$. Under the ordinary sector it is at least $0.745^2-0.005=0.550025$. For **20,000 independent trials** reject the higher-weight null on **10,869 or more** verified returns. Binomial size at the ceiling is 0.024946 or less and power at the lower alternative is 0.96964. This is a more conservative margin than the [randomized design](orbitreturn-check.md) and uses simpler controls. The two designs are alternatives. If used together as confirmatory tests, allocate the error budget jointly.

A successful test bounds contamination of the chosen passive orbit under the model. No experiment has been performed, no physical sign-sensitive detector has been established here, and photon emission, absolute action calibration and the existence of a registered outcome remain separate questions.
