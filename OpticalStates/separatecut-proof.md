# An obstruction from three separated measurements

[Reader](separatecut.md) · [Prior work](separatecut-protocol.md) · [Checks](separatecut-check.md)

## Model

A trusted qubit arrives with no phase label. At the cut, a flagged part of an instrument retains only classical information $\lambda$. For a planar input with Bloch vector $u$, that part contributes
$$\int (1+h_\lambda\cdot u)P_\lambda(s\mid\theta)\,d\mu(\lambda)$$
to each observed probability. Here $\mu$ is half the trace measure of the instrument effects and $h$ is their planar Bloch density, $|h|\le1$ by positivity. The mass $c=\int d\mu$ is the probability of the classical branch at $I/2$. The other branch contributes nonnegative probabilities. No side channel, future setting dependence of the instrument or uncounted quantum memory is allowed.

For every $\lambda$, each pair marginal of the binary responses is independent of the other reader's choice. Shared entanglement prepared from the message is allowed, as are postquantum nonsignalling responses. Conditional nonsignalling is an architectural premise. Observing nonsignalling after averaging over messages alone would be insufficient.

**Claim.** For all phases and equatorial settings of the [fixed three-output channel](allcuts-proof.md), $c=0$. Thus the whole classical effect vanishes. Retaining one qubit and running the channel before separation suffices. The result concerns the weight of classical-only branches, with no lower bound on the size of coherence within each remaining branch.

## Agreement

Let $\phi=(-\pi/3,0,\pi/3)$ and define logical signs $Y_i(t)=(1,-1,1)_i s_i$ at the respective physical angles $t+\phi_i$. Requesting a setting modulo $\pi$ and reversing its answer after a half turn implements the correct target and preserves the early measure and marginal conditions. Adopt this convention for every branch.

At equal logical settings $t$, each of the six nonunanimous logical answers has input effect $5(I+n\cdot\sigma)/32$ for one of the six distinct unit vectors at $t+k\pi/3$ by [49U](sixrays-proof.md). Its rate is zero on $u=-n$. Consequently the conditional answer has zero probability almost everywhere except possibly where $h=n$. The distribution of $h$ under the finite measure $\mu$ has only countably many atoms.

Choose $t_0$ so no such atom coincides with any of the six directions at $t_0+j\pi/N$, for all integers $N\ge2$, $0\le j\le N$. This removes countably many possible origins. At all these nodes simultaneously the conditional logical answers agree almost surely, outside one $\mu$-null set.

## A chain without simultaneous incompatible readings

For distinct sites examine the joint distribution of a sign at node $b$ and another at $a$. Replace either site by the unused third site at the same node. In the resulting joint triple the two readings at that node agree with certainty by their marginal. Nonsignalling preserves the unaltered pair laws. These moves connect all six ordered placements, so the two-node law is independent of placement. Its disagreement probability $D_\lambda(a,b)$ obeys the triangle inequality by measuring three nodes at three distinct sites. The sign convention implies $D_\lambda(t_0,t_0+\pi)=1$. The sum of disagreements on any chain between them is at least one.

Take $b=a+\delta$ with $\delta=\pi/N$. For $s=\pm1$ the following two events have the same conditional probability $f_{\lambda,s}$ by the pair law and perfect copying at a repeated node.

| Logical settings | Logical answers |
|---|---|
| $(b,a,a)$ | $(s,-s,-s)$ |
| $(a,b,b)$ | $(-s,s,s)$ |

The sum over $s$ is $D_\lambda(a,b)$. At the common node $a$ the first answer is forbidden for the input $u=-n$ identified above. The complementary answer at common node $b$ is forbidden for $v=-R_\delta u$, with $R_\delta$ the planar rotation. Each corresponding *mixed* rate at its own input is
$$p_\delta=(1-\cos\delta)/64.$$
Indeed move the first site alone from its common node in either experiment. The rate is affine in the sine and cosine of the displacement by the single local projector. Nonnegativity and a zero at displacement zero kill the sine term. At $\pi$ the sign flips into a unanimous logical answer, whose effect is $I/32$.

The sum of the two rates for fixed $s$ dominates $\int(2+h\cdot(u+v))f_{\lambda,s}\,d\mu$. Since $|u+v|=2\sin(\delta/2)$, summing the bounds over signs and links yields
$$c\le\sum_{\rm links}\int D_\lambda\,d\mu
\le\frac{N(1-\cos(\pi/N))}{32(1-\sin(\pi/(2N)))}\sim\frac{\pi^2}{64N}.$$
Taking $N$ arbitrarily large proves the claim. All rates and angles are dimensionless. Neither continuity of hidden responses nor a joint distribution for incompatible measurements was used.

## Limits

A decoder seeing the three settings can evade the pair substitutions, as the [explicit trine scheme](trinecut-proof.md) does. Fixing the input removes the family of opposite-state zeros. Giving its label to the channel also removes the affine constraint. A finite list of settings fixed beforehand might hit atoms, so this proof alone does not certify a finite data set.
