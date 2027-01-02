# One finite experiment and the sensitivity of its forecast

[Reader](oneblink.md) · [Proof](oneblink-proof.md) · [Literature and protocol](oneblink-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B oneblink.py
OPENBLAS_NUM_THREADS=1 python3 -B oneblink_plot.py
~~~

[Four forecasts](oneblink-data.csv) · [Mixture optimization](oneblink-front.csv) · [Response scan](oneblink-response.csv) · [Matching monitor laws](oneblink-pairs.csv)

Use stationary independent copies and a randomized routing schedule with exactly $L=150000$ monitor and $S=100000$ sign launches. Register all gates by launch time. Include no-click, all simultaneous ports, missed gates, dark and recovery flags. For the forecast use the [51G four-port readout](countback-check.md), including a fair guess on blank gates and a random clicked port on coincidences. Freeze decisions before axis disclosure. Apply identical criteria to every gate. All calibrations must be independent of the scored sample.

**One primary rule.** To reject $p_1\le.80$ require
$$\widehat P-c\widehat Q>1/2+.8d+
\sqrt{\tfrac12\log(1/.04)(1/S+c^2/L)}=0.6449233336\ldots.$$
Use the unrounded formula. Hoeffding applied to the independent weighted binary variables controls risk by .04. Reserve .01 for simultaneous calibration uncertainties. The monitor response lower bound must cover every spatial, temporal, spectral and polarization mode. Use independently characterized transmission and detection standards, calibrated shutters, pulse pairs for recovery and blank gates for dark rates. Check the encoder with reference interferometry and exclude timing or nonoptical label leakage. Unverified common phase averaging or a blind monitor mode voids the inference. Calibration of an arbitrary unknown response for all count sectors does not follow from a few probe pulses. A justified thinning model or comparable guarantee is necessary.

With actual click rate .201 and a one-photon, .96-throughput forecast, the adverse score estimate is .92896008. Summing the binomial sign tails over the monitor-count distribution gives power .99839. The coarser Hoeffding lower bound .87445 **misses** the .90 target even though the binomial forecast passes it. At .93 through efficiency the forecast drops below $2\times10^{-7}$, and at monitor click rate .215 it drops below $2\times10^{-18}$. Extra monitor clicks lower power. These alternative cases are diagnostics only. No data were collected.

The code checks the affine inequality by a probability-mixture linear program through 60 photons at 21 fixed single fractions. The proof uses monotonicity of the lower click probability for all higher sectors. A direct number measurement, autocorrelation test or a series of attenuation settings may be simpler if available. The sign game adds information in a restricted apparatus with one fixed binary monitor.
