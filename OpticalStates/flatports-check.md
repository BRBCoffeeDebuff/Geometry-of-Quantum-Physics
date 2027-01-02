# Calibrated rows, missing rows and a new port

[Reader](flatports.md) · [Proof](flatports-proof.md) · [Literature and protocol](flatports-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B flatports.py
OPENBLAS_NUM_THREADS=1 python3 -B flatports_plot.py
~~~

[Code](flatports.py) · [Plot](flatports_plot.py) · [103 cases](flatports-data.csv)

Seed 55521. The script propagates the two real quadratures separately through each port at three angles, then compares the fitted power variation against the two complex components. It enumerates partitions of the proposed normalized masks and singular values for two bases, evaluates a finite fourth-moment average and uses additional complex ports. Tolerance $10^{-8}$. The Hadamard example fixes the held-out port in advance. Other rows use the analytic extremizing port to test the bound, without treating it as fresh experimental evidence.

The Hadamard failure gives calibration amplitude zero and held-out amplitude 0.5. At perturbation parameter $10^{-6}$ the largest observed calibration amplitude is about $2.07\times10^{-6}$. In the seven-path Vandermonde test, restoring the last mask breaks exact ambiguity but the exposed amplitude is just $5.66\times10^{-7}$. The ideal and mixed-orientation controls cover two to seven arms. No random draw estimates a population rate.

## Predeclared four-path experiment

Program the real masks on the calibrated pairs and repeat the same proposed circle at angles $0,2\pi/3,4\pi/3$. Check total input and independently calibrate the equality of the two actual transfer matrices. Use the twelve-mask fourth-moment design and **one** held-out complex port chosen before data collection. Count every launch. Conventional optics gives power, or the corresponding probabilities for an ideal single excitation and specified projection. This tests an engineered operation.

For independent binary trials at 50,000 launches per angle per port, Hoeffding and a union bound over 39 means give simultaneous error $\epsilon=\sqrt{\log(78/0.01)/100000}<0.00947$ with 99% coverage. Each amplitude changes by at most $4\epsilon/3$ because the three cube roots of unity sum to zero and the maximum signed sum has modulus two. Reject the stated controlled-circle description if the held-out lower amplitude exceeds $\sqrt{6 E_a(\hat r_a+4\epsilon/3)^2}$. Subtract $4\epsilon/3$ from the held-out estimate to form its lower limit. Propagate calibration uncertainty and missing launches against exclusion. Reserve error budget for extra comparisons. A common turn predicts no variations at all and the failed Hadamard control predicts a half-unit amplitude. Independent power-meter uncertainties can replace the binomial model. Leading risks are unequal gain on the two quadratures, drift and unaccounted leakage. No laboratory results are included.
