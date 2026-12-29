# 38Q · Numerical challenges to the clock bound

[Reader](spacing.md) · [Theorem](spacing-proof.md) · [Experiment](spacing-test.md) · [Search](spacing-protocol.md)

Use the [pinned environment](README.md#replay). From the repository root run

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/spacing.py
python3 -B OpticalStates/spacing_plot.py
~~~

[Code](spacing.py) and [plot](spacing_plot.py) are deterministic. No random seed or laboratory samples enter. The numerical target is $10^{-9}$ absolute for resolved identities. Input cutoffs and quadrature orders have separate meanings.

## Independent checks

* [Sums](spacing-sums.csv) enumerate combinations of at most 5 through 80 contributions. Rational cases use integer labels in half units. Irrational sums use the pair of integer counts to avoid merging close real values. At 80 copies the three lower bounds on span are 6.1474, 12.0878 and 123.2495 for the pairs $(1,2),(1,1.5),(1,\sqrt2)$. The proof addresses all copies.
* [Clock grid](spacing-grid.csv) compares the uniform return amplitude with Legendre integration, then a separate finite clock in a Fourier-rotated basis by direct matrix exponentiation. For 128 settings the exponential agrees with the discrete phase sum within $3\times10^{-14}$. The discrepancy of that finite sum from a continuous interval is still about $7.44\times10^{-5}$ at the worst check point. At an input equal to the number of settings the finite clock returns to ready. More settings move the error to higher inputs. The [response traces](spacing-curve.csv) use 13 settings.
* [Unbounded control](spacing-control.csv) compares the characteristic function of the fourth power of sinc to direct integration out to 5,000. Past this limit the absolute omitted mass is at most $1/[\pi(5000a)^3]$ for $a=1/4$. An initial single oscillatory quadrature reported roundoff and missed the zero at one by $1.20\times10^{-9}$. Composite Legendre rules with cell lengths 8, 4, 2 and orders 8, 16, 32 restore agreement within the tail allowance at order 32. The held-out value 1.5 produces 4.50% blanks for one uniform turn and zero for two. Input 2 gives zero for both.

## Can an adversarial pointer beat the finite bound?

The [optimization](spacing-data.csv) allows any probability law on an interval of length $2\pi$. Centering changes only phase and then reflecting and averaging can only decrease each squared modulus. A symmetric law is thus sufficient. For input values $q_i$ and probabilities $p_i$ let $A_i(t)=\sqrt{p_i}\cos(q_i t)$ on $0\le t\le\pi$. The objective is the squared norm of a point in the convex hull of $A(t)$.

On the grid minimize $\|Aw\|^2+(\sum w_i-1)^2$ for $w\ge0$, then normalize the weights to sum to one. For each direction in the simplex with squared response $d$, the optimal multiplier is $1/(1+d)$ and the minimized objective is $d/(1+d)$. Hence the procedure minimizes $d$ itself on the grid. Any normalized feasible vector gives an upper bound, regardless of optimization precision.

For its output $y$ the exact continuum minimum is at least $2\min_t y\cdot A(t)-\|y\|^2$, by nonnegativity of the squared distance from $y$. Grid interpolation can underestimate the loss from restricting the minimum. Subtract $(h^2/4)\sum_i |y_i|\sqrt{p_i}q_i^2$ from the gridded lower bound for mesh $h$, by the second derivative interpolation error on each cell. This controls mesh bias without assuming the optimum lies on the grid.

For the 13-input design with 4,096 cells the numerical bounds are about 0.00617377 and 0.00617384. The uniform law gives 0.01798835. The [optimized example](spacing-fit.csv) splits each mass equally between the two signs of its angle. [Probabilities by input](spacing-weights.csv) use internal precision. The held-out ratio 1.5 uses its own diagnostic weights. Floating-point bounds are not outward rounded. The [decision](spacing-test.csv) uses the independent analytic floor.

## Status

A conditional converse and a counterexample survive. The clock's span, additive coupling across copies, pointer state and ready projection are additional premises. Conventional coherent control supplies the same calculation. What remains physically unclear is the price of representing an entire uniform turn by a real position on a clock with inertia. Test the intermediate evolution as well as the final overlap.
