# 44K · Return to a measurable region

[First picture](region.md) · [Prior inequalities](region-protocol.md) · [Verification](region-check.md)

Let a phase $t$ act by an invertible measure-preserving flow $T_t$ with $T_tT_s=T_{t+s}$. Let $B$ be a measurable return event of positive finite invariant measure $\mu(B)$ and let $U$ be $\mu$ conditioned on $B$. A launch drawn from $P$ lies in $B$ initially. Write $R_P(t)=P(T_t x\in B)$ and $D_P=1-R_P$. A preparation with a uniform fraction $\eta$ means $P\ge\eta U$ as measures on all subsets. The leftover law may be singular.

## A chain and a density floor

The symmetric difference formula gives
$$
 D_U(t)=\frac{\mu(B\triangle T_t^{-1}B)}{2\mu(B)},\qquad
 D_U(t+s)\le D_U(t)+D_U(s).
$$
The two parts of the difference have equal measure. The triangle inequality and invariance give the second statement. No trajectory is inspected along the way. This is the [stationary chained inequality](region-protocol.md) in set form. It holds on any measurable phase space, even for an irregular set.

Both hits and misses under $P$ dominate the corresponding probabilities under $\eta U$. For any positive integer $k$,
$$
 \boxed{\eta\le R_P(t)+k[1-R_P(t/k)]}. \tag{1}
$$
Indeed $R_U(t)+k D_U(t/k)\ge1$. A known absolute uncertainty $\epsilon$ in each probability adds at most $(k+1)\epsilon$ to the right side of (1). The gain from larger $k$ is limited by precision.

For a squared characteristic law $R_P(t)=|E e^{itH}|^2$ with real bounded $H$, take $H'$ an independent copy. Then $D_P(t)=E[1-\cos t(H-H')]\le t^2\operatorname{Var}H$. If $\eta>0$,
$$
 D_U(t)\le k D_U(t/k)\le t^2\operatorname{Var}H/(\eta k).
$$
Thus $D_U(t)=0$ for every fixed $t$. If $P$ is also absolutely continuous with respect to $U$, its return is one everywhere. A nonconstant squared characteristic law therefore cannot be reproduced by any absolutely continuous preparation with a positive density floor. Finite variance suffices. If $R_P$ reaches zero, (1) alone rules out even a uniform fraction mixed with a singular residue. Without a zero, singular mass on a reference-null orbit could still contribute a nonconstant response. These qualifications matter.

## Same geometry, different answers

Translate an angle $x$ by $t$ on the circle and use $B=(-\pi/2,\pi/2)$. For $0\le t\le\pi$, the uniform preparation returns with probability $1-t/\pi$. Instead prepare density $\cos x/2$ with respect to $dx$ on $B$. Then
$$
 R_P(t)=\int_{-\pi/2}^{\pi/2-t}\cos(x)\,dx/2
       =(1+\cos t)/2 .
$$
Evenness and periodicity extend the law. This is the planar marginal of the known [qubit hemisphere construction](../Receivers/hemisphere-proof.md). The relative density $(\pi/2)\cos x$ reaches arbitrarily close to zero near the edges. It reproduces the one-unit balanced return. Taking independent copies and requiring every one to return gives $\cos^{2n}(t/2)$ at the price of supplying $n$ in advance. This example addresses one curve. It does not imply the joint law of [44I](thirdpath-proof.md).

For a mixture with fraction $\eta$ uniform and $1-\eta$ cosine, the right side of (1) at $t=\pi$ equals $\eta+(1-\eta)k\sin^2(\pi/2k)$, converging to $\eta$. At $0,\pi/2,\pi$ the two preparations agree exactly, hiding all of the difference. Removing the density floor is a real change in physical preparation, even though the reversible motion and readout are identical.
