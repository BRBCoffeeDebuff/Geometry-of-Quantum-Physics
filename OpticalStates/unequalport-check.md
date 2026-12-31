# 59H · Biased probes and dark paths

[Reader](unequalport.md) · [Proof](unequalport-proof.md) · [Literature and protocol](unequalport-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B unequalport.py
OPENBLAS_NUM_THREADS=1 python3 -B unequalport_plot.py
~~~

[610 comparisons](unequalport-data.csv) · [Implementation](unequalport.py) · [Figure](unequalport_plot.py)

The program computes the full conditional-amplitude update and inverts each split with a Householder reflection. A separate sum over pairs checks the joint unused-port probability. Column normalization, common overlap, posterior means and geometric identity agree within $7\times10^{-16}$ at tolerance $10^{-9}$. Path reversal was checked independently. At perturbation $10^{-7}$ the example gives $S_p/t=0.08700002$ and $W_0/t^2=0.88888859$. The slope check uses tolerance $2\times10^{-6}$ for finite perturbations. Includes equal illumination, a path of share 0.0001, reversed dominance, three overlap levels, and four- and eight-path controls with $p_i$ proportional to the one-based index. For those last controls the table lists the first three shares. Results are deterministic. Very small savings are differences of quantities of order one, so further shrinking the perturbation in double precision would lose relative accuracy.

### A feasible scale for a test

Use the larger perturbation 0.1 at $C=1/2$ and the specified 20/75/5 preparation. The calibrated model predicts saving 0.009765, pilot 0.006445 and matched leak 0.001394. A direct test of the proposed extension $S_p\le2W_0/3$ has margin about 0.00547. Estimate $Q$ from calibrated report posteriors on the biased input, and $W_0$ from actual randomized switching on equal inputs. Verify a single instrument and the overlap with independent definite-path and interference scans. With 4 million independent launches in each arm of the comparison and ranges 2 and 1, the sum of the one-sided Hoeffding errors after the factor $2/3$ is below 0.00182 at total risk 5% by a union bound. Allow at most 0.002 extra absolute uncertainty in the difference including losses, posteriors and overlap. Reject that linear extension if the estimated excess exceeds 0.00382. This large number is a conservative planning estimate for one setting. The counterexample itself is algebraic. These effects all occur in ordinary quantum theory.
