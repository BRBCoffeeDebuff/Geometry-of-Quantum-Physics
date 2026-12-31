# 59I · Hidden phases, mixed states and a finite optimization

[Reader](mixedport.md) · [Proof](mixedport-proof.md) · [Literature and protocol](mixedport-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B mixedport.py
OPENBLAS_NUM_THREADS=1 python3 -B mixedport_plot.py
~~~

[612 constrained problems](mixedport-data.csv) · [2,752 state checks](mixedport-states.csv) · [Code](mixedport.py) · [Figure](mixedport_plot.py)

The script recombines full and partial paths with separate orthogonal matrices and checks the projection identities, centered diagonal bound, positivity, trace and lower guarantee. Signed and positive one-against-all vectors are joined by complex inputs of three ranks, Fourier modes and mixtures concealing the labels. The largest diagnostic error is below $8\times10^{-16}$ and the most negative slack is smaller in magnitude than $4\times10^{-16}$. No random draws. The finite program uses arbitrary mixtures of this catalogue at fixed $D$ with a ceiling on $W$. Permutation averaging makes the diagonal uniform without changing these scalars.

The signed operator implementation is checked separately wherever its probability lies in $[0,1]$. The finite program and formula agree to $10^{-9}$ there. At five and eight arms with zero mean interference, 10 and 25 sampled allowances respectively are beyond this construction. The largest eight-path price gap is about 0.0260. Those rows are retained, including the zero-price endpoint met by a different state. The catalogue is a restricted search. It cannot certify that an apparent gap is strictly positive.

### Reading a small leak

For three paths, $C=1/2$ and $W=0.01$, a signed meter with $t=0.94$ is active on 39.77% of launches. It predicts $D=1/3$ and $Q=0.234291$. The aligned-wave condition would require at least 0.326667. These numbers refer to the registered shares. Independently calibrate the conditional diagonal with path measurements, verify phase settings and measure all exits. On randomized runs estimate $D$ by full recombination, $W$ by report-selected partial recombination and $Q$ from the calibrated squared share displacement. Keep a full-range allowance for missing data.

For one prespecified challenge to the **aligned** class, use 10,000 independent trials per statistic. With ranges 1, 1 and $2/3$ respectively, three one-sided Hoeffding errors at total risk 5% contribute below 0.0335 to $D-Q-2W/3$. Reject the aligned bound if the observed excess exceeds 0.0485, allowing 0.015 more for combined systematic uncertainty. The signed prediction is about 0.09238. The mixed-state theorem is a different claim. To test it, propagate joint confidence limits by using a lower $D$, upper $W$ and upper $Q$ in the inequality with nonnegative argument, counting that extra test in any joint inference plan. No violation of standard quantum theory is predicted.
