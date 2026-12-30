# Checking the cost of a coherent ruler

[Explanation](foldedruler.md) · [Proof](foldedruler-proof.md) · [Protocol](foldedruler-protocol.md)

Run `python3 -B foldedruler.py` and `python3 -B foldedruler_plot.py` in this directory with Python 3.12.14 and the [pinned dependencies](README.md#replay). [Program](foldedruler.py), [plot](foldedruler_plot.py), [box reference](wavecall.py). Six deterministic tables and the figure reproduced byte for byte.

## Lower and upper comparisons

Choose a trial mean-zero periodic potential $V(p)=\sum_{j=1}^m a_j\cos(jdp)$. Use analytic oscillator matrix elements of each cosine by generalized Laguerre polynomials. Optimize the lowest compressed eigenvalue numerically over coefficients. [Primary coefficients](foldedruler-dual.csv). A compressed eigenvalue alone need not give a lower bound.

Let $P$ project onto the first $N$ Hermite modes and $A=P(\mathcal H+V)P$ on that space. The complementary diagonal block is bounded below by $\beta=2N+1-\sum |a_j|$. Compute $D=PV^2P-(PVP)^2$ by multiplying the Fourier series **before** truncation. For $z<\beta$ the Schur complement gives a valid lower bound $z$ if

$$
A-z-D/(\beta-z)\ \ge 0.
$$

This accounts for the omitted oscillator states. Solve the small eigenvalue root for each trial. Every potential gives a bound in exact arithmetic even if optimization is imperfect. For an upper estimate, use the low eigenvector as a trial momentum wave, taper smoothly and divide by the square root of its folded density times the period. Differentiate this quotient, integrate the resulting kinetic and quadratic terms separately, and repeat from the vacuum for the ordinary folded competitor. The central fold must be nonvanishing. The code checks sampled positivity. No interval enclosure of interpolation or roundoff is claimed.

* [Convergence](foldedruler-grid.csv) varies $(N,m)$ from $(32,3)$ to $(112,8)$ and samples per period from 32 to 512. At step two, the lower and upper estimates start .0000011 apart and agree to better than $10^{-9}$ on the last mesh. The largest final difference across all five spacings is .00000142 at step one. [Summary](foldedruler-data.csv). Treat the costs as numerical estimates. The strict advantage is proved analytically.
* [Overlap control](foldedruler-overlap.csv) integrates $|u(p)|^2 e^{iqp}$ on the grid. First ten nonzero integer steps give squared returns below $10^{-20}$. This is a consistency check because folding is built into the construction. A 5% spacing mismatch gives .001071. [Position wave](foldedruler-wave.csv) uses a direct inverse cosine transform. Only the central portion is plotted.

## Blind control at spacing two

Choose the prepared ruler or vacuum and match a return projector to that preparation. Send an independent fair shift of zero or two and declare zero on return. The ideal ruler makes no mistakes. For vacuum this particular receiver has error $e^{-2}/2=.06767$. The optimum binary vacuum receiver would instead have error .03506. Here the target compares the specified return tests. This is a procedure check, with different input energies.

Independently calibrate the shift, mode, phase, loss, seed and return projector by known preparations, including false returns, missed records and reset. Score all starts. If total absolute error bias is bounded by .002, [three or more errors in 125](foldedruler-test.csv) reject the matched ruler model against this vacuum procedure, fewer reject the latter. Worst binomial errors .00212 and .00987. This compares idealized implementation choices. No finite data prove perfect cancellation. No physical run or new fundamental prediction.
