# 59F · Independent search over competing meters

[Reader](overlapcost.md) · [Proof](overlapcost-proof.md) · [Literature and protocol](overlapcost-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B overlapcost.py
OPENBLAS_NUM_THREADS=1 python3 -B overlapcost_plot.py
~~~

[70 optimizations](overlapcost-data.csv) · [1,492 report shapes](overlapcost-shapes.csv) · [Code](overlapcost.py) · [Figure](overlapcost_plot.py)

For each dimension from three through eight plus twelve, use the integer partitions of 18 padded with zeros, every uniform support and near-dark or near-tied configurations. Evaluate the actual likelihood-weighted posterior purity on every illuminated group of each size. Separately enumerate size-biased order probabilities by recursion over active sets for 1,128 rows. Blank rank errors mean the direct ratio was evaluated without the more expensive ordering check. Weighted rank identities agree within $3.6\times10^{-14}$. No measured gap fell below $-1.7\times10^{-15}$. The nearest uniform-amplitude distance obeys its predicted bound. Threshold $10^{-9}$. Deterministic enumeration, no seed or Monte Carlo uncertainty.

The finite linear program mixes all listed shapes, symmetrizing each over the permutations of its entries. For a shape $x$ and weight $v$, each of the $m!$ labeled permutations has likelihood row $vm x_\sigma/m!$. This satisfies normalization after mixing. Its contribution to any pair overlap is $v(A(x)-1)/(m-1)$. The program constrains just normalization, that overlap and the costs of each lit group size, with a free optimization over the mixture. The maximum discrepancy from the formula is below $8\times10^{-16}$. This search includes feasible optimizers but omits unlisted shapes and asymmetric competitors. The analytic lower bound covers those.

### A failed shortcut

Optimizing separately on each group gave an unattainable lower bound in [59E](anyinput-check.md). Another tempting step is to repeat the two-coordinate concavity argument of 59D on every subset ratio. It fails termwise. For fixed pair sum $r$, product coordinate $z=\sqrt{x_ix_l}$, a swapped pair of terms in 59E contains a positive multiple of $1/(u(r+u)+z^2)$. Its second derivative changes sign at $3z^2=u(r+u)$. For $r=0.9,u=0.1$ this is interior. The rank argument uses only a global expectation and avoids this step.

### A device test of the stronger bound

Calibrate the fixed positive report likelihoods with each of eight paths illuminated separately. Verify pair interference amplitudes and phases with two paths at a time. Choose three paths uniformly from eight per launch and illuminate them equally without informing the meter. Score the displayed posterior’s squared displacement from the prepared prior. A verified fixed likelihood system at $C=1/3$ must average at least 0.359788 across these groups. The score lies in $[0,2/3]$ under the support assumption. On 20,000 independent launches a one-sided 95% Hoeffding radius is below 0.0058. Include up to 0.005 independent absolute uncertainty in the bound and score combined, including losses and errors in prior, overlap and support. Reject the assumed calibration class if the observed mean plus 0.0108 is below 0.359788. Use this single setting for inference. If the allowance cannot be justified, report the larger interval. Exposure of the illuminated group to the controller, instrument drift or untracked phases can defeat the premise. No predicted departure from standard coherent evolution is involved.
