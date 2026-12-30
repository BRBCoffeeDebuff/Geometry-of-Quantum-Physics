# Checking the fraction independently

[Reader](qubitshare.md) · [Proof](qubitshare-proof.md) · [Protocol](qubitshare-protocol.md)

From OpticalStates in the [pinned environment](README.md#replay) run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B qubitshare.py
OPENBLAS_NUM_THREADS=1 python3 -B qubitshare_plot.py
~~~

* [68 cases](qubitshare-data.csv), including 25 held-out pairs from seed 5001, test the explicit decoder and a separate linear program. The optimizer chooses nonnegative weights for arbitrary pairs of hypothetical classical answers and positive residual effects for each setting separately. It is free to vary the total classical effect with the input. All positive atoms use 24 equally spaced unit directions, including the directions and bisectors. This gives a restricted feasible construction. The analytic upper bound on classical mass is independent of the grid. Maximum cost discrepancy was below $4.4\cdot10^{-12}$.
* Repeating the same setting gives zero cost. Budgeting only 90% of the required positive fraction violates the witness. [Kraus check](qubitshare-kraus.csv) uses direct projections through the original channel, splitting scalar records and retaining a blank for incomplete launches. Errors were below $9\cdot10^{-17}$ with absolute tolerance $10^{-10}$. Two tables and one figure reproduced byte for byte.
* The [49U test](sixrays-check.md) also gives a lower confidence bound on the average fraction under its preparation controls. With $N$ independent launches, score range four and systematic allowance $\epsilon$, use the positive part of $(\bar S-\epsilon-4\sqrt{\log(1/\alpha)/(2N)})/d-1$ at one-sided error $\alpha$, with $d=1-\cos15^\circ$. For example, a .005 score uncertainty alone costs about .147 in the inferred fraction. There is no statistical test distinguishing the attaining implementation from the original quantum device by these signs alone. No lab data were taken.
