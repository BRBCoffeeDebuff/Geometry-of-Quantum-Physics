# An exact subgap receipt with finite joint return

[Reader](smallerstep.md) · [Checks](smallerstep-check.md) · [Literature and protocol](smallerstep-protocol.md)

Let the field energies be nonnegative integer multiples of $\Delta$, with one vacuum. Keep the [one-way exact-return task](repaid-proof.md), allowing finer energies for the two stores. The source supply is sharp, spent completely, and the deterministic receipt $w$ is the only nonshared final excitation. Use $d\ge2$ for the logical dimension. No grouped messages, external phase reference or second transmitted system.

### A necessary arithmetic condition

Let $\nu$ be the distribution of the receiver share's energy modulo $\Delta$. On arrival the total receiver energy has exactly this distribution modulo $\Delta$, since every field eigenvalue is a multiple of $\Delta$ and locality leaves the receiver marginal fixed. This remains true if the systems are correlated. After decoding, the distribution is the translate of $\nu$ by $w$ because the share is restored and the deposit is sharp. Local conservation forces equality. A finite nonempty support must contain a complete orbit of this translation. Thus $w/\Delta$ is rational and each orbit has size equal to its reduced denominator, with equal weight on that orbit. This is a statement about diagonal populations, distinct from [a coherence restriction](smallerstep-protocol.md). It is necessary, not sufficient.

There is also a size bound. Match the source energy before the transfer including its consumed supply with the residual source energy. By [54L's two-marginal argument](commonstore-proof.md), $P_{\rm vac}\le \sum_E\sqrt{p_E q_E}/d$, where $p$ and $q$ are these initial and final distributions. The proof only needs the paired energies at vacuum and finiteness, so it applies without integer labels. Here $p$ is $q$ translated by $w$. For $w>0$ their finite supports cannot coincide. Thus $w/\Delta=E[N]\ge1-P_{\rm vac}>1-1/d$, where $N$ is the field energy in units of $\Delta$. Equality of mean emission and receipt uses exact return. Zero was already excluded by [54M's rank argument](repaid-proof.md). The qubit receipt must exceed half. This does not prove optimality of the following construction.

### Four positions and a qubit

Write $s=4$ and count energy in ticks of $\Delta/s$. Prepare the shared reserve with total $2s-1$ ticks. A source level $k=j+s z$, $0\le j<s$, $z=0,1$, pairs with receiver energy $2s-1-k$. Give each residue $j$ weight $1/s$ in a coherent pure state. Inside each level pair use matching Schmidt labels with equal weights within a level. Here are the conditional source laws, degeneracies on support and transition probabilities.

| Initial residue | Lower, upper levels | Lower probability | Occupied dimensions | Final residue | Vacuum probability |
|---|---|---:|---|---:|---:|
| 0 | 0, 4 | 0.2 | 1, 2 | 3 | 0.4 |
| 3 | 3, 7 | 0.8 | 2, 1 | 2 | 0.2 |
| 2 | 2, 6 | 0.6 | 2, 2 | 1 | 0.2 |
| 1 | 1, 5 | 0.4 | 2, 2 | 0 | 0.2 |

A fresh supply of three ticks goes to zero, the field carries either zero or four, and the receiver banks three. In all cases the source residue moves back one, so the receiver share moves forward one. The stationary cycle of probability vectors is only bookkeeping. To prove exact coherent recovery the amplitudes matter.

### Local realization for general dimension

Set $u=1/(1+d^2)$, $s\ge1+(d-1)(d^2-1)$ an integer, $t=(1-2u)/(s-1)$ and $l_j=u+jt$. Use the same level pairs and weights $1/s$ with lower probability $l_j$. All levels have $d$ labels except the very bottom and top, which each have one. The supply and deposit are $s-1$ ticks. The tick is $\Delta/s$.

In each residue construct a normalized amplitude tensor $T_{i a b m}$ for one half of a maximally entangled input. Index $i$ belongs to its external reference, $a$ to the final source label, $b$ to the receiver's original label paired with the initial source, and $m$ to vacuum or a one-photon mode. If $p_b$ and $q_a$ are the conditional initial and desired final Schmidt probabilities, the two required marginal identities are

$$
\rho_{Rb}= I_d/d\otimes\operatorname{diag}(p),\qquad
\rho_{Ra}= I_d/d\otimes\operatorname{diag}(q).
$$

