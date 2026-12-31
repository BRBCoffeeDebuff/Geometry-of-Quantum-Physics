# A numerical upper bound independent of the angular maximization

[Reader](pulsebits.md) · [Proof](pulsebits-proof.md) · [Literature and protocol](pulsebits-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pulsebits.py
OPENBLAS_NUM_THREADS=1 python3 -B pulsebits_plot.py
~~~

[Rates](pulsebits-data.csv) · [Cutoffs and dual check](pulsebits-checks.csv) · [Crossover](pulsebits-summary.csv)

Build all four coherent vectors recursively at photon-number cutoffs 16, 32, 64 and 96. The Fourier components of the actual truncated vectors determine their four-dimensional span. For the constructed measurement $M_l$ form the unnormalized payoff operators $A_l=(\rho_l+\rho_{l+1})/4$ and $Y=\sum_l A_lM_l$. If $Y$ is Hermitian and $Y-A_l$ positive for all $l$, every measurement scores at most $\operatorname{tr}Y$, attained by the candidate. Check both conditions directly, along with completeness and positivity.

At twelve positive intensities from 0.001 to 12, including the crossover, the last two cutoffs pass within $10^{-9}$. Truncation mass and optimality residuals are reported separately. The ordinary square-root receiver optimized for identifying the symbol, interpreting its output as the start of a successful pair, loses up to about 9.8 percentage points on these examples. The plotted maximum penalty for a late question is a grid estimate. The analytic crossover does not depend on the grid. These are calculated probabilities with ideal measurements. No optical receiver was run.
