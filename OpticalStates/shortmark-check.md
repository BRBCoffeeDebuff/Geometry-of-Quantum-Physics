# Count errors and an independent sensitivity limit

[Reader](shortmark.md) · [Proof](shortmark-proof.md) · [Literature and protocol](shortmark-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B shortmark.py
OPENBLAS_NUM_THREADS=1 python3 -B shortmark_plot.py
~~~

[230 rows](shortmark-data.csv) · [Simulation](shortmark.py) · [Figure code](shortmark_plot.py)

In 189 rotations the ordinary two-level prediction is $p_i=\sin^2(s\pi X_i/2)$ for independent flags. Compare $(\sum p_i-1)^2+\sum p_i(1-p_i)$ with direct enumeration of all eight patterns. For 80%, 10%, 10% at $s=1$ the result is 0.1362853452. Eight steeper controls with adjusted origin give zero error to tolerance. The horizontal axis on the right is the weight $v$ before the leftover $1-v$ is shared equally. The figure's quarter-turn refers to the ray angle.

For 24 further cases compute joint probabilities with four memory qubits and all triples. The diagonal control reads a shared classical bit. Complex states and local projectors use NumPy generators with seeds 55005 through 55008. Check normalization, the two-mark reflection inequality and the aggregate bound. Nine continuum rows integrate uniform triangle fractions by tensor Gauss–Legendre rules of orders 6, 12 and 24 with Jacobian $2(1-u)$ on the unit square. Require $Q=1/2$ and agreement of errors at 12 and 24 to $10^{-9}$. The same absolute tolerance applies to finite identities and violations. Rows and integration nodes carry no sampling error bars.

## An instrument test

Choose a hidden triple of four on each independent launch. Record all flags, including empty and multiple reports. Characterize the generator per unit delivered action separately, including the action standard, maximum coupling, other accessible degrees of freedom and uncertainty. A few endpoint readings cannot upper-bound an arbitrary intervening speed. Test on held-out divisions with a second calibrated action meter or a programmable preparation. The theorem assumes fixed total, local isolation, independent readiness and invariant site marginals. Drain to an unobserved channel, a setting leak or sensitivity in a second field can spoil the inference.

For one prespecified test, zero failures in 100,000 independent identically distributed launches gives a one-sided 99% upper limit $1-.01^{1/100000}$ on $\Pr(N\ne1)$. Multiply by four to bound $\epsilon$. With a certified $s\le1$ and $m=4$, this requires $Q\ge0.95237$ to displayed precision. The mean largest share is at least $Q$ because $\sum X_i^2\le\max X_i$. This finite-error test bounds concentration. It still leaves the alignment of lamp and amount to check. For other counts use an exact upper binomial limit. Insert upper speed and error limits, and reject the joint model if an independent upper limit on $Q$ lies below the required floor. Budget the desired family error over calibration, counts, action measurements and variants. The quoted 99% applies to counts alone under fixed calibrations.

Ordinary quantum evolution with local projectors on the same marks gives exactly the probabilities used here. An ordinary threshold supplied with the precise scalar can ignore the sensitivity limit. The test challenges that particular account of the available information. No experimental data enter.
