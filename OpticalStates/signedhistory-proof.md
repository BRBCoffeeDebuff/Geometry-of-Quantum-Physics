# 58X · A linear score and a prediction identity

[Reader](signedhistory.md) · [Checks](signedhistory-check.md) · [Literature and protocol](signedhistory-protocol.md)

For real vectors use the positive semidefinite form

$$
Q(U,V)=\frac1\pi\sum_{i<j}\frac{(U_j-U_i)(V_j-V_i)}{(j-i+1)^2}.
$$

The actual traveling field primitive has bin averages $H(M_i-1/2)$. Let $P_i$ be any specified estimate computed from earlier signs. Measure $B=E Q(P,P)$ and $G=E Q(P,M)$ by computing the former from signs and the latter by one signed linear projection of the recorded bins. An additive reading error of zero mean conditional on all signs leaves $G$ unchanged. No independence across bins is needed. From the [bin bound](recordedge-proof.md) and Cauchy–Schwarz,

$$
E\mathcal A/H^2\ \ge E Q(M,M)\ \ge G^2/B
$$

when $B>0$. Constant predictions have zero score. With exact posterior writing and the diagonal model, $G=B$ recovers the full leading action. With a noisy instrument, use a lower limit on $|G|$ and upper limit on $B$.

### Why a cheap recording reveals something extra

Now impose just the endpoint-mixture law for reports, the affine response given earlier reports and current share, and exact writing of that share. Let $P_i$ be the endpoint posterior. Then $E[M_i\mid S_{<i}]=P_i$ from the calibrated next-sign probability. The later residual $M_j-P_j$ is orthogonal to $P_j-P_i$. Expanding gives

$$
B-G=\frac1\pi\sum_{i<j}\frac{E[(M_i-P_i)(P_j-P_i)]}{(j-i+1)^2}.
$$

Each numerator is a covariance averaged over earlier reports. This statistic is signed. It measures linear association with later changes, without claiming that the association determines a causal direction. At fixed positive total dephasing, $B$ grows as $v\log n/\pi+O(1)$ by 58S. Hence any family with bounded mean recording action has $(B-G)/B\to1$. In particular the small phase gap of 58W cannot hide the predictive association in this ideal signed test. Noise correlated with future signs can.

### Computing the shared-list case exactly

Use [58V's control](freshnoise-proof.md), $M_0=1/2$, $M_i$ the endpoint posterior with sign $i$ omitted for $i>0$. Write $P_n$ for the final estimate after every sign. For $i=0$ the expected cross product of changes is $v_j=\operatorname{Var}P_j$. For $1\le i<j$ it equals $D_j=E[P_j(P_n-M_i)]$, since $E[P_j P_n]=E P_j^2$ and $E[P_i(M_j-M_i)]=0$.

Condition on every sign except $i$. Let $Z$ be the posterior from these $n-1$ signs, $x$ the imbalance from the $j-1$ earlier signs other than $i$. On restoring the omitted bit, the two possible values of $P_j$ differ by $c(1-x^2)/(1-c^2 x^2)$. The analogous difference in $P_n$, times the product of the two sign probabilities, is $c Z(1-Z)$. The conditional covariance thus gives

$$
D_j=c^2 E\left[Z(1-Z)\frac{1-x^2}{1-c^2x^2}\right]\le c^2/4 .
$$

This is independent of which earlier sign was omitted. The entire shared-list score is bounded since $nc^2$ stays bounded and the weights are summable per bin. The computation uses exchangeability to remove one sign at a time from the terminal count distribution weighted by $Z(1-Z)$.

### Reading the wave

Write $Q(P,M)=(LP)\cdot M$ with the weighted graph Laplacian $L$. Its coefficients sum to zero. Accumulating the primitive against these bin coefficients cancels a constant unknown integration offset. One can equivalently integrate the signed field against the time integral of the coefficients with a reversed sign, by integration by parts. This requires retaining a signed trace or storing a mode until the sign-dependent weighting is available. It is not a claim of free access to a photon waveform.
