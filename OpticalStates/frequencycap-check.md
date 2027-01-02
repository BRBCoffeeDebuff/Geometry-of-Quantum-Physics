# 59O · A frequency test with all launches counted

[Reader](frequencycap.md) · [Proof](frequencycap-proof.md) · [Literature and protocol](frequencycap-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B frequencycap.py
OPENBLAS_NUM_THREADS=1 python3 -B frequencycap_plot.py
~~~

[144 evaluations](frequencycap-data.csv) · [Simulation](frequencycap.py) · [Figure](frequencycap_plot.py)

### Numerical checks

Integrate the fields squared at 32, 128 and 512 midpoints per ripple. Propagate unresolved amplitudes, difference their squared norms for the classical probabilities and compare with continuous rates integrated from the analytic primitive. Deterministic, no seeds. Test zero modulation separately, rates 0.25 and 0.9 in addition to 0.5, and fixed depth 0.2 as the broken frequency control. The greatest absolute energy, field area or terminal residual was below $8\times10^{-15}$. Largest timing differences between the two discretizations were $3.29\times10^{-6},2.05\times10^{-7},9.85\times10^{-9}$ or less. The largest relative miss difference fell from 0.00322 to 0.0000126. A common quadrature bias can affect both calculations, especially around absolute-value corners. The analytic limits provide a separate check.

### Example instrument rule

At $q=0.5,n=8,a=1/8$ multiply the path sign by the sign of the cosine at the event time. Enter zero for silence. This fixes one contrast in advance with an independent-label benchmark of zero for the balanced apparatus. The simulated mean is 0.03978. For 20,000 independent launches the two-sided 95% Hoeffding radius is 0.01921 to five decimal places. With an independently certified absolute bias at most 0.005, reject independence above 0.0243 in magnitude. No scan over depths or phases. Use known events to check missed records, sign errors, jitter and dead time and separate spectral measurements for the energy and second moment. An unknown phase shift can erase the signal.

The full inequality needs separate random interruptions, a terminal check, first-label verification and a lower bound on discrepancy, for example half the absolute score after allowance for uncertainty. With zero interruption failures a one-sided 95% upper limit below $4.30\times10^{-7}$ alone needs about seven million independent trials. Simultaneous inference would require allocating error across all checks. The frequency inequality constrains the quadratic detector model. The sign test alone only probes independence.
