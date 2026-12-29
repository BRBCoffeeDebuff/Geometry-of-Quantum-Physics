# 40I · A measurement without assigned output energies

[Reader](tower.md) · [Proof](tower-proof.md) · [Protocol](tower-protocol.md) · [Replay](README.md#replay)

## The measured probability

Assume identical independent copies including fresh apparatus states. Use a degenerate tag $R$ and $2n$ two-level inputs in

$$
\frac{|0\rangle_R|1\rangle^{\otimes n}|0\rangle^{\otimes n}
+|1\rangle_R|0\rangle^{\otimes n}|1\rangle^{\otimes n}}{\sqrt2}.
$$

Both branches have input generator $n\Delta$. Apply the channel separately to every input. Conditional on the tag, cyclically permute **all** outputs by one place on one branch. Read the tag in the plus/minus basis. The controlled permutation commutes with the sum of identical output generators, whatever their spectrum. This removes a need to identify the output eigenvectors. Preparing the superposition and controlling a faithful permutation are substantial requirements.

The tag cross block before cycling is $A^{\otimes n}\otimes(A^\dagger)^{\otimes n}/2$. Tracing a cycle times a tensor product contracts its factors into a matrix product. Hence ordinary quantum mechanics gives

$$
P(+)=\frac{1+W_n}{2},\qquad W_n=\operatorname{Tr}[A^n(A^\dagger)^n]=\|A^n\|_2^2.
$$

Reversing the cycle gives the same real answer. The [proof](tower-proof.md) turns positive contrast into levels under exact covariance. For the ideal shift $W_n=\sum_{j\ge0}\prod_{k=j}^{j+n-1}c_k^2$. At $t=1/2$ write $c_j^2=e^{-1}b_j$ with $b_j=(2j+1)^2/[4^{j+1}(j+1)(j!)^2]$. For $n=2$, sum terms 0 through 11. Since $b_{j+1}/b_j=(2j+3)^2/[4(2j+1)^2(j+1)(j+2)]<1/2$ for $j\ge1$, the remaining rational sum is below $2b_{12}b_{13}$. Bound $e^{-2}$ by the alternating sums through degrees 31 and 32. [Rational arithmetic](tower-bound.csv) gives $0.0107606543308\le W_2\le0.0107606543309$.

## Decision and costs

Use one primary comparison at $t=1/2$, $n=2$, with 600,000 independent four-use blocks. Retain every launch. Prespecify a fair coin assignment for every invalid record, including loss or double readout, and log the original record too. Include biased loss in the error budget. Under exact covariance and no triple the ideal plus probability is 0.5. Allow a certified absolute bias of 0.0005 in either direction. At **301,202 or more plus readings** the [one-sided binomial size](tower-test.csv) is below 0.00997, with miss probability below 0.0000042 at the ideal target including the adverse bias. Fixed independent block probabilities bounded by the same limits suffice by stochastic domination. Use other settings as diagnostics only.

Calibrate preparation, tag and swap visibility, hidden output modes, drift, loss, dead time, dark and multiple events, measurement assignment and inter-copy correlations independently. Repeat with randomized tag phase, no push and deliberate dephasing. The dominant conceptual systematic is a coherent source of work. Verify stationarity and conservation from the apparatus design. If one can instead certify that each use is within half diamond distance $\eta$ of a specified covariant channel with no triple, reserve $4\eta$ of the probability budget by telescoping. A short time scan alone cannot give this certificate. If these guarantees fail, the cut loses its interpretation. The test rejects the joint assumptions only. No trial data exist here.

A classical stochastic port model that erases the tag cross term predicts one half with this balanced analyzer. A coherent wave calculation using complex amplitudes on the same tensor space, linear transformations and squared intensities gives the same contrast. It needs a rule to prepare and read that space. Neither argument derives a detector click from a classical fractional deposit. The fourth-order trace is a useful reduction relative to complete spectroscopy. It does not reduce the quantum assumptions of the circuit.

## Checks and failed controls

Use [tower.py](tower.py) and [tower_plot.py](tower_plot.py) as in the replay, Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No random sampling. The [response table](tower-data.csv) uses 48 labels and reports the tiny excess directly. Only the primary two-step probability has a rational enclosure. The [direct propagation](tower-grid.csv) exponentiates a truncated drive at each angle. A second calculation builds the vacuum column by recurrence, raises it to obtain the other column and contracts the four indices surviving the cyclic permutation. No time integration step is needed.

Maximum absolute $W_2$ error versus the reference across the six strengths, including both held-out cases, fell from 0.001585 or less at six levels and four angles to below 0.000018 at six levels and 32 angles. At twelve levels it fell from about $8.43\,10^{-6}$ with six angles to below $1.9\,10^{-13}$ with 32. At 22 levels and 64 angles it was below $6\,10^{-17}$, with operator error below $6\,10^{-16}$ on the truncation. Numerical agreement is separate from trial uncertainty.

* [Broken controls](tower-controls.csv) reverse the basis, erase coherence, or break one link. A surviving tail gives $W_2$ about $5.86\,10^{-6}$ in the last case. Marking the input in an extra retained bit replaces $A$ by $|1\rangle\langle0|\otimes A$, leaving $W_1$ unchanged and $W_2=0$. This can be done by coherently copying the basis label before the operation. The bit is degenerate. Tracing it out instead erases the coherence entirely.
* [Supply test](tower-controller.csv) constructs the full isometry, checks orthonormality and energy balance within $10^{-14}$, traces the controller and reproduces the false positive. At $r=8\sqrt{W_2^{\rm target}}$ it matches the target.
* [Stability](tower-stability.csv) compares sufficient operator error thresholds with explicit counterexamples. Use strict inequalities below the thresholds, evaluated with 80 bisections and limited by roundoff. Ratios are 0.925 at five steps and 0.995 at thirteen. The absolute latter radius is about $10^{-12}$. The last column records the logarithm of one surviving squared path if only link $n-1$ is deleted. Its smallness explains how underflow can hide a surviving chain.
