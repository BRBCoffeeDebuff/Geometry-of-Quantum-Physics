# One unconditional bound for every weighting

[Reader](fivescores.md) · [Design](fivescores-check.md) · [Screen](fivescores-protocol.md)

**Visibility convention.** For compatibility, visibility loss acts inside the target device after the trusted qubit is supplied. The earlier classical measurement has access to that qubit before the loss. If instead both devices receive the same already depolarized state, the common input attenuation multiplies both predictions. It cannot restore exact compatibility at any nonzero attenuation factor when all equatorial inputs are tested. See [the distinction in 49Z](onebound-proof.md).

Use four independent uniformly chosen input directions $u=(\pm1,\pm1)/\sqrt2$ and an independent fair late choice of the two perpendicular axes $n$. Each outcome is assigned a sign $s$ and a predetermined weight $w\in[0,1]$, possibly different for each record and setting. Score
$$Y=2ws\,u\cdot n+1-\sqrt{1+w^2}.$$
Then **any** prior measurement on the qubit followed only by classical processing satisfies
$$E[Y]\le 1-1/\sqrt2.$$

As in [49U](sixrays-proof.md), work with a parent whose outcome determines the two hypothetical records. For a nonzero parent effect $p(I+h\cdot\sigma)$ the conditional mean input is $h_{xy}/2$, since the probes have zero mean and second moment $I_2/2$. Their conditional law uses the prior and the Born rule. The two signed weights have magnitudes $a,b$. Orthogonality and $|h|\le1$ bound the conditional mean score by

$$1+\tfrac12\left(\sqrt{a^2+b^2}-\sqrt{1+a^2}-\sqrt{1+b^2}\right).$$

The expression is nondecreasing in each magnitude, since for example $a/\sqrt{a^2+b^2}\ge a/\sqrt{1+a^2}$, with continuity covering zero. At $a=b=1$ it equals $1-1/\sqrt2$. Equality is possible whenever one magnitude is one and the vector points along the signed pair. No fair-sampling condition, symmetry of the observed flags or bound on the size of the message enters.

## Forecast and best weights in this family

With [49X rates](partialsigns-proof.md) and visibility $V$ the mean is
$$\sum_i r_i(1+w_i Vc_i-\sqrt{1+w_i^2}).$$
For $t=V c_i$ maximize the concave expression on $[0,1]$ at $w=\min(1,t/\sqrt{1-t^2})$, using one at $t=1$. The optimized term is
$$g(t)=\begin{cases}1-\sqrt{1-t^2},&0\le t\le1/\sqrt2,\\1-\sqrt2+t,&1/\sqrt2\le t\le1.\end{cases}$$
A single record can give contrast $5/8$, while a split vote gives $1/8$. This explains the very different weights. The simple fixed choices cost less than $10^{-6}$ in average score at the primary calibration. Optimization here is limited to this family and assumed channel. The validity of a bound does not by itself prove attainability for fixed flag rates.
