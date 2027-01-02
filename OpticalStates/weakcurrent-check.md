# 58R · Exact recursions, a limit and a proposed test

[Reader](weakcurrent.md) · [Proof](weakcurrent-proof.md) · [Literature and protocol](weakcurrent-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B weakcurrent.py
OPENBLAS_NUM_THREADS=1 python3 -B weakcurrent_plot.py
~~~

[39 comparisons](weakcurrent-data.csv) · [Code](weakcurrent.py) · [Plot](weakcurrent_plot.py)

The fair-walk recursion is checked through 128 changes by propagating the two unnormalized endpoint likelihood distributions and summing absolute posterior increments directly. Largest discrepancy below $1.6\times10^{-14}$, tolerance $10^{-8}$. The final-only control recomputes the extra movement for the one-jump strategy and verifies the restored contrast at this cutoff. At 64 changes and $\lambda=1$ its extra movement averages 0.1152. Empty cells indicate a check outside its computed range.

Gauss–Legendre integration in time with 128 points and normal quadrature at orders 1,024 and 2,048 agree between normal orders to $10^{-8}$. At $\lambda=1$ the limiting scaled cost is about 0.353604. With 4,096 changes it is 0.353616. The finite-duration discrepancy is separate from numerical roundoff. Additional strengths 0.25 and 2 test the same scaling. All entries are calculated expectations.

### What a lab would need

Preselect $n=64$, $\lambda=1$, $c=0.175405$ rounded. This gives $R=0.030767$, $V=0.63707$. Take 1,000,000 independent full launches and 20,000 independent launches per phase at uniformly randomized indices. The score per full launch is the average of 64 sign products in $[-1,1]$. At one-sided error 0.0025 subtract $\sqrt{2\log(400)/10^6}<0.00347$ from its average. For the phase difference subtract $2\sqrt{\log(800)/40000}<0.02586$ for another 0.0025 by a union bound. Never resample adjacent pairs as independent.

As a design target allow 0.001 further in correlation and 0.01 in contrast for calibration. Include the effect of slope uncertainty by minimizing the bound over its calibrated range or conservatively charging its effect in these budgets. At central expectations and nominal slope the certified minimum remains about 1.21 units. Reject a prespecified controller with mean movement at most one unit if the resulting lower bound exceeds one. Require independent joint calibration failure at most 0.005, including the declared current ceiling. Assign failures and missing records adversarially. Check load, phase and histories with independent injections, varying the switch time and meter reset. An unbounded leak of history or advance switch timing defeats the test. These are sensitivity requirements, without evidence that such a device is available.
