# The sharp 19/32 ceiling for three physical receiver groups

[Reader](pairpay.md) · [Checks](pairpay-check.md) · [Literature and protocol](pairpay-protocol.md)

Use [the registered aligned state](pairpay-protocol.md). Both photons occupy the same single-particle mode. Every passive unitary followed by grouping induces one qubit POVM $E_i$, $i=1,2,3$, by compressing the group projections to the two incoming modes. The conditional probability of delivering both to group $i$ is $p_i^2$ for $p_i=\langle E_i\rangle$ by [52D](pairmixer-proof.md). Conversely a single-particle isometry with blocks $\sqrt{E_i}$ implements any such POVM with vacuum ports. A switch rotates the three labels, so one setting suffices for the proof.

The success functional is a sum of squares of linear forms with nonnegative coefficients. It is convex. A maximum on this compact convex set occurs at an extreme point. A full-rank effect and any other nonzero effect allow a small positive multiple of the latter to be shifted either way between them, contradicting extremality. A single identity effect gives $1/2$. Every remaining nonzero effect at an extreme point has rank one.

### A constant term and a directional term

Use Bloch coordinates $E_i=w_i(I+u_i\cdot\sigma)$ where $u_i=(v_i,z_i)$ is unit, $v_i$ planar, $0\le w_i\le1/2$, $\sum w_i=1$, $\sum w_i u_i=0$. A zero effect may be given any unit direction. The signal has Bloch vector $(\sqrt3 n_\theta/2,1/2)$ where $n_\theta=(\cos\theta,\sin\theta)$. Define $r_i=1+z_i/2$, $a_i=w_i r_i$ and let $e_i$ be the three equally spaced planar label vectors. Thus $\sum a_i=1$ and
$$
p_i=w_i(r_i+\sqrt3\, v_i\cdot n_\theta/2).
$$
For each group the correct half of the six directions has indicator average $1/2$, first moment $e_i/3$ and matrix second moment $I_2/4$, all divided by six. Expanding the squared likelihood gives
$$
P=\sum_i w_i^2 A(z_i)+\frac1{\sqrt3}\sum_i w_i v_i\cdot(a_i e_i),
\qquad A(z)=\frac{11}{16}+\frac z2-\frac{z^2}{16}.
$$
Since $A$ is positive on $[-1,1]$ and $w_i\le1/2$, the first sum is at most $11/32-Z/32$ for $Z=\sum w_i z_i^2$.

### Why the third exit cannot help

Write $\operatorname{Var}_w$ for mean square distance to the weighted mean. Center the vectors $a_i e_i$ since $\sum w_i v_i=0$. The directional term is at most $\sqrt{(1-Z)D/3}$ with $D=\operatorname{Var}_w(a_i e_i)$. It suffices that $D\le 3/16+Z/32$. Here is a direct triangle proof.

Let $d=1/2-\sum w_i^2\ge0$ and $p=w_1w_2w_3$. Then $d\le9p/2$. To see it put $x_i=1-2w_i\ge0$, $\sum x_i=1$. With $s=\sum_{i<j}x_i x_j$ one has $d=s/2$, $8p=s-x_1x_2x_3$, and $s\ge9x_1x_2x_3$ by the reciprocal sum inequality or continuity.

The chord formula gives $|a_i e_i-a_j e_j|^2=3(a_i+a_j)^2/4+(a_i-a_j)^2/4$. In the first part use $a_i+a_j=1-a_k$ on the remaining index. Hence
$$
D=\tfrac34\left[\tfrac14+\tfrac d2-p(2\textstyle\sum_i r_i-\sum_i w_i r_i^2)\right]
+\tfrac14\operatorname{Var}_w(a_i).
$$
Now $\sum_i r_i=2+\sum_i x_i r_i\ge5/2$ and $\sum_i w_i r_i^2=1+Z/4\le5/4$. The parenthesized quantity is at least $15/4$, so the first term is at most $3/16-d/4$. For the other term,
$$
\operatorname{Var}_w(a_i)\le\sum_i w_i(a_i-1/2)^2
\le 2\sum_i w_i(1/2-w_i)^2+\tfrac12\sum_i w_i^3 z_i^2\le d+Z/8.
$$
This proves the claimed estimate. Since $(1-Z)(3/16+Z/32)\le3/16$, the directional term is at most $1/4$. Adding yields $P\le19/32$.

### Equality and scope

Take two weights $1/2$, both $z_i=0$, with opposite planar axes along $e_1-e_2$ and its negative. This saturates both terms. The balanced mixer's relative direction is $-30^\circ$ if the labels are at zero and $120^\circ$. The other switch reverses both axes. Direct substitution gives split probability $5/16$. At an extreme optimum positivity of $A$ forces each nonzero weight to equal $1/2$. Additional ports within each group are immaterial.

A shared random choice of apparatus cannot raise the ceiling. Failed detections without spurious counts cannot create a whole correct pair. A nonlinear phase in the input, a later active regrouping of distinct arrivals, or conditioning on successful registration changes the comparison. Unrestricted joint control attains $1/2+\sqrt6/6$ by the [bunched Fourier isometry](pairmixer-proof.md). This is optimal since the correct whole events are a subset of possible correct reports.
