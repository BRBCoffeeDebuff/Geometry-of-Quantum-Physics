# From power ambiguity to one complex time evolution

[Reader](twotimes.md) · [Checks](twotimes-check.md) · [Literature and protocol](twotimes-protocol.md)

## Exact statement

Let $V=\bigoplus_i E_i$ be a finite real sum of calibrated two-planes with projectors $P_i$. Set $U(t)=e^{tK}$ with real $K^\top=-K$ fixed. Take $\tau>0$ and require the [55W ambiguity](onepartner-proof.md) for the combined readings $P_i,Q_i(\tau)=U(\tau)^\top P_i U(\tau)$ on every input. Denote by $J_s$ the direct sum of quarter-turns with signs $s_i$.

If $\theta=\tau\|K\|_{\rm op}<\pi/2$, some $J_s$ commutes with $K$, and hence the trajectories admit the same complex structure at all times. Conversely such a $J_s$ supplies an entire circle of matching representatives for all times simultaneously.

Indeed 55W gives $J_s$ commuting with the combined readings. Thus $U(\tau)J_s U(\tau)^\top$ commutes with every path projector, so it is $J_r$ for another sign list. If $r_i=-s_i$, the diagonal block $U_{ii}$ anticommutes with a planar quarter-turn and therefore has trace zero. But the symmetric part of $U(\tau)$ is at least $\cos\theta\,I$ by the spectrum of the skew generator. So $r=s$. Now $K=\log U(\tau)/\tau$ by the principal logarithm and commutes with $J_s$.

With $J_s$ acting as $i$, $K$ is complex skew-Hermitian and $H=J_s K$ is self-adjoint in angular frequency units. The equation is $i\dot\psi=H\psi$. No choice of signs guarantees positive $H$. No physical energy, constant of action, collapse or single-system measurement law has been inferred.

For a fixed $K$ without a speed bound, the set of successful times either has measure zero or a common $J_s$ commutes with $K$. A positive-measure set implies one pair of signs satisfies $U(t)J_s U(t)^\top=J_r$ on a set with a finite accumulation point. Analyticity gives equality everywhere. Evaluate at zero and differentiate there. This is an exact statement for times chosen independently from an absolutely continuous distribution, without a finite-precision guarantee.

## Sharp failure at the boundary

For four paths let $D=\operatorname{diag}(1,-1)$ and

$$
B=\frac1{\sqrt3}
\begin{pmatrix}
0&1&1&1\\
-1&0&1&-1\\
-1&-1&0&1\\
-1&1&-1&0
\end{pmatrix},\qquad K=B\otimes D.
$$

Direct multiplication gives $K^\top=-K$, $K^2=-I$, $U(t)=\cos t\,I+\sin t\,K$. At $\pi/2$ the common positive $J$ is transported to $-J$, leaving every power blind to the input rotation. No $J_s$ commutes with $K$ since each pair of signs would have to be opposite on the complete graph. In particular no universal common phase is valid over time. At $\pi/4$ take $a=(e_1+B^\top e_1)/\sqrt2$. For $a\otimes(1,0)$ and $a\otimes(0,1)$ the first-path powers are one and zero respectively. This is a real wave example, without an assumption of optical symplectic dynamics.

## Approximate certified sign

Fit $Q_i$ from powers and select a sign $J=J_s$. Use Frobenius norms for

$$
D_J=\left(\sum_i\|[Q_i,J]\|_F^2\right)^{1/2}.
$$

If $\theta<\pi/2$ and $D_J<2\sqrt2\cos\theta$, the maximum oscillation amplitude of any path power along an input phase circle at time $t$ satisfies

$$
M_J(t)\le\min\left(\tfrac12,\frac{|t|}{2\tau}\frac{\theta}{\sin\theta}D_J\right)
$$

using the continuous value at zero.

Put $C=U(\tau)J U(\tau)^\top$. Its diagonal blocks are $a_i L$ for a fixed planar quarter-turn $L$, $|a_i|\le1$. The sum of squared commutators above counts every off-diagonal block twice, hence $D_J^2=4\sum_i(1-a_i^2)$. Choose $J_r$ by the signs of $a_i$ with ties arbitrary. Then

$$
\|C-J_r\|_F^2=4\sum_i(1-|a_i|)\le D_J^2.
$$

If some $r_i=-s_i$ the corresponding diagonal block of $U(\tau)J-J_rU(\tau)$ is up to sign $U_{ii}L+LU_{ii}$. Its Frobenius norm is at least $\sqrt2|\operatorname{tr}U_{ii}|\ge2\sqrt2\cos\theta$, a contradiction. Thus $\|[U(\tau),J]\|_F\le D_J$.

In a complex eigenbasis of $K$, the commutator entries carry factors $i(\omega_a-\omega_b)$ or $e^{i\tau\omega_a}-e^{i\tau\omega_b}$. Since $|\tau(\omega_a-\omega_b)|\le2\theta$, their absolute ratio is bounded by $\theta/(\tau\sin\theta)$ whenever nonzero. Therefore $\|[K,J]\|_F\le D_J\theta/(\tau\sin\theta)$. Integrate the derivative of $U(t)J U(t)^\top$ and use the [55V amplitude formula](invisibleturn-proof.md). Commutation with a projection retains only off-diagonal blocks of the skew difference, which cannot increase its Frobenius norm. No estimate above needs a sign chosen before the fit if all fitted power matrices are covered simultaneously.
