# Independent sector checks and finite arithmetic

[Reader](paidref.md) · [Proof](paidref-proof.md) · [Literature and protocol](paidref-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B paidref.py
OPENBLAS_NUM_THREADS=1 python3 -B paidref_plot.py
~~~

[Signal and reference grid](paidref-data.csv) · [Number sectors](paidref-sectors.csv) · [Equal budgets](paidref-equal.csv)

Construct the three-mode amplitudes directly with factorials, grouping occupations by the phase label. Evaluate the binary trace norm, the actual four-effect payoff, its Hermiticity condition and the smallest slack of each dual constraint. This tests both the characteristic formula and the candidate measurement. In 275 cases with counts 0 to 10, signed fractions from −1 to 1 and signal fractions from 0 to 1 the largest defect was below $5\times10^{-16}$ at tolerance $10^{-8}$. Vacuum and degenerate spans are included.

Each Poisson sum assigns chance to omitted mass. The coarse and fine targets are $10^{-7}$ and $10^{-14}$. The first implementation trusted the inverse survival quantile and missed a tail target in the equal-budget scan. It now checks the actual survival function and increments the cutoff if needed. Truncation estimates do not bound floating-point subtraction. At $n=1,L=1000,h=1$ the computed gap and one-photon bound both round to zero. The proof gives a strictly positive gap.

At $n=L=1,h=1$ the exact loss is $e^{-2}(1-1/\sqrt2)=.039639$ against the early .932332. With an ideal external reference both timings score .995400. Exact equality in the external limit is a poor indicator of equality in a finite apparatus. These are optimal theoretical scores. Sector measurements can be challenging to realize.