At $j=0$ use the [one-step construction](commonstore-proof.md) verbatim on the low and high labels. It maps lower weight $u$ to $1-u$ with vacuum probability $2u$. Indeed the energy equation $k+s-1=k'+sN$ reduces to $z=z'+N$ at this wrap.

For $j>0$ it becomes $z+1=z'+N$. Vacuum takes lower to upper. One photon leaves the low or high type unchanged. Use these squared amplitudes, with positive roots.

* For each $i$ put $t/d$ in vacuum at lower $b=i$ and upper $a=i$. All refer to the same vacuum.
* For each $i$ and lower $b$ distribute $l_j/d^2-(t/d)\mathbf 1_{i=b}$ equally among the final lower labels $a$.
* For each $i$ and upper $a$ distribute $(1-l_{j-1})/d^2-(t/d)\mathbf 1_{i=a}$ equally among the initial upper labels $b$.

Give each nonzero triple in the last two lines a distinct one-photon mode within its residue. The same modes can be reused across residues. There are at most $2d^3$. The weights are nonnegative because $\min(l_j,1-l_{j-1})\ge u+t\ge dt$. The two one-photon sums have only diagonal marginals, and so does the vacuum term after tracing either label. Summing each line gives the stated identities, with final lower probability $l_{j-1}$. Shortening this particular construction past the stated limit forces a negative weight. For $d=2,s=3$, the first affected entry is $0.5/4-0.3/2=-0.025$.

For completeness, map logical $i$ and source label paired with $b$ to the columns $\sqrt{d/p_b}\,T_{iabm}$ in $(a,m)$. They are orthonormal by the first identity. The receiver uses rows $\sqrt{d/q_a}\,\overline{T_{iabm}}$ on $(b,m)$ to produce logical $i$ and the receiver label paired with $a$. The second identity makes these rows orthonormal. The incoming state lies in their span. The energy equations ensure that a fixed fresh supply at the source and fixed deposit at the receiver implement these maps by energy-wise unitary completion. Different incoming residues have disjoint receiver labels and distinct output residues. No observation of $j$ is made. For every input basis column the resulting coefficient of the correctly paired label is $\sqrt{q_a}$ times the same logical column. Reinstating the weight $1/\sqrt s$ gives exactly the original shared state. Linearity gives the result for any entangled input and any number of successive uses with new supplies and storage.

Finally $P_0=(2u+(s-1)t)/s=1/s$ and $w=(s-1)\Delta/s$. The generalization demonstrates feasibility. It gives no lower bound on the number of modes necessary.

### Removing additional assumptions

**A gapless carrier.** Unique vacuum and a lowest occupied receiver block still exclude an exactly zero receipt for a finite returned resource. They imply no uniform positive energy scale across systems. For example a direct sum of $d$-dimensional sectors at $\Delta/2^j$, $j=1,2,\ldots$, with a unique additional ground state, permits ordinary direct transmission in each sector with a matching supply and receiver. Each such protocol is exact. This example has a sequence of eigenvalues, not a continuous density. For a genuine continuum use multiplication by $E$ on $L^2((0,\infty),dE)\otimes\mathbb C^d$ plus vacuum. With a matching energy wave packet in the source, transfer its amplitude pointwise in energy and leave it in a receiver store while decoding the index. These energy-wise isometries extend by swaps between matched copies. The receipt has the packet's energy distribution supported in $(0,\epsilon)$, not a sharp value. Exact localization in a finite time window was not assumed. Narrowing the packet lengthens its Fourier time scale.

**Grouping messages.** Even on an integer ladder, two unknown qubits can occupy four one-photon modes jointly. More generally $K$ identical photons in $m$ modes have dimension $\binom{K+m-1}{m-1}$. An isometry carries $n$ qudits exactly when that sector has dimension at least $d^n$ for this direct encoding. This is [known counting](smallerstep-protocol.md), corresponding to the usual limiting bosonic entropy per mode by Stirling's formula. It introduces a joint decoder and a new definition of a use. Our four-position cycle does not group messages.

These comparisons distinguish energy from action. Defining $\Delta=\hbar\omega$ for the field has already supplied $\hbar$. A store with a different spectrum need not have the field's frequency. The receipt alone determines no universal action spacing.
