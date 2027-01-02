# 60T · Two handedness signs and a quantitative test

[Index](README.md) · [Prior work and test design](handed-protocol.md) · [Program](handed.py) · [Data](handed-data.csv) · [Checks](handed-tests.csv) · [Replay](README.md#replay)

Put a yes/no counter on each output in each laboratory. For each of three perpendicular analyzer directions give the two single-click outcomes signs $+1,-1$. Give silence and double clicks zero. Multiply the signs across laboratories and average on **all** pulses. Add the correlations, reversing one sign for a standard matched Bell pair. Also count the fraction $P$ of pulses on which each laboratory saw at least one click.

If the sum is $S$, the incoming state's negativity is at least $(S-P)/4$ whenever this is positive. With a perfect Bell pair, $S=3$, $P=1$ and the bound gives its full negativity $1/2$. With one matched photon pair on just 10% of pumps and vacuum otherwise, the answer is 0.05. No number comparison is required.

![Maxima for one and many photons with opposite choices of signs](handed.png)

The right panel contains a warning. For one photon each, adding three correlations **without** reversing a sign can never exceed one. Three photons on one side and one on the other can give 1.5. Treating those data as a physical pair of qubits would fail. Both cases satisfy the optical bound.

## Precise result

Use the two orthogonal modes per lab, ideal mixing on three orthogonal Bloch axes and matched scalar loss on both local outputs. Loss may differ between labs. Dark counts are independent, constant and equally probable in both counters within a lab. Exclude uncontrolled additional modes and setting-dependent event selection. Let $T_{ij}=\mathbb E[D^A_iD^B_j]$ be the signed correlation matrix. Then

$$
\|T\|_*=\max_{O\in O(3)}\sum_{ij}O_{ij}T_{ij}
\le P+4\mathcal N(\rho).
$$

The star denotes the sum of singular values, by the real singular value decomposition. Any **fixed** orthogonal score suffices. Estimating the optimum with the same noisy data used to claim significance needs a simultaneous bound or independent training. The inequality concerns the true probabilities. The coefficient 4 is sharp, already for two qubits. The separable ceiling and the expansion below are [established results](handed-protocol.md). We give a direct quantitative argument for this statistic.

## Why handedness matters

First set aside loss and dark events. The observable on the $n\ge1$ sector is $D_i^{(n)}=|i+\rangle\langle i+|^{\otimes n}-|i-\rangle\langle i-|^{\otimes n}$ compressed to the symmetric subspace. On vacuum it vanishes. [Moroder et al., Eqs. 8–14](https://arxiv.org/pdf/0909.4212#page=6) expand it as the uniform average over odd subsets $U$ of the $n$ slots of the Pauli string $A_i(U)$ acting on those slots. These are mathematical slots for symmetrized bosons. They require no individually addressable photons.

On the full tensor product, each fixed odd subset gives three anticommuting Hermitian involutions with

$$
A_x A_y=i s_A A_z,\qquad s_A=(-1)^{(|U|-1)/2}.
$$

Embed the state locally in this space before doing the algebra. A local isometry preserves the nonzero partial-transpose spectrum. For a fixed subset on each side, put $B'_i=\sum_j O_{ij}B_j$. Orthogonality preserves the anticommutation relations, and the handedness becomes $s_B\det O$. The three operators $A_i\otimes B'_i$ commute and square to identity. Their product is $-s_A s_B\det O$ times identity.

- For product sign $-1$ their sum $H$ has eigenvalues in $\{1,-3\}$. Thus its expectation is at most one.
- For product sign $+1$, transposing the B factors reverses the handedness. Now $-3I\le H^{\Gamma_B}\le I$. Since $\rho^{\Gamma_B}$ has positive trace mass $1+\mathcal N$ and negative mass $\mathcal N$, the expectation is at most $1+4\mathcal N$.

Average these inequalities over the subset pairs. A sector with a vacuum on either side scores zero. Locally averaging over photon totals leaves the scores unchanged. The resulting block-diagonal negativity equals the sum of the weighted sector negativities and is at most the incoming negativity by convexity. The sum of weights of the nonempty pairs is $P$. Unbounded totals follow by summing sectors. The statement is vacuous for infinite negativity.

Move equal detector losses to local attenuation before the mixer. Such channels cannot increase negativity since on the transposed side the conjugated Kraus operators again define a trace-preserving positive channel. Each equal independent dark probability $x$ then multiplies the local signed mean by $1-x$ and can only increase the probability of a nonempty gate. These changes preserve the bound.

## Counterexample to a physical qubit reconstruction

Consider $(|3,0\rangle|1,0\rangle+|0,3\rangle|0,1\rangle)/\sqrt2$. It gives diagonal entries $(1/4,1/4,1)$ by direct projection. For qubits the operator $\sum_i\sigma_i\otimes\sigma_i=2\,\mathrm{Swap}-I$ is at most identity. The inferred singlet weight would be $-1/8$. This is the same three-photon obstruction behind [Gittsovich et al., Eq. 42](https://arxiv.org/pdf/1310.5059#page=11) up to conventions. It supplies a useful control, with no violation of quantum theory.

[Checks](handed-tests.csv) compare direct rotations with independent subset sums through six local photons. They compare the singular-value bound with the entire partial transpose for product, mixed and adversarial extremal states including unequal sectors $(9,5)$, unequal laboratory efficiencies, dark events and vacuum. Seed 301204, tolerance $10^{-9}$. An invalid apparatus that labels the same axis three ways produces a spurious estimate of 0.5 on a product state. The [spectral table](handed-data.csv) uses representative maximizing eigenvectors. Their entanglement can be nonunique in a degenerate eigenspace.

## One experiment

On 50,000 independent pumps, choose one of the three corresponding axes uniformly and record $3s_iD^A_iD^B_i-1_{\mathrm{both\ active}}$ with signs $(+,-,+)$. Its range is $[-4,2]$. With Bell pairs on 10% of pumps, otherwise vacuum, and 80% efficiencies on both sides with negligible background, expect 0.128. Reject separability for a mean above 0.06 if all positive bias is bounded by 0.01. The conditional Hoeffding error is below 0.001. Independently calibrate the axes with known superpositions, test both output efficiencies and gate dependence with attenuation and port swaps, and measure dark events, timing and recovery on separate runs. Bound missing records adversely. No postselection, source model or phase adjustment from this test set is permitted for the stated significance.

This replaces number resolution with two additional binary counters and three calibrated directions. The proof uses ordinary quantum optics, including the state, tensor product and measurement rule. Its gain is a short handedness argument that still works when a two-qubit reconstruction is unphysical.
