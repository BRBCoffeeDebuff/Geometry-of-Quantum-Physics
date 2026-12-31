# Spectral estimates and direct probability checks

[Reader](softprice.md) · [Proof](softprice-proof.md) · [Literature and protocol](softprice-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B softprice.py
OPENBLAS_NUM_THREADS=1 python3 -B softprice_plot.py
~~~

[Curve](softprice-data.csv) · [Three cutoffs](softprice-checks.csv) · [Counted clock](softprice-clock.csv)

Use the even cosine basis including the constant and frequencies through $N$. The wrong-half matrix $W_N$ comes from integrating the products. At the lowest trial eigenvalue $\lambda_N$ of $H_N=D_N+tW_N$, record its actual frequency cost $B_N$ and error $e_N$. These are attainable for this finite wave. Independent quadrature on the wrong semicircle agrees within $2.4\times10^{-15}$ for the preselected 36 cases. The charged one-photon check directly integrates a different three-coefficient phase density. At 4,000 points its error .04984180 agrees with .04984184 to $5\times10^{-8}$.

For the omitted even harmonics, the operator is bounded below by $N+1$ on the complement. The full ground eigenvalue is no larger than $\lambda_N<1$ and has a nonzero retained component. Eliminating the omitted coordinates by the Schur complement gives a lower bound by the smallest eigenvalue of
$$H_N-\frac{t^2}{N+1-\lambda_N}(W_N-W_N^2).$$
Here $W^2=W$ and even functions stay even. If that lower estimate is $l_N$, the true optimum at the **actual** trial budget lies in $[\max(0,(l_N-B_N)/t),e_N]$. This controls truncation in exact arithmetic. The tables use double precision and do not certify roundoff, unlike the [rational endpoint](halfprice-check.md).

For 12 penalties from .02 through 64, cutoffs 32, 96 and 256 refine the bounds. At 256 the largest width is below .00000254, inside the target .001. At $t=2$ the budget is .283916, error between .0748396 and .0748414. At $t=64$ the finite wave has cost .629439 and error .0002033. The high-penalty behavior agrees with the separate endpoint bound. The leading small-budget estimate works at $t=.02$ and fails badly at $t=4$. All numbers are predictions without sampling noise. Different reference budgets are deliberately shown side by side.
