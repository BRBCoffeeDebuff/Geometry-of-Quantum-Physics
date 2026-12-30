# Testing the reset and the output separately

[Reader](blankprice.md) · [Proof](blankprice-proof.md) · [Literature and protocol](blankprice-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B blankprice.py
OPENBLAS_NUM_THREADS=1 python3 -B blankprice_plot.py
~~~

[Controller data](blankprice-data.csv) · [Time refinement](blankprice-checks.csv) · [Thermal swap](blankprice-thermal.csv). Deterministic, Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8.

Compute the matrix exponential on the whole fixed-energy sector, including unused directions, with a register maximally entangled with an inert reference. The reported fidelity checks that the sink now holds the entangled partner. One through four bits, including the larger held-out blocks, gave unit reset probability and unit fidelity within $10^{-10}$, opposite energy changes and equal control length. Matrix elements are dimensionless with $\hbar=1$ in the solver. The smooth $\pi\sin^2(\pi t)$ pulse on the unit interval was integrated independently with DOP853. Error against the exponential fell from $7.56\,10^{-5}$ through $5.30\,10^{-9}$ to $3.40\,10^{-13}$. A half-length pulse left half of a nonblank population. The literal inverse restored the original input. At thermal gap four the finite swap left 1.799% error and paid 1.9281 thermal units for 0.6031 nats removed.

### Prospective check of the construction

An engineered three-level energy ladder can stand in for each truncated oscillator. Start at detector and store levels $(0,2)$ and compare the deterministic one-step program with the equal zero-or-two program at fixed pulse area. Read both occupations and the reset indicator every trial, keeping unclassified detector events as failures to see one. Verify the levels, input purity and readout independently, test the sink with a separate entangled reference and check energy balance. The leading danger is unwanted coupling between the equal-energy states. Mean power is insufficient. No physical realization has been demonstrated here.

For one predeclared difference, use 256 independent trials per program and a certified absolute bias at most 0.03 per probability of reporting one. Expected ideal difference is one. Under equal underlying one-step rates, a measured difference above $0.06+\sqrt{\log(100)/256}<0.195$ rejects equality at one-sided 1% by Hoeffding for two independent proportions. Use 0.195 rounded up. With the ideal programs the same bounds guarantee over 99% power. Failure constrains this implementation and calibration. Ordinary quantum evolution gives the two distinct predictions with the specified controllers. This test does not search for a deviation from quantum mechanics.
