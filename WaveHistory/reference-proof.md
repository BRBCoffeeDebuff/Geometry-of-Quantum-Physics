# 27T · A sorting basis that fixes two marginal weights

[Reader first](reference.md) · [Credit and comparison](reference-protocol.md) · [Numerical and laboratory checks](reference-test.md)

## What must be available

Let $\mathcal H$ be the complex wave space. The unknown meter assigns a probability measure $P_f$ to each nonzero ray represented by $f$, including failures. The inner product is antilinear in its first slot. Fix a two-dimensional reference with path and sum/difference axes $Z,X$ (Pauli matrices). Use these assumptions.

1. **States and controls.** For arbitrary nonzero $u,v\in\mathcal H$ with $s=\|u\|^2+\|v\|^2$, the joint vector $(|0\rangle u+|1\rangle v)/\sqrt s$ can be prepared, with the indicated linear changes of basis. On the wave side one may choose the meter $M$ or a pair-specific orthogonal sorter $B$ on the occupied span. The reference axes and sorter have complete binary tags in the rank-two case. A zero vector has no identified branch. Nothing is assumed about the probability of any nonzero sorting branch.
2. **Pure-reference calibration.** For a known nonzero two-component state $b$, the signed mean of $A\in\{Z,X\}$ is $b^\dagger A b/(b^\dagger b)$. This is a genuine probability input on the reference. It may be obtained conditionally by [26T](../Fields/steering-proof.md), with the additional sources and rotational assumptions there. We do not assume this formula on a mixed or entangled marginal.
3. **Conditional preparation in both directions.** At the sorter, each identified wave result prepares the reference ray obtained by contraction with that basis bra. For each of the two reference axes its conditional mean agrees with direct calibration. At the meter, the identified reference outcomes prepare the corresponding contracted wave rays, with the same full meter response as when directly prepared. Only positive probability cells require conditional laws. These are setting-specific conditional statements, with no assumption about which event occurs first in time.
4. **Common totals.** For each reference choice its sign probabilities agree between $B$ and $M$. The meter marginal agrees between $Z$ and $X$. Use all launches. The full version of no-signalling also requires the sorter marginal to agree between axes. The proof will not need this last equality.

**Claim.** With the controls for every pair, the meter has one positive operator-valued measure $F$, with $P_f(E)=\langle f,F(E)f\rangle/\|f\|^2$. Both tag weights in the meter experiment are fixed. The reference disk of [27S](fringe-proof.md) then follows. This is a conditional route to an established measurement theorem. It does not derive a single outcome or a state-update map.

## One sorter, two identical predictions

First suppose the occupied wave span has dimension two. In an orthonormal basis of that span let $R$ have rows the coordinates of $u,v$, respectively, divided by $\sqrt s$. Thus $\operatorname{tr}R^\dagger R=1$. For $A=Z,X$ **define two numbers geometrically**, without yet assigning them to observed means,

$$
m_A=\operatorname{tr}(R^\dagger A R),\qquad K_A=R^\dagger(A-m_A I)R.
$$

