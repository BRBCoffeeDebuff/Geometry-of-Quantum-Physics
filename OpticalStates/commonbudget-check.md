# Checks of the uniform budget and an observable implication

[Reader](commonbudget.md) · [Proof](commonbudget-proof.md) · [Literature and protocol](commonbudget-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B commonbudget.py
OPENBLAS_NUM_THREADS=1 python3 -B commonbudget_plot.py
~~~

[Exact integer checks](commonbudget-data.csv) recursively branch each highest weight by interlacing, counting total and nonnegative patterns separately. This agrees with the independent tensor calculation on 100 cases through dimension 23,075,766, including $m=7,n=11$. The plot shows the Haar probability of some negative **untwisted** order, a diagnostic of a wrong orbit. [Tilted mixers and offsets](commonbudget-shifts.csv) compare direct sums over output pairs with the double-and-split formula to $10^{-9}$. A common shift .0001 changes all exact order values. [Hidden factors](commonbudget-hidden.csv) add a balanced forward and conjugate pair in the other paths. Turning those paths can raise cost by one even when their initial orders were both zero.

## A way the near-minimum premise could fail

Take $m=3,n=2,\epsilon=.001$. The proof bounds $\delta$ by .008 and $\mathbb E|F|$ by .001. Restrict to the first two paths. On the ordinary component the relative spin is one and their common order is $2+2F$. Thus weight outside the [52U target](darkclock-proof.md) is at most $.008+.001/.05=.028$. More directly, the common dark probability at $0\le s\le2\pi$ satisfies
$$P_{\rm dark}\le \delta+2\pi\mathbb E|F|,$$
since $\sin^2(sF)\le |sF|$. Wrong sectors are bounded by one. A common phase sweep can thus challenge the cost postulate given the assumed input and couplings.

[Illustrative sensitivity](commonbudget-test.csv) uses the same 3,000 common launches and .0005 absolute bias as 52U, with the opposite direction of rejection. At least **59 dark** would reject this specified small excess at conditional size below .0195. Power at an actual registered rate of .03 exceeds .9998. Assign missed bits to bright against rejection or include all loss in the calibrated bias. This is a derived future comparison, not part of the earlier joint rule. Freeze the excess, direction and calibration before collecting data. It cannot verify an upper bound on all untested costs. No finite setting list excludes arbitrarily rare large charges.
