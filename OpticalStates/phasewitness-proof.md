# Two shifted arcs and a mean energy limit

[Explanation](phasewitness.md) · [Literature](phasewitness-protocol.md) · [Checks](phasewitness-check.md)

## An observable version

Use [46W's conserved moving storage](randomstrength-proof.md) with total $\lambda=H/E\ge0$, normalized time $u$, fractions $X_k(u)$, two rows $Y_r=\sum_k c_{rk} X_k$ and distinct unit columns $c_k$ on the closed quarter circle. Include spill with column 0. On a fresh basis preparation $j$, let $v$ be the normalized state in a sector after capture. The same capture and unperturbed motion apply for both rows. The local operators describe the undisturbed storage in its interaction picture. Require a true coherent switch applying $I$ on one arm and $U_r(1,0)$ on the other, where
$$
 \partial_u U_r(u,w)=itY_r(u)U_r(u,w),\qquad q=\pi/2,\quad t=q\lambda.
$$
The switch starts in $(|0\rangle+|1\rangle)/\sqrt2$. Remove the expected relative phase $a_r=q c_{rj}$ and test the minus port. No optical retrieval enters. In this sector
$$
 p_r=\tfrac14\|(U_r-e^{ia_r})v\|^2=\sin^2(\alpha_r/2),\quad
 \alpha_r=\arccos\Re\langle e^{ia_r}v|U_r v\rangle.
$$
This identity is the ordinary Born probability. The actual experiment observes the average $p=\mathbb E[(p_1+p_2)/2]$ over a uniform label and its sector law, with one independent uniformly random row per launch. It does not resolve sectors or compare two outcomes on one system.

Assume $\mathbb E\lambda\le1+\delta$ with $\delta\ge0$. Define
$$
 D=\mathbb E|\lambda-1|,\quad
 M=\mathbb E\left[\lambda\int_0^1(1-\langle v|X_j(u)|v\rangle)du\right],
 \quad\gamma=1-\max_{j\ne k}c_j\cdot c_k,\quad \kappa=1-1/\sqrt3.
$$
Both $D$ and $M$ are in units of the target energy. With $x_+=\max(x,0)$,
$$
 \boxed{\displaystyle p\ge\frac12\sin^2\left[\frac q2
 \max\left\{0,\frac{D-\delta}2,\ \kappa\gamma M-\delta\right\}\right].} \tag{1}
$$
This uses no bound on the sector dimension or maximum total. The two coordinates need no actual zero labels. Zero failure at $\delta=0$ therefore fixes both the amount and receiver almost everywhere on each named input. For a common isometric capture the joint spectral subspaces are orthogonal, giving the usual mixture on coherent inputs. The measurement itself is a basis test and does not verify fidelity of a readout.

## Derivation

Write $m_r=\int\langle v|Y_r(u)|v\rangle du$, $L=1-c_j\cdot m$. The joint simplex gives $0\le L\le1$, $L\ge\gamma\int(1-\langle X_j\rangle)du$ and $\sum_r Y_r^2\le I$. On the real unit sphere compare the two curves
$$
 e^{ia_r(1-u)}U_r(1,u)v
$$
to their endpoint $v$. The rotation in this expression is a mathematical change of frame. Their starting angles to $v$ are $\theta_r=\arccos\Re\langle v|e^{ia_r}U_r(1,0)v\rangle$. Differentiating the lower time endpoint puts $(a_r+tY_r(u))$ directly on $v$. Summing squared lengths and using Cauchy–Schwarz gives
$$
 \|\theta\|_2^2\le \sum_r\int\|(a_r+tY_r)v\|^2du
 \le q^2[(1+\lambda)^2-2\lambda L].
$$
The ideal starting angles are $2a_r\le\pi$. By the spherical triangle inequality and $\|2a\|_2=2q$,
$$
 \|\alpha\|_2\ge q\left[2-\sqrt{(1+\lambda)^2-2\lambda L}\right]_+
 \ge q[1-\lambda+\kappa\lambda L]_+ . \tag{2}
$$
For the last inequality only $\lambda(1-\kappa L)<1$ needs checking. Squaring the comparison of the root with $1+\lambda-\kappa\lambda L$ reduces, for $\lambda L>0$, to $\kappa(1+\lambda)-\kappa^2\lambda L/2\le1$. The left side increases in $\lambda$ and at $\lambda=1/(1-\kappa L)$ increases in $L$ to 1 at $L=1$. The zero cases follow directly. This argument allows noncommuting motion across time.

Set $b=[1-\lambda+\kappa\lambda L]_+\in[0,1]$. If needed shrink the two angles proportionally down to norm $qb$ to lower their probabilities. Since $\sin(x/2)/x$ decreases up to $\pi$, $p_1+p_2\ge\sin^2(qb/2)$. This last function is convex in $b$ on $[0,1]$ since $q=\pi/2$. Jensen gives the same expression at $\mathbb E b$. Finally
$$
 \mathbb E b\ge\mathbb E(1-\lambda)_+\ge(D-\delta)/2,\qquad
 \mathbb E b\ge1-\mathbb E\lambda+\kappa\mathbb E(\lambda L)\ge\kappa\gamma M-\delta .
$$
This proves (1). Ideal equality makes the mean cap sharp. A nonzero slack can conceal extra energy in an unmonitored body.

## How much resolution is really lost?

For equally spaced labels let $d\ge3$, $\Delta=\pi/[2(d-1)]$ and $\gamma=1-\cos\Delta$. Keep $\lambda=1$ on every input. End labels are ideal. Every interior label keeps $1-r$ and places $r/2$ on each neighbor, stationary, $r=.2d/(d-2)$. Such levels with orthogonal tags are permitted. Then $M=.2$, and the effective column is $(1-r\gamma)c_j$ since the two neighbors average to $c_j\cos\Delta$. Thus
$$
 p=\frac1{2d}\sum_{j\ {\rm interior},\,l=1,2}\sin^2(qr\gamma c_{lj}/2)
 \le\frac{q^2r^2\gamma^2(d-2)}{8d}.
$$
The lower bound in (1) has the same order $\gamma^2$ at fixed $M$, hence $d^{-4}$ as $d$ grows. This is a real limitation for these two fixed profiles and this dark-port observable. It is not a lower bound on all instruments. A single nonnegative profile also loses identifiability with spill, since a smaller coefficient can be replicated with a diluted larger one. A new spatial pattern can change the conclusion.
