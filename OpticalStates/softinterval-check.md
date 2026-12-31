# Endpoint checks and experimental meaning

[Reader](softinterval.md) · [Proof](softinterval-proof.md) · [Literature and protocol](softinterval-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B softinterval.py
OPENBLAS_NUM_THREADS=1 python3 -B softinterval_plot.py
~~~

[351 rows](softinterval-data.csv) · [Code](softinterval.py) · [Plot](softinterval_plot.py) · [Protocol](softinterval-protocol.md)

* 97 background probabilities and three efficiencies. The bound uses adaptive quadrature in log offset. The construction integrates the analytic score in three ranges and independently estimates the logarithmic derivative of its density in signed length coordinates with 32 Gauss nodes per unit of the transformed variable. The two energy calculations agree to $10^{-7}$ relative. Density normalization is checked to $10^{-9}$. These are numerical checks of the formulas.
* For four fixed backgrounds separately shrink the dimensionless separation from $\sqrt c$ to $\sqrt c/1024$. Integrate the two shifted square roots directly and compare the resulting cost with the derivative formula. In the last step the relative discrepancy is below $8\times10^{-6}$. The proof controls the asymptotic. No fit to the plotted slope enters.
* At backgrounds .01 and .06, sample 200,000 pairs per efficiency and background, seed 55707. Keep crossings as failures of the quiet condition. All 36 coverage fractions agree to six binomial standard errors with independent density integrals. Reusing each draw across settings correlates the estimates. The density integrals agree with the quantum rates to $10^{-9}$ relative. In coverage rows the other column gives the crossed fraction.
* **Experiment.** The reader and the conventional model predict identical probabilities for every setting. A finite collection of clicks can bound the separation required by any common record using the [finite polygon test](nearzeros-check.md). No sample of that binary record alone distinguishes two exact realizations of the law. To locate a known piece of the background, inject and log forced clicks after a separately recorded raw gate. Keep raw, forced and combined flags including every silent trial. This calibrates only that injection. An assumed remaining floor on every unobserved record is an additional premise. No new experimental exclusion is claimed.