Both $K_A$ have trace zero. Each is Hermitian and is therefore a real three-vector times the three Pauli matrices. Take a unit vector $d$ perpendicular to both coefficient vectors, choosing any common perpendicular in degenerate cases. In the orthonormal eigenbasis $\eta_\pm$ of $d\cdot\sigma$ both matrices have zero diagonal, since the expectations are the coefficient vectors dotted with $\pm d$. This is the two-dimensional case of [simultaneous zero-diagonal reduction](reference-protocol.md#nearest-prior-results).

Use **conjugated** basis columns $\bar\eta_\pm$ as the sorter kets in the wave coordinates. The contracted reference vectors are $b_\pm=R\eta_\pm$. Hence for each $A$ and each branch

$$
0=\eta_\pm^\dagger K_A\eta_\pm=b_\pm^\dagger A b_\pm-m_A\|b_\pm\|^2 .
$$

Both branches predict the very same reference mean $m_A$. By total probability the mean on the sorter setting equals $m_A$, even if one branch never occurs or its frequency depends on the reference choice. Marginal independence transports the two means to the meter setting. In particular

$$
\Pr(+\mid Z,M)=\frac{\|u\|^2}{s},\qquad
\Pr(+\mid X,M)=\frac{\|u+v\|^2}{2s}.
\tag{1}
$$

The first is obtained from $m_Z=(\|u\|^2-\|v\|^2)/s$, the second from $m_X=2\operatorname{Re}\langle u,v\rangle/s$. With balanced norms and overlap phase aligned these give exactly the contrast and path weights of 27S. For a rank-one coefficient matrix all nonzero contracted reference vectors already lie on the same ray. One can use the occupied wave ray as a single sorting branch. If a vector or a sum is zero, (1) assigns zero probability to that branch. For dependent $u,v$ the parallelogram below follows anyway from ray invariance.

There is a real physical requirement on the sorter. With $R=\operatorname{diag}(\sqrt p,\sqrt{1-p})$, $0<p<1$, the two coefficient vectors point along $Z,X$. The sorter must use the remaining $Y$ direction. A strictly real orthogonal basis in these coordinates cannot do this. Demanding equal conditional means for **all three** axes in a single orthogonal sorting would require identical pure reference states. The invertible $R$ maps the two independent columns to independent vectors, so this fails whenever the span has dimension two. A second sorter can handle a different pair of axes.

## The shorter consequence of the stronger premises

For a fixed measurable meter event $E$ write $Q(f)=\|f\|^2P_f(E)$, $Q(0)=0$. The two expressions for its unconditional probability, using (1) and the conditional ray laws, give

$$
Q(u+v)+Q(u-v)=2Q(u)+2Q(v).
\tag{2}
$$

This is the familiar parallelogram argument, compare [Cavendish, Postulates PL and SMQC, Theorem 1](https://arxiv.org/pdf/2610.22823). In that comparison the weighted mixture is supplied. Here the sorter and pure-reference responses supply its weights. By definition $0\le Q(f)\le\|f\|^2$ and $Q(cf)=|c|^2Q(f)$.

For completeness $B(u,v)=[Q(u+v)-Q(u-v)]/4$ is real, symmetric and satisfies $B(u+w,v)+B(u-w,v)=2B(u,v)$ by (2). Taking $w=u$ gives doubling, hence the midpoint identity gives additivity. Local boundedness follows from the norm bound on $Q$. Thus $B$ is real bilinear. Since $B(iu,iv)=B(u,v)$, $B(u,v)-iB(u,iv)$ is a Hermitian form linear in its second slot with diagonal $Q$. Positivity gives Cauchy–Schwarz and a norm bound of one. Riesz representation produces a unique positive contraction $F(E)$. Normalization gives $F(\Omega)=I$. Scalar countable additivity for each input gives weak countable additivity by polarization, with the scalar series for off-diagonal elements absolutely convergent by Cauchy–Schwarz. Thus the effects form a single POVM even on an infinite-dimensional mode.

For each event, the two-by-two Gram matrix of $u,v$ with $F(E)$ inserted is positive. Its diagonal and real off-diagonal give precisely the [two conditional means in 27S](fringe-proof.md#price-in-standard-theory) by the identified joint cells. The disk and full affinity bound follow. No independent angular postulate or assumption on the states after the unknown meter is needed here.

## Fixing a particular coordinate meter

A POVM could report a fair coin on every wave. The above does not identify which measurement is present. For the [27R](gain-proof.md) input family retain its independent scale, linear mean and minimum noise on an open interval. Now affinity forces the Gaussian calibration there by 27R. For calibrated positive translates $g_y,g_z$ the complex measure $\langle g_y,F(dx)g_z\rangle$ has density $k(x)$ bounded in modulus by $g_y(x)g_z(x)$. Indeed positivity bounds the matrix of measures on every set. The off-diagonal measure is absolutely continuous by this bound, and the density matrix is positive almost everywhere by testing a countable dense set of complex two-vectors. Failure labels with both diagonal probabilities zero give zero cross terms too.

Normalization gives $\int k=\langle g_y,g_z\rangle=\int g_y g_z$. Equality of real parts forces $k=g_y g_z$ almost everywhere. For every event all matrix elements between the calibrated vectors therefore equal those of ordinary multiplication by its indicator. Their [dense span](gain-proof.md#from-one-interval-of-readings-to-a-mode) and boundedness give equality on the entire prepared mode. This direct saturation argument avoids an extra mixture or calibration axiom on narrow pulses. A finite list still leaves the [reflection counterexample](gain-proof.md#failure-of-extrapolation-even-from-finitely-many-perfect-curves).

## Logical costs and alternatives

* The apparatus has two binary reference settings and two system choices **for each pair**. The reference is the same, but an arbitrary coherent input and the accompanying change of basis in its wave span are costly. No finite set of trials gives the universal statement.
* Alternatively, on each complex two-plane the [26T paired rotations](../Fields/steering-proof.md) without using pole calibration already imply the [26S affine conclusion](../Fields/square-proof.md#assumptions-and-result) for any Borel event response. An affine function on the Bloch sphere is the expectation of a Hermitian two-by-two matrix. Thus (2) holds on that plane. Running this on every plane gives (2) globally and the same conclusion. This route needs the rotational steering orbit on every plane. Perfect poles would further specify a particular projective readout.
* The older [27Q](intersect-proof.md) uses positive-sum inputs, no supplied tag law and an angle bound. This calculation uses stronger bidirectional controls and calibrated reference probabilities in exchange for dispensing with that bound. Neither derivation is a consequence of spacelike separation by itself. The [broken controls](reference-test.md) isolate the two conditional identifications.
* For a single pair, only (1) and one instance of (2) follow. Unknown outcomes elsewhere remain unknown. Even the global conclusion leaves occurrence of each record, its persistence and any flow of action without a dynamical account.
