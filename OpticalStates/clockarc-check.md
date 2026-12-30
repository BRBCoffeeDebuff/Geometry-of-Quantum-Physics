# Enclosing the error at a prescribed mean

[Reader](clockarc.md) · [Proof](clockarc-proof.md) · [Literature and protocol](clockarc-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B clockarc.py
OPENBLAS_NUM_THREADS=1 python3 -B clockarc_plot.py
~~~

[Fixed budget](clockarc-data.csv) · [Curves](clockarc-curve.csv) · [Controls](clockarc-controls.csv)

Keep harmonics $0,\ldots,n-1$ and write $R,c$ for the lowest Ritz value and its normalized coefficients. The same shift interlacing gives a gap at least one inside the truncation. Let $Q$ project onto harmonics $\ge n$. The tail norm obeys
$$
\|Q W c\|\le q=\frac1\pi\sum_{j<n}|c_j|\sqrt{\frac1{n-j}+\frac1{(n-j)^2}}
$$
by the triangle inequality and an integral test on Fourier coefficients. Coupling of the entire low block to the high one has norm at most $t/2$ since $W-I/2$ has norm $1/2$.

Decompose a trial unit vector into ground coefficient $a$, low orthogonal component of norm $u$, and high component of norm $v$. Subtract $R$ from its energy. The result is at least
$$
u^2+(n-R)v^2-tuv-2tq |a|v\ \ge\ -\frac{t^2q^2}{n-R-t^2/4}
$$
when the denominator is positive, by completing squares. Use this correction to lower bound $\lambda$ and then (1). The finite trial gives the upper bound. At mean 0.5 the root solve aims $10^{-10}$ below budget, with penalty tolerance $10^{-12}$. Phase integration uses independent Gauss–Legendre quadrature with $2n+32$ nodes. The eigenvalue gap, matrix shift and penalty identity are also checked. No seed.

At 512 harmonics, rounding outwards, the bounds for two, three and seven candidates are respectively 0.1044478–0.1044527, 0.2441191–0.2441229, and 0.5404071–0.5404120. Each width is below $10^{-4}$. The tail estimate is analytic. The finite linear algebra is ordinary double precision, without directed rounding. The curve uses the displayed mean of each trial. The primary binary result improves on the [51O](clockrate-check.md) lower estimate 0.02223. Early disclosure achieves zero at this budget for two. The ideal two-sided curve is bounded above by the same trials and has a lower-cost perfect endpoint than any one-sided realization. An experimental comparison still needs control of the spectrum, timing, hidden reference and all lost records.
