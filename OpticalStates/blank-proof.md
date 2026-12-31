# 38C · Two obstructions to a universal probability from a temporal minimum

[Reader](blank.md) · [Literature and scope](blank-protocol.md) · [Verification](blank-check.md)

## 1. Model and claim

Use [33K](../ActionScale/overlap-proof.md), a single nondispersive real traveling channel without a DC mode. The real space $H=L^2(\mathbb R,dt)$ of action coordinates becomes a complex one-particle space with multiplication by $i$ given by the Hilbert transform $J$ and inner product $(x,y)+i(Jx,y)$, linear in the second slot. Here $(\, ,\, )$ is the real pairing. The coherent label $q$ is the causal half integral of the signed field divided by $\sqrt{\hbar}$. Thus $\|q\|^2$ is a dimensionless mean occupation. The wave conversion and positive-frequency vacuum are assumptions. The state on symmetric Fock space and the probability of a blank are
$$
|q\rangle=e^{-\|q\|^2/2}\bigoplus_{n\ge0}\frac{q^{\otimes n}}{\sqrt{n!}},
\qquad p(q)=\langle q|B|q\rangle,\qquad 0\le B\le I.
$$
One fixed instrument is used on every preparation. Fixed ancillary states, randomization and internal loss induce such an effect on the input. A separately transmitted settings label or discarding some outputs need not do so. Let $\Omega=|0\rangle$ be the vacuum. Write $P$ for real projection to times before zero and $Q=I-P$. These real projections are **not** complex mode projections.

Test the rule
$$
p(q)=\alpha\, e^{-\lambda E_c(Pq)},\qquad
0<\alpha\le1,\quad\lambda>0,\quad 0\le c<1 . \tag{1}
$$
Here $E_c$ is the two-continuation minimum of [38A, Eq. 2](earliest-proof.md), $c$ is the calibrated fraction of the oriented comparison and $\lambda$ is a prescribed gain. Ordinary attenuation corresponds to $\lambda\le1$. Section 2 excludes (1) for all of these values. Section 3 gives a test on just five states including vacuum for one calibration.

## 2. Causality and one dilation suffice

**Claim.** Suppose $p(q+h)=p(q)$ for every real future $h\in QH$ and every $q$. Suppose also $p(D_a q)=p(q)$ for all $q$ at even one fixed $a>1$, where $D_a q(t)=a^{-1/2}q(t/a)$. Then $B=\alpha I$, where $\alpha=p(0)$. This is a special case of the [known ergodicity argument](blank-protocol.md). Here is a direct proof.

* Coherent diagonals determine bounded operators. On any finite complex-dimensional subspace, multiply the diagonal by $e^{\|q\|^2}$ and expand in the complex coordinates and their conjugates. The absolutely locally convergent coefficients recover all occupation matrix entries by differentiation at zero. Finite tensors of this kind are dense.
* The Weyl displacement $W(h)$ sends $|q\rangle$ to $|q+h\rangle$ up to phase. Therefore $W(h)^*BW(h)=B$ for every future $h$. Also $D_a$ commutes with $J$ and preserves norm. Its second quantization $\Gamma(D_a)$ sends $|q\rangle$ to $|D_aq\rangle$. The same diagonal argument gives commutation of $B$ with $\Gamma(D_a)$.
* Only vacuum multiples are invariant under $\Gamma(D_a)$. On each time half-line the unitary logarithmic change of variable $q(t)\mapsto e^{s/2}q(\pm e^s)$ turns $D_a^k$ into translation by $k\log a$. Every matrix element tends to zero for $k\to\infty$, first by disjoint compact supports, then by density. This holds for the imaginary inner product as well, by testing against $Jx$. Products of matrix elements give the result on each positive tensor degree, then density gives it on their direct sum. Hence $B\Omega=\alpha\Omega$.
* The future coherent vectors span a dense **complex** subspace of Fock space. In one-particle space the real span $QH+JQH$ is dense. The past block $PJQ$ has dense range because its multiplier in log distance is $-\mathrm{sech}(\pi\xi)$, nonzero everywhere by [33I](../ActionScale/blind-proof.md). For the many-particle step take real mixed derivatives of unnormalized coherent vectors with labels $\sum_j t_jh_j$, $h_j\in QH$, at $t_j=0$. This generates all symmetrized products of real future labels. Complex linear combinations are dense in each tensor degree by the one-particle result.
* Finally $BW(h)\Omega=\alpha W(h)\Omega$ on that total family. Boundedness gives the claim.

