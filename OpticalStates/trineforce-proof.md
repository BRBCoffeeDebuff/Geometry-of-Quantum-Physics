# From a triangle to all eight probabilities

[Reader](trineforce.md) · [Registration](trineforce-protocol.md) · [Tests](trineforce-check.md)

## Planar model

A preparation has coordinates $u$ in the unit disk. Three unit vectors $a,b,c$ denote questions. Binary answers $s_i$ have single means $R u\cdot a_i$ and pair means $C a_i\cdot a_j$, with $a_1=a,a_2=b,a_3=c$. Fix $C=1/2$. This is the largest isotropic value for independent local projections of shared disk arrows on any pair, since their two common-axis correlations sum to an expected dot product at most one. It is a constraint on the experiment.

The only unspecified moment $T(u;a,b,c)=E[s_1s_2s_3]$ is affine in $u$ and separately linear in each axis. For example, this is required if mixing planar questions with the same mean implements the same measurement even in a joint test, and reversing the question reverses the sign. No symmetry of $T$ is assumed. By sign expansion,
$$8p_s=1+R\sum_i s_i u\cdot a_i+C\sum_{i<j}s_i s_j a_i\cdot a_j+s_1s_2s_3 T.$$
Normalization and marginal consistency are automatic. Require all rates to be nonnegative. Maximize $R$, equivalently minimize the mean squared discrepancy $2(1-R)$ between a matching sign and the ideal answer $+1$ on a unit input.

## Upper bound

Put $a+b+c=0$ and $T=t+u\cdot w$ at these axes. Take signs with plus at $i$ and minus at the other sites, and use $u=-a_i$. Reverse all signs and the input in a second experiment. The two nonnegative expressions for $8p$ are
$$1+C/2-2R-a_i\cdot w\ \pm t.$$
Summing over the three sites and both signs gives $R\le1/2+C/4=5/8$. At equality every one of these expressions vanishes, at every rotated and ordered trine.

## A positive extension

Take
$$T_*=\tfrac3{16}u\cdot\big(a(b\cdot c)+b(c\cdot a)+c(a\cdot b)\big).$$
The coefficient can be found by trying this invariant tensor and requiring zero slope. With input opposite angle zero, all signs plus and questions at $0,\pi/3,-\pi/3$, vary the second question. The derivative of $8p$ is $\sqrt3(R/2-C+k)$ for coefficient $k$, so $k=C-R/2=3/16$.

For a positivity check absorb the signs into unit complex directions $z_i=s_i e^{\mathrm i\theta_i}$, put $B=\sum z_i$, $P=\prod z_i$, $x=|B|$. The vector in the triple contraction after absorbing signs is $P\bar B^2-2B$ by expansion of the dot products. The input-independent part of $8p$ is $(1+x^2)/4$. Its linear coefficient is $(4B+3P\bar B^2)/16$. Thus for every $|u|\le1$,
$$8p_s\ \ge\ (1+x^2)/4-(4x+3x^2)/16=(x-2)^2/16.$$
This construction uses only two-dimensional vectors and positive probabilities. The [direct quantum computation](allcuts-proof.md) gives exactly these coefficients.

## Uniqueness without assuming an invariant tensor

Subtract any two saturating solutions. Their difference in $T$ vanishes on the six listed inputs at every trine. Both probabilities have a minimum there, so their derivatives with respect to each dial separately also vanish, **holding the input fixed**. The moment difference and each such derivative are affine functions of the input. Vanishing on three noncollinear points makes each identically zero on the disk.

For fixed $u$ and for any $b,c$ separated by $120^\circ$, complete the trine with $a$. The moment difference as a linear functional of the first axis vanishes on $a$ and on its perpendicular by the derivative. Hence it vanishes for every first axis. For each fixed $b$ there are two linearly independent choices of $c$ completing that separation. Linearity in $c$ now suffices for all $c$. This proves uniqueness. In fact linearity in just two specified axes was used in this last step, along with differentiability in the one varied.

## What can fail

Remove separate linearity of the joint response while keeping linear singles and bilinear pairs. One admissible addition to $T_*$ is
$$\Delta T=\frac{a_x b_x c_x}{16}\prod_{s\ \mathrm{mod}\ \pm}\frac{(|\sum s_i a_i|^2-4)^2}{25}.$$
Each factor is at most one since $x\le3$. For the current sign class its factor is at most $(x-2)^2$ since $x+2\le5$. The positivity margin just proved covers the change. The product respects local sign reversal and does not affect proper marginals. It depends on a preferred axis, which was allowed. At three horizontal questions it changes the all-plus probability by 0.0003645.

The extremum and the local projection rules are independent assumptions. The result gives the complete ideal sign law under these assumptions. It is silent about the physical supply of the input, discreteness of signs, action and reset.
