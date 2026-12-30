# A matrix calculation and a change to just two effects

[Reader](anglebins.md) · [Proof](anglebins-proof.md) · [Literature and protocol](anglebins-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B anglebins.py
OPENBLAS_NUM_THREADS=1 python3 -B anglebins_plot.py
~~~

[Fixed-budget bounds](anglebins-data.csv) · [Changed instruments](anglebins-receiver.csv) · [Energy scan](anglebins-curve.csv)

For the binned problem use $n$ nonnegative orders. At the penalty yielding mean just below budget, let $R$ be the first Ritz value and $W$ the finite compression of the trapezoid cost. The omitted block is bounded below by $n$. Its squared coupling divided by $t^2$ is bounded as a matrix by $W-W^2$, since the full multiplication operator is a positive contraction. The Schur complement at the unknown ground value at most $R<n$ therefore gives the lower eigenvalue estimate from
$$
N_n+tW-\frac{t^2}{n-R}(W-W^2).
$$
Use the supporting line and the trial error as bounds. For two candidates and three outcomes at mean one half, $n=256$ gives 0.17036 to 0.17226 to the precision shown (the lower estimate before rounding is 0.17035858). The upper estimate moves by less than $2\times10^{-10}$ from 128 orders. These are floating-point calculations with an analytic truncation allowance. The direct trial uses only orders zero through $k-1$ and a $k$-point Fourier readout, adjusting the input for this constraint. It achieves 0.11015160, with no claim of global optimality.

At 128 orders use the same binned input and hold the list decoder fixed. Independent integration of the angular trapezoid agrees with the matrix score within $10^{-8}$. Changing two bin boundaries increases binary error to 0.17905. Instead improve the two corresponding measurement effects. With $C=M_0+M_1$, assign the positive spectral part of $C^{1/2}(A_0-A_1)C^{1/2}$ to decision zero inside these square roots, assigning the remainder to one. Positivity and the sum are preserved. The new error is 0.15159. This is a direct test of the off-diagonal argument. The three-candidate four-output comparison also improves. All integrations are deterministic.

The zero-energy state is constant. For small mean, a two-level equal-reference phase readout using only the binary sign of a fixed sum/difference interference gives error $1/2-2\sqrt{B(1-B)}/\pi$. The direct advantage at arbitrarily small positive energy follows independently from stationarity.
