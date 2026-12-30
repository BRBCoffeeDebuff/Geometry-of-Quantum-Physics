# The largest vacuum probability and variance at minimum mean

[Reader](vacuumcap.md) · [Checks](vacuumcap-check.md) · [Literature and protocol](vacuumcap-protocol.md)

Use the [54H encoder and marginal theorem](quietqubit-proof.md) with a qubit, $m\ge2$ equal-frequency modes, nondegenerate battery energies $0,\ldots,L$ in units $\hbar\omega$, and exact light-only recovery with a phase reference. Set the mean number to one. This mean is the same for all logical inputs since both energy marginals are. With the maximally mixed input and $L\ge2$,

$$
P_0\le\frac{L-1}{2L},\qquad \operatorname{Var}(N)\le\frac{L-1}{2}.
$$

Both maxima occur together. At either maximum the only possible number probabilities are $P_0=(L-1)/(2L),\ P_1=1/2,\ P_L=1/(2L)$. At $L=1$ number one is certain.

### Bounds

Write the output isometry, suppressing the fixed blank, as $V=\sum_{b=0}^L |b\rangle_B V_b$. The complementary battery channel is constant, hence $V_b^\dagger V_j=s_{bj}I$ with $s_{bb}=q_b$ the final energy probabilities. The marginal theorem gives $q_b=p_{b+1}$, where $p$ is the initial law with $p_0=p_{L+1}=0$.

The vacuum $v$ gives an effect $A_b=V_b^\dagger |v\rangle\langle v|V_b$ of rank at most one. It is bounded above by $q_b I$ and also by $p_b I$ since the event requires total energy $b$. Thus

$$
2P_0=\sum_b\operatorname{tr} A_b
\le\sum_{b=0}^L\min(p_b,p_{b+1})
=1-\tfrac12\sum_{b=0}^L|p_{b+1}-p_b|
\le 1-\max_k p_k\le 1-1/L.
$$

The variation includes both the climb to the largest weight and the descent. Since $0\le N\le L$, the positive part of $N-1$ has expectation $P_0$, and on $N\ge1$ its square is bounded by $(L-1)(N-1)$. Hence $\operatorname{Var}(N)\le LP_0$.

### Attainment

Use equal positive amplitudes on initial steps $1,\ldots,L$. Let $a,b'$ be orthogonal one-photon modes and $c$ be $L$ photons in the first. With store level written first, map the following basis inputs at each initial energy $k$.

| Input | Output |
|---|---|
| $0,k$ with $k<L$ | $|k\rangle v$ |
| $0,L$ | $|0\rangle c$ |
| $1,1$ | $|0\rangle a$ |
| $1,k$ with $k>1$ | $|k-1\rangle b'$ |

These orthogonal outputs conserve energy, so extend to a unitary separately in every sector. For input $(\alpha,\beta)$ the output is

$$
\frac{|0\rangle_B}{\sqrt L}(\alpha c+\beta a)
+\sqrt{\frac{L-1}L}\,|\eta\rangle_B(\alpha v+\beta b'),
\quad |\eta\rangle_B=\frac{\sum_{j=1}^{L-1}|j\rangle_B}{\sqrt{L-1}} .
$$

Both orthogonal optical pairs restore the same qubit under separate inverses. The battery state includes coherences between the positive levels for $L>2$. A count in the first mode alone has nonempty probability $1/L$ for the mixed input in this construction. Rotating the optical modes changes that statistic without changing the total. Summing the number probabilities gives the announced histogram.

### Why the histogram is forced

At maximum vacuum weight $p$ must be uniform on $1,\ldots,L$. For every $1\le b<L$, $W_b=\sqrt L V_b$ is isometric and $\operatorname{tr}A_b=1/L$. Its range must contain $v$. Any two such isometries have a scalar cross Gram matrix. A shared unit vector makes that scalar have modulus one, forcing equality of the maps up to phase by equality in Cauchy–Schwarz. A common unit input $x$ therefore produces vacuum at every positive residual level. Since its mean is one, its remaining probability $1/L$ at residual zero must be entirely at $L$ photons. An orthogonal input $y$ never gives vacuum, including at residual zero since $p_0=0$. Its mean forces number one. Averaging proves the claim. Equality in the variance bound requires maximum vacuum weight as well. This argument does not fix all optical mode shapes.

### Failing premise

Give the final energy $b=1$ two independent states. In three one-photon modes $a,b',c'$ and vacuum $v$, use two orthogonal isometries of equal weight with ordered columns $((v+a)/\sqrt2,b')$ and $(c',(v-a)/\sqrt2)$. Label them by the two store states. The combined vacuum effect is $I/4$ and the one-photon effect $3I/4$. Normalizing each total-energy projection therefore gives an isometry from that sector for initial probabilities $p_1=1/4,p_2=3/4$. Coherently combine the sectors. Recovery is exact by orthogonality, yet the mean is $3/4$. The one-dimensional intersection used at each threshold in 54H has disappeared.
