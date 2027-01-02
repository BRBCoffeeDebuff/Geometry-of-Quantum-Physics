# The source must fall by one step in stochastic order, not necessarily on each trial

[Reader](quietqubit.md) · [Checks](quietqubit-check.md) · [Literature and protocol](quietqubit-protocol.md)

Keep [54G's assumptions](solelight-proof.md) except that the initial nondegenerate battery ladder $0,\ldots,L$ may be in any known pure state $\sum_k c_k|k\rangle$. Write $p_k=|c_k|^2$ and $q_b$ for the final battery number probabilities. Use a degenerate input of dimension $d\ge2$, an initially empty field of $m$ equal-frequency modes, an exact blank at the end, and a unitary preserving bare energy. No unused encoding system. Photon number and battery level use the same step $\hbar\omega$. Recovery is a channel on light alone, allowed a coherent reference independent of the input.

### A test on energy distributions

If the unknown input is perfectly recoverable, then at every integer $b$,

$$
\boxed{\ \sum_{k\le b}p_k\ \le\ \sum_{j<b}q_j\ }.
$$

If $m\ge d$ the condition is also sufficient for **the existence of an encoder with these energy marginals**. The condition by itself cannot certify any particular encoder or its output coherences. It is stochastic dominance of the initial level over the final level plus one. In particular $E[N]=E_p[k]-E_q[b]\ge1$. Equality holds exactly when $p_k=q_{k-1}$ with zeros outside the ladder.

**Proof of necessity.** After emission measure total energy $K$ and final battery energy $B$ together, in an auxiliary calculation only. They commute. By conservation, $K$ has law $p$ for every input. The battery output is independent of the logical input by exact recovery. To see this, apply the encoding and an isometric version of the light decoder to half of a maximally entangled state. The recovered pair is pure, hence factors from everything else. The joint reduced state of the reference and battery, unchanged by this local decoder, must be a product. In the input basis its blocks then imply a constant battery channel. Thus $B$ has law $q$ for every input.

Fix $b$. Inside $K\le b$ and $B\ge b$ the only possibility is $K=B=b$ with the optical vacuum. The final blank, battery eigenvector and vacuum span a single ray. The map from the unknown input into that ray has a nonzero kernel because $d\ge2$. Choose any unit input in that kernel. For it, $K\le b$ implies $B<b$. The two marginal laws are the same for every input, proving the inequality. The input used in the proof may differ for each threshold. It would be incorrect to conclude there is one input eliminating every possible vacuum event. Summing the inequalities gives the mean bound and its equality condition by the tail formula.

**Sufficiency.** Use the ordinary [monotone coupling criterion](quietqubit-protocol.md). Sort both distributions by level and match their quantile intervals. The inequalities give weights $T_{kb}$ with row sums $p_k$, column sums $q_b$, supported on $k>b$. In every positive photon sector choose an isometry $W_n$ from the input into that sector, possible for $m\ge d$ by putting all $n$ photons in one of $d$ modes. At total energy $k$ with $p_k>0$ map

$$
|\psi,k,\mathrm{vac}\rangle\longmapsto
\sum_{b<k}\sqrt{T_{kb}/p_k}\,|\mathrm{blank},b\rangle W_{k-b}|\psi\rangle .
$$

This is an isometry on the occupied input subspace and extends within each energy to a unitary. The optical decoder reads number and inverts $W_n$. Each sector carries the same logical vector. The final battery diagonals are $q$, including when paths with the same optical number leave battery coherences. This particular realization emits at least one photon. A coupling of marginals need not be the actual physical joint distribution.

### An exact counterexample at the minimum

Write $v$ for optical vacuum, $a,b$ for orthogonal one-photon states, $c$ for two photons in the first mode. Use the initial battery $(|1\rangle+|2\rangle)/\sqrt2$. Suppress the final blank. Each column below gives a basis prescription in a fixed total-energy sector.

| Input | Initial level 1 | Initial level 2 |
|---|---|---|
| Logical zero | $|1\rangle_B v$ | $|0\rangle_B c$ |
| Logical one | $|0\rangle_B a$ | $|1\rangle_B b$ |

The two outputs per column are orthogonal and conserve energy. The resulting encoded state for $\alpha|0\rangle+\beta|1\rangle$ is

$$
\frac{|0\rangle_B(\alpha c+\beta a)+|1\rangle_B(\alpha v+\beta b)}{\sqrt2}.
$$

The two parenthesized waves live in orthogonal optical subspaces. Map $c,a$ to logical zero and one with one auxiliary label and $v,b$ to zero and one with the other label. Discard the label. This recovers the input on every superposition, hence also its entanglement with a reference. The store is always maximally mixed on levels zero and one. Joint conditioning on its level was unnecessary. A phase reference is needed to mix neighboring optical numbers during recovery. Its preparation and cost are outside the encoder.

For every pure input the number probabilities are $(|\alpha|^2/2,|\beta|^2,|\alpha|^2/2)$. In particular the mean is exactly one. The vacuum fraction for a maximally mixed input is $1/4$. The earlier sharp-source bound would cap the Bell overlap at $(1+1/\sqrt2)/2$ there. This counterexample has overlap one. Coherence across two initial energies suffices. One occupied energy cannot do it by [54G](solelight.md). The example needs two photons in its support since at mean one any positive vacuum probability needs compensating higher counts.

### When purity restores the single step

If every pure input gives a pure light output and recovery is exact, the global pure output factors as a fixed pure battery times an optical isometry. The battery is fixed by independence and the optical map is linear by projection onto that battery state. The total energy probability polynomial is the product of the fixed final battery polynomial and the optical number polynomial. Since the initial total energy law is input-independent and a nonzero polynomial cancels, the optical number probabilities must also be input-independent. A rank-one vacuum cannot then occur for $d\ge2$. Minimum mean one again forces number one. The example evades this argument by leaving light and battery entangled. A stronger premise about their separation does real work.