The identities extend from smooth finite-energy inputs and smooth future perturbations by continuity. A bounded band of allowed preparations alone would not justify that extension. The cost in (1) is invariant under $D_a$, since $P,Q,J$ commute with it and the minimum uses the invariant norms and pairing. For a nonzero past the cost is at least $(1-c^2)\|Pq\|^2$. This contradicts constancy. The cases $\alpha=0$, $\lambda=0$ or the limiting infimum at $c=1$ give constant laws.

Remove the fixed scale symmetry and a fixed past quadrature window gives a nonconstant causal law. Remove causality and $\alpha(1-\lambda)^{\hat n}$ gives the whole-pulse exponential for $0\le\lambda\le1$, with the vacuum projector at unit efficiency. Replace one fixed event by the optimized squared affinity for a known pair and the [33K formula](../ActionScale/overlap-proof.md) applies. The claim presupposes standard coherent states and the quantum rule for effects. It neither excludes a classical processor with access to the wave label nor proves that nature follows (1).

## 3. A finite witness without the dilation premise

Choose a unit real future label $g$. Compare equal sign mixtures of $\pm\sqrt\mu\,g$ and $\pm\sqrt\mu\,Jg$. They lie in the **same complex mode**. No other mode carries a setting. Their difference of density operators, first minus second, on that mode is
$$
\Delta=2\left(|u_0\rangle\langle u_2|+|u_1\rangle\langle u_3|+\text{adjoints}\right),
\qquad
u_j=e^{-\mu/2}\!\!\sum_{n\equiv j\pmod4}\frac{\mu^{n/2}|n\rangle}{\sqrt{n!}} .
$$
Indeed the sign average removes odd number differences, and the quarter turn changes the sign exactly at difference two modulo four. A four-term Fourier sum gives
$$
p_j=\|u_j\|^2=\tfrac14[1+(-1)^je^{-2\mu}+2e^{-\mu}\cos(\mu-j\pi/2)] .
$$
Put $v=e^{-\mu}$ and split $u_0=\sqrt v\,\Omega+u'_0$. For orthogonal $x,y$, $|\langle x,By\rangle|\le\|x\|\|y\|/2$ by $\|B-I/2\|\le1/2$. For the vacuum column use $\|B\Omega-\alpha\Omega\|^2\le\alpha(1-\alpha)$ from $B^2\le B$. The triangle inequality therefore gives
$$
\boxed{|\mathrm{Tr}(B\Delta)|\le
4\sqrt{v p_2\alpha(1-\alpha)}+2\sqrt{(p_0-v)p_2}+2\sqrt{p_1p_3}.} \tag{2}
$$
This is an upper bound with no photon cutoff. At $\alpha=1$ it is sharp over unrestricted effects by projecting onto the positive part of the vacuum-complement compression of $\Delta$ and including the vacuum. The general bound can have slack.

Choose the normalized label for $t>0$ in fixed time units
$$
g(t)=\frac{t^{-1/2}}{\sqrt{w\sqrt\pi}}\exp[-(\log t)^2/(2w^2)] ,
$$
zero otherwise. Both $g$ and $Jg$ have finite drive energy since $g$ is smooth and rapidly decreasing and $J$ preserves the half-derivative norm. The two drives can have long tails. The first pair has $Pg=0$. For the second, the log spectrum of $g$ has squared modulus $w e^{-w^2\xi^2}/\sqrt\pi$. The past block above and [38A, Eq. 3](earliest-proof.md) give
$$
d=E_c(PJg)=\int_{\mathbb R}\frac{(w/\sqrt\pi)e^{-w^2\xi^2}}{\cosh^2(\pi\xi)+c^2/(1-c^2)}\,d\xi .
$$
Rule (1) predicts contrast $\alpha(1-e^{-\lambda\mu d})$. For $w=2$, $c=.5$, $\mu=.15$, $\lambda=1$ and $\alpha\ge.998$, $d\simeq.4555065970$. The predicted contrast is at least .06591194. Equation (2) gives at most .03296529 since $\alpha(1-\alpha)$ decreases on this interval.

Even coarse bounds suffice for the disproof. On $|\xi|\le1/4$ the Gaussian mass is $\mathrm{erf}(1/2)>.52$ and the denominator is below 2.1, so $d>.2476$. This alone gives a contrast above .036, already incompatible with (2). No time grid, unbounded set of probes or statistical confidence claim is needed for this mathematical contradiction.
