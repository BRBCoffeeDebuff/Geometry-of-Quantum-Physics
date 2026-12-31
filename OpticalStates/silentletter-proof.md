# A single vacuum direction can lower the mean by at most one part in the squared dimension

[Reader](silentletter.md) · [Checks](silentletter-check.md) · [Literature and protocol](silentletter-protocol.md)

Apply [54H](quietqubit-proof.md) with an arbitrary finite store whose energy $b$ has multiplicity $g_b$. All energies are in units of $\hbar\omega$, the field starts in vacuum, and the unknown $d$-level input ($d\ge2$) is energy degenerate. A known pure store is consumed by a conserving unitary. The input ends in a fixed blank. No other encoder outputs. The receiver may use an arbitrary channel on the field alone. Assume exact recovery including entanglement. The average number $\mu$ is independent of the input by conservation and constancy of the spent store state $\sigma$.

### The geometric constraint

Let $V$ be the encoding isometry, $v$ the unique optical vacuum, and $P$ any store projection. Set $q=\operatorname{tr}(P\sigma)$ and $A=V^\dagger(P\otimes |v\rangle\langle v|)V$. Then

$$
\operatorname{tr}\sqrt A\le\sqrt q,\qquad
\lambda_{\min}(A)\le q/d^2.
$$

If $P\sigma P$ has rank below $d$, the least eigenvalue is zero.

To see why, diagonalize $P\sigma P$ on the projected subspace. By exact recovery the nonzero store components of $(P\otimes I)V$ are $\sqrt{q_r}W_r$ with $W_r^\dagger W_s=\delta_{rs}I$ ([reversible channel criterion](silentletter-protocol.md)). Write $w_r=W_r^\dagger v$. The mutually orthogonal ranges imply $\sum_r\|w_r\|^2\le1$. Let $H$ have columns $\sqrt{q_r}w_r$. Then $A=HH^\dagger$, and by the triangle inequality for the sum of singular values applied one column at a time,

$$
d\sqrt{\lambda_{\min}(A)}
\le\operatorname{tr}\sqrt A=\|H\|_*
\le\sum_r\sqrt{q_r}\|w_r\|\le\sqrt q .
$$

For $P=I$, choose an input with the smallest vacuum probability. Every nonvacuum costs at least one. Since the mean is the same on **every** input, $\mu\ge1-1/d^2$. Only the last step needs a common mean. The trace inequality itself needs neither the spectrum of the store nor energy conservation.

### Where degeneracy matters

For $P=P_b$ the energy-$b$ projection let $q_b=\operatorname{tr}(P_b\sigma)$ and call the effect $A_b$. Use the same hypothetical final joint total and store energies $K,B$ as in 54H. For any input, the difference $\Pr(K\le b)-\Pr(B<b)$ is bounded above by the probability of $K=B=b$. Choose its minimizing input separately for each $b$. Thus

$$
\Pr(K\le b)-\Pr(B<b)\le\lambda_{\min}(A_b),\qquad
\mu\ge 1-\frac{1}{d^2}\sum_{b:\,\operatorname{rank}(P_b\sigma P_b)\ge d}q_b .
$$

The second line follows by summing over $0,\ldots,L$, since the left differences sum to $1-\mu$. Only levels with at least $d$ independent occupied internal states can help.

### Equality and mode count

Equality in the global bound forces $A=I/d^2$ by the trace inequality, then number zero or one exclusively by the mean. In the decomposition for $P=I$, at least $d$ nonzero orthogonal copies of the $d$-dimensional input are needed by the rank of $A$. Every copy is supported in the zero and one sectors by positivity. Therefore $m+1\ge d^2$ for $m$ optical modes. More precisely, equality in the column triangle inequality forces the nonzero columns to be orthogonal. Indeed each diagonal entry of $\sqrt{H^\dagger H}$ is at most the corresponding column norm, with equality only when the coordinate is an eigenvector, by zero variance. Equality in Cauchy–Schwarz precludes any zero column of positive weight. The nonzero singular values are all $1/d$. Hence exactly $d$ store weights are positive and they all equal $1/d$.

### Construction and its ordinary interpretation

Set the final store energy to a single $b$ with $d$ orthogonal states $|b,r\rangle$, and make $b+1$ available initially. Take a unitary $W$ mapping the product of the input and a $d$-dimensional auxiliary coordinate to the vacuum plus $d^2-1$ one-photon modes. Pick the vacuum row $\langle v|W=d^{-1/2}\sum_i\langle i,i|$. Define

$$
V|\psi\rangle=\frac1{\sqrt d}\sum_r |b,r\rangle W(|\psi\rangle\otimes|r\rangle).
$$

This is exactly reversible by $W^\dagger$ and discarding the second coordinate. The vacuum projection is $|\psi\rangle_B/d$ in the chosen store basis. Thus the two total-energy effects are $I/d^2$ and $(1-1/d^2)I$. Set the initial store amplitudes at $b,b+1$ to the positive square roots of those probabilities. Dividing each projected output by its amplitude gives an isometry at that energy, extendible to a conserving unitary with the final blank. This realizes the pair preparation and basis rotation together without an extra physical encoder output. A source measurement at the start would spoil the construction.

Using Bell coordinates for every row of $W$ is [familiar teleportation algebra](silentletter-protocol.md). There is no shared initial entanglement between stations. No Bell outcome is postselected to establish light-only recovery. An actual vacuum measurement transfers the state conditionally to the **store**. Summing over all outcomes the store is $I/d$, independent of the message. The cost here counts emitted energy only. It assumes coherent operations that mix different photon numbers at the receiver.
