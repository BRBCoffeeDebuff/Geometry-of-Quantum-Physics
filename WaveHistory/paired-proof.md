# 27O · The full set of histograms allowed by two probes

[Reader first](paired.md) · [Prior results](paired-protocol.md) · [Calibration test](paired-test.md)

## Inputs

Use the calibrated span of [26L](../Fields/ladder-proof.md#1-premises-and-claim). In its units $a=\sqrt\nu\,|z|$ is dimensionless and $a^2$ is minus the logarithm of the probability of vacuum overlap. This identifies a scale from independent calibration. It supplies no number in joule seconds. Take real opposite displacements with $0<a<\infty$. In the clock basis the input vectors are

$$
|\pm a\rangle=e^{-a^2/2}\sum_{n\ge0}\frac{(\pm a)^n}{\sqrt{n!}}|n\rangle .
$$

Write $c=e^{-2a^2}$ for their inner product. Set $A=\sqrt{(1+c)/2}$, $B=\sqrt{(1-c)/2}$. Let $E$ and $C$ be the normalized sum and difference, respectively. Then $|\pm a\rangle=A E\pm B C$. The unseen target $T=|1\rangle$ is orthogonal to $E$ with positive overlap

$$
t=\langle C,T\rangle,\qquad t^2=\frac{a^2}{\sinh(a^2)}.
$$

This follows by taking the degree-one coefficient of the difference. The result below only needs this three-vector geometry, and also holds for any independently known $0<t<1$. The odd coherent superposition and its single-photon limit are [prior work](paired-protocol.md#originality-screen-before-calculation).

A single positive operator valued measure (POVM) gives probabilities $\langle\psi,M_b\psi\rangle$ with $M_b\ge0$ and $\sum_bM_b=I$. Include all loss and failure records. No assumption of quadrature diagonality, ideal detection, unbiased gain, Gaussian noise or displacement covariance is needed for the region. The POVM assumption is substantive. One can combine several settings by rotating the probe pair along with the chosen axis and averaging the pulled-back measurements. The target ray is invariant under these rotations. The setting probabilities and apparatus at that setting must be identical for probes and target.

## The region

Choose a fair independent sign $\sigma$ and send $|\sigma a\rangle$. Split the magnitude of the reading into any finite set of bins $j$. Let $p_j$ be the probability of bin $j$ and agreement of the reading sign with $\sigma$, and $q_j$ the probability of that bin and disagreement. For exact zeros and unsigned blanks use an independent fair sign. Thus $\sum_j(p_j+q_j)=1$. These are **pooled** data. Retaining extra asymmetric information can narrow the region. Write $z_j$ for the target's absolute-reading probabilities, including the blank category.

**Theorem.** A probability vector $z$ is possible if and only if there is a probability vector $r$ with

$$
L_j=\frac{(\sqrt{p_j}-\sqrt{q_j})^2}{1-c}\ \le r_j\le\
U_j=\frac{(\sqrt{p_j}+\sqrt{q_j})^2}{1-c},
\qquad \sum_j\sqrt{r_j z_j}\ge t .
$$

Here $r$ is the possible absolute-reading law of the normalized difference $C$. No one has to prepare $C$. If the box contains no probability vector the calibrations contradict the input and apparatus premises. In particular a perfect separation of two nonorthogonal input pulses is impossible.

### Necessity

Reflect the input by the unitary fixing $E$ and reversing $C$ and $T$. Reflect the output sign at the same time. Averaging the original and reflected meter preserves all the specified data and the target's absolute readings. It gives a symmetric meter. Write $e_j,r_j$ for the bin probabilities of $E,C$. The two signed effects restricted to their span have diagonals $e_j/2,r_j/2$ and opposite off-diagonal entries with real parts $\pm d_j/2$. Hence

$$
p_j+q_j=A^2 e_j+B^2 r_j,\qquad p_j-q_j=2ABd_j,\qquad d_j^2\le e_jr_j .
$$

Eliminate $e_j,d_j$ to get exactly the two roots $L_j,U_j$. For the target, split $\langle C,T\rangle$ over the magnitude effects and apply Cauchy–Schwarz to each. This gives the stated classical affinity bound.

### Sufficiency and actual meters

Given a feasible pair, use the first two identities to recover $e_j,d_j$. The interval ensures $e_j\ge0$, $d_j^2\le e_jr_j$ and normalization gives $\sum e_j=1$. Put

$$
k_j=\frac{t\sqrt{r_jz_j}}{\sum_i\sqrt{r_i z_i}},\qquad
f_j=\begin{cases}d_j k_j/r_j&r_j>0,\\0&r_j=0.\end{cases}
$$

In the **nonorthogonal** list $(E,C,T)$ prescribe the matrices of effect inner products

$$
G_{j,\pm}=\frac12
\begin{pmatrix}
e_j&\pm d_j&\pm f_j\\
\pm d_j&r_j&k_j\\
\pm f_j&k_j&z_j
\end{pmatrix}.
$$

For positive $r_j$ the Schur complement about the middle entry is diagonal and nonnegative, since $k_j^2\le r_j z_j$. If $r_j=0$ the off-diagonal entries vanish. Summing cancels the signs and yields the input Gram matrix with diagonal one and only nonzero off-diagonal entries $t$ between $C,T$. If $S$ has the input vectors as columns in an orthonormal basis of their span, the effects $S^{-\dagger}G_{j,\pm}S^{-1}$ are positive and sum to identity. Extend trivially on the unused orthogonal space. The construction reproduces $p,q,z$ exactly. A sign-blind blank bin with $p_j=q_j$ has $d_j=f_j=0$ as required.

For $t=1$ the target is $C$ and $z=r$ by the equality case of Cauchy–Schwarz. For $t=0$ any target distribution is possible on the independent direction. At $a=0$ the two identical vacuum preparations give no information at all about the orthogonal first excitation. The limit through small positive amplitudes needs increasing precision.

## Optimizing a score without a photon cutoff

Fix a bounded real score in each bin. To minimize it subtract its smallest value, leaving $u_j\ge0$. To maximize apply the same procedure to its negative. Start $r$ at its vector of lower limits and allocate the remainder up to the upper limits, cheapest bin first. Call the result $r^*$. It maximizes $\sum r_j/(u_j+\lambda)$ for every $\lambda>0$, by exchanging mass from costlier to cheaper available bins. Ties are harmless.

For any feasible pair,

$$
t^2\le\left(\sum_j z_j(u_j+\lambda)\right)
       \left(\sum_j\frac{r_j}{u_j+\lambda}\right).
$$

Thus the minimum shifted mean is at least the supremum over positive $\lambda$ of $t^2/(\sum r^*_j/(u_j+\lambda))-\lambda$, with zero also a lower bound. Here is why it is exact.

* If $r^*$ places mass at least $t^2$ on zero costs, concentrate $z$ there proportionally. This attains zero.
* Otherwise take $\sqrt{z_j}$ proportional to $\sqrt{r^*_j}/(u_j+\lambda)$. Its affinity with $r^*$ varies continuously up to one at infinity. If it crosses $t$, take the crossing. Both inequalities are then equalities.
* At zero multiplier the limiting affinity is the square root of any positive mass at zero cost. If there is **no** such mass, use the normalized vector proportional to $\sqrt{r^*_j}/u_j$ on the positive costs. If its affinity $b$ already exceeds or equals $t$, scale that vector by $t/b$ and place the remaining squared norm in a zero-cost bin. This attains the bound in the limit $\lambda\downarrow0$. Otherwise the preceding crossing exists.

Each extremizer gives an explicit meter by the construction above. For a continuous score with binned observations, using the bin infima or suprema yields outer limits. Locations within a bin are unobserved and can be assigned near those extrema. The middle panel of the [figure](paired.png) instead uses the **same** midpoint score for both of its discrete meters.

## What perfect continuous calibration implies

Suppose the sign-corrected density is exactly $\varphi(y-2a)$, with $\varphi$ the unit normal. The full signed distributions have classical affinity $e^{-2a^2}=c$. The continuous analogue of the lower density for $C$ already integrates to one. Equivalently, Cauchy–Schwarz saturates in every measured region at the density level. Restoring a fair output sign on the symmetrized meter gives

$$
p_C(x)=\frac{[\sqrt{\varphi(x-2a)}-\sqrt{\varphi(x+2a)}]^2}{2(1-c)} .
$$

The finite proof extends by using densities relative to a common dominating measure for the effects on this finite span. The lower envelope is then pointwise almost everywhere. For $a\downarrow0$, $p_C(x)\to x^2\varphi(x)$ by differentiating the square roots. These are normalized densities, so convergence holds in total variation by Scheffé's lemma. The total variation between the readings for $C$ and $T$ is at most $\sqrt{1-t^2}$ by the affinity inequality and Cauchy–Schwarz on the sums and differences of square roots. It vanishes as $a^2/\sqrt6$. Thus ideal calibration for arbitrarily weak opposite probes forces the familiar absolute one-excitation distribution. A single nonzero strength leaves a third direction free.

This is a conditional derivation using measured vacuum shape, displacement scale, Hilbert overlaps and positive measurement effects. It does not give an individual outcome. If the probe means shrink to $\pm2a\sqrt\xi$ while the input overlap stays fixed, the forced mass is only $(1-e^{-2\xi a^2})/(1-e^{-2a^2})\to\xi$. More precise statistics at one setting cannot eliminate that physical freedom.
