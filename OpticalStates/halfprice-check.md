# A rational bracket and an independent grid

[Reader](halfprice.md) · [Proof](halfprice-proof.md) · [Literature and protocol](halfprice-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B halfprice.py
OPENBLAS_NUM_THREADS=1 python3 -B halfprice_plot.py
~~~

[Enclosures](halfprice-data.csv) · [Integer trials](halfprice-trial.csv) · [Circle grids](halfprice-grid.csv) · [Profiles](halfprice-shape.csv)

The certificate gives
$$0.657942328098\le B_*\le0.657942328262.$$
Floating-point diagonalization only suggests integer sine coefficients $b$. The function proof in [halfprice.py](halfprice.py) uses those integers and exact fractions, with upper and lower rational bounds for two constants. To check a stored trial independently pass its integer column, in increasing frequency, to proof with the matching cut. For the last row this is 16 odd sine coefficients and cut 63. It is a finite expansion **on the strip**, with infinitely many angular orders on the original circle.

### Spectral certificate

In the [strip notation](halfprice-proof.md) let $N=b^TDb$, $y=Wb$, $g=D^{1/2}b/\sqrt N$, $\mu=b^Ty/N>1$. For residual $\rho^2=\|Kg-\mu g\|^2$ and top eigenvalue $\Lambda$,
$$\mu\le\Lambda\le\mu+\frac{\rho^2}{\mu-1}.$$
Indeed $(\Lambda-K)(K-1)$ is nonpositive on the spectrum including the top, since every other eigenvalue is at most one. Taking expectation in $g$ gives the inequality. Invert both bounds to enclose $B_*$. For cutoff $M$ Parseval gives
$$\rho^2\le\frac{1}{N}\left[\sum_{j\le M}\frac{y_j^2}{j}
+\frac{\|Wb\|^2-\sum_{j\le M}y_j^2}{M+1}\right]-\mu^2.$$
Even coefficients vanish by reflection. This controls the entire omitted infinite tail.

### Integral arithmetic

Write $\sum b_j\sin(js)=\sin s\,P(\cos s)$ with integer Chebyshev polynomials $U_{j-1}$ of the second kind. Substitution gives
$$y_j=\frac4\pi\int_{-1}^1\frac{(1-x^2)P(x)U_{j-1}(x)}{1+x^2}\,dx.$$
Moments of $x^{2l}/(1+x^2)$ start at $\pi/2$ and obey $m_l=2/(2l-1)-m_{l-1}$. Hence each $y_j$ is affine in $1/\pi$. For $\|Wb\|^2$ integrate $8(1-x^2)^2P(x)^2/(1+x^2)^2$ with $x=\cos s$ and measure $ds/\pi$. The first moments for denominators $1+x^2$ and $(1+x^2)^2$ are $1/\sqrt2$ and $3/(4\sqrt2)$ by tangent substitution. Higher moments follow from $x^2=(1+x^2)-1$ and $\mathbb E x^{2l}=\binom{2l}{l}/4^l$. The resulting norm is affine in $1/\sqrt2$.

The script brackets $\pi=16\arctan(1/5)-4\arctan(1/239)$ with consecutive alternating sums and $1/\sqrt2$ by integer square root at 125 decimal places. It evaluates affine endpoints, rounds squares outward, and checks the final 12-decimal endpoints as fractions. The table's residual and trial-cost columns are descriptive floating-point values.

### Independent check

Map the actual trial back to the phase circle and evaluate its Fourier energy on uniform grids without using the strip moments. At 524,288 points the cost is .65794458, differing from the trial by $2.26\times10^{-6}$ or less. The square-root behavior near the arc endpoints slows convergence. The grid is a check, not the source of the enclosure. The trial has strictly smaller cost than the [clipped cosine](halfwave.md), while both vanish on the wrong half of the circle.
