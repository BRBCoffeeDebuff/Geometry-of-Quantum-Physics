# 59A · Comparing records at the same loss of coherence

[Reader](jumpcost.md) · [Proof](jumpcost-proof.md) · [Literature and protocol](jumpcost-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B jumpcost.py
OPENBLAS_NUM_THREADS=1 python3 -B jumpcost_plot.py
~~~

[36 comparisons](jumpcost-data.csv) · [54 direct checks](jumpcost-small.csv) · [Calculation](jumpcost.py) · [Figure](jumpcost_plot.py)

The weak recursion uses tilted fair signs. An independent direct amplitude tree through eight reports checks visibility at each step and both sums of squared changes. It constructs the actual recording derivative on half bins, checks every prescribed average and integrates its logarithmic kernel using a second primitive of $\log|t|$. The [bin lower bound](recordedge-proof.md) holds in each case. For martingales the cost also agrees with the single-pulse formula. The largest tabulated identity error was below $4\times10^{-16}$ at tolerance $10^{-8}$. The idle probe writes nothing. Phase flips reduce visibility with zero share change.

The calculations use deterministic quadrature, no random seed. Doubling the 1,024 Hermite nodes shifts either limiting score by under $10^{-8}$ at fixed 96-point time quadrature. This is a convergence check, without a certified quadrature error. At 4,096 steps with exponent one the share and angle discrepancies from their limiting estimates are about $2.5\times10^{-6}$ and $6.4\times10^{-6}$. Both held-out exponents 0.25 and 2 give the same ordering. The finite trace action in the small table is an achievable example. The plot reports squared changes, without the common logarithmic factor or finite offsets.

### Possible meter comparison

At 64 steps and exponent one the two share predictions are 0.15803 and 0.19240. Calibrate endpoint sign probabilities, phase preservation and bin gains separately. Use interrupted runs to check mean fringes. Retain all launches and bound any unresolved share scores by their entire range $[0,1/4]$. For 5,000 independent trials of one designated setting, Hoeffding gives a two-sided 95% radius 0.00481 for the mean terminal squared displacement. Even adding a 0.005 absolute bound on total calibration, model and missing-data error keeps the intervals separate. Reject the designated implementation if its prediction lies outside the expanded interval, conditional on that calibration bound. Other exponents and the angle scan are diagnostics. This estimates the share coefficient under the fair-update model. A physical action test would also need the full calibrated waveform and finite-band tail errors. The extra recorder and any rule favoring low action are physical premises. No disagreement with conventional quantum measurement follows.
