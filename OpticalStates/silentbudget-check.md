# 59S · Prices and statistical power

[Reader](silentbudget.md) · [Proof](silentbudget-proof.md) · [Literature and protocol](silentbudget-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B silentbudget.py
OPENBLAS_NUM_THREADS=1 python3 -B silentbudget_plot.py
~~~

[84 grid evaluations](silentbudget-data.csv) · [10 analytic extrapolations](silentbudget-scale.csv) · [Code](silentbudget.py) · [Figure](silentbudget_plot.py)

Run the directed clock, the weak fast admixture, fast clock alone and high-energy clock. Calculate positive energy and jump intensities directly from the two amplitude vectors and a separate fast coordinate. Compare with analytic integrals. Use 32, 128 and 512 samples per oscillation and per fast lifetime over its first 40 lifetimes. No random draws. Check launch rate and endpoint mass below $10^{-8}$ separately from numerical integration. Maximum analytic residual below $5\times10^{-16}$. Maximum absolute energy quadrature error fell from 0.0000215 to $8.37\times10^{-8}$, relative miss error from 0.000113 to $4.40\times10^{-7}$ and probability closure error from 0.000326 to 0.00000128.

At 256 cycles the weak admixture has initial rate about 25 million, integrated excitation 4.19234 and discrepancy 0.01924. The general formula only gives 0.63356, worse than the binary bound $q/2$. The second table uses closed integrals even for extremely short periods. Its contrast column is the large-frequency approximation, not a grid calculation. Even at $2^{24}$ cycles, (1) with eight temporal subdivisions on a logarithmic scale gives 0.01498 or less versus a leading discrepancy around 0.000074. These numbers illustrate poor practical conditioning. There is no experimental precision claim.

### How to attempt a rejection

Choose one signed cosine of the path and timestamp in advance for a balanced binary meter, with zero on silence. A lower bound on $V$ is half the absolute mean after errors. For predetermined $J=8$ measure all nine early cumulative counts, including the full horizon. Take simultaneous upper and lower limits, assigning any ambiguous bin to the adverse side. Use upper limits on energy and miss from independent uniform interruptions. To illustrate, reserve 0.01 each for score, counts, miss, energy and calibration. With $N$ independent observations per test, Hoeffding radii are $\sqrt{2\log(200)/N}$ for the score and $\sqrt{\log(1800)/(2N)}$ for the nine counts. With zero misses the one-sided upper limit is $1-0.01^{1/N}$. For a certified excitation range $[0,R]$ the one-sided energy allowance is $R\sqrt{\log(100)/(2N)}$. Without a range or a validated tail bound, finite samples alone cannot certify the energy mean from above.

Reject the specified absorbing model only if the lower score bound divided by two exceeds the conservative right side of (1), including calibration allowances. At $N=10^6$ zero misses still allow about $4.61\times10^{-6}$, far above what is needed in the extrapolated example. The protocol is a feasibility check. The simpler [fixed correlation test](selftimer-check.md) can reject independence with far fewer samples. Ordinary quantum theory permits both correlated and independent devices.
