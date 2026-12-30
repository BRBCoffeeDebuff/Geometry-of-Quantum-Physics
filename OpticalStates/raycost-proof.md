# 43W · Ray symmetry from balance and minimum average cost

[Physical idea](raycost.md) · [Literature](raycost-protocol.md) · [Checks](raycost-check.md)

## Gauge-independent observable

Use uniform probability measure throughout. Let $n$ be the input Bloch vector and $f:S^2\to S^2$ a smooth map of preparation settings. The output projector is $P(n)=(I+f(n)\cdot\sigma)/2$ with Pauli matrices $\sigma$. The normalized two-component input $g$ gives $n=(2\operatorname{Re}\bar g_1g_2,2\operatorname{Im}\bar g_1g_2,|g_1|^2-|g_2|^2)$. Uniform $g$ gives uniform $n$. Use the two-input cost of [43V](ballflow-proof.md) on the **matrix components** of $P$, with the squared Hilbert–Schmidt norm. This replacement changes the operational statistic. It does not treat the Fourier powers as outcomes of the former vector meter.

For a Bloch axis $a$ and an initial $n$, vary one phase so the input follows $R_a(t)n$. The other phase produces the opposite rotation. On a periodic matrix curve $H(t)$,

$$
 \sum_k |k|\|\widehat H_k\|^2 =
 \iint \frac{\|H(t)-H(s)\|^2}{4\sin^2((t-s)/2)}
 \frac{dt\,ds}{(2\pi)^2}.
$$

This follows from Parseval and the squared norm of a finite geometric sum. For projectors the numerator is $2(1-\operatorname{tr}P_t P_s)$. Thus the summed cost $C$ can be determined from pairwise comparisons, with the near-diagonal region requiring resolution and noise control. Equivalently, double the one-axis average. Since $\|\Delta P\|^2=|\Delta f|^2/2$, this leaves exactly the one-axis cost of the Bloch vector.

## Conditional theorem

Let $w_l$ be the total squared $L^2$ norm in degree $l$ of the ordinary spherical harmonics of $f$. Let $b=|\int f|$ and $H=\sum_{l\ge2}w_l$. Then $\sum w_l=1$ and $w_0=b^2$. Rotation about a given axis has weights $-l,\ldots,l$ once each. Averaging over axes gives a rotation-invariant operator. By irreducibility its eigenvalue is the trace divided by $2l+1$. Equivalently apply the $(l,l)$ case of [43V](ballflow-proof.md) and the projector factor $1/2$. Thus

$$
 C=\sum_{l\ge0}\frac{l(l+1)}{2l+1}\,w_l
 \ \ge\ \frac23(1-b^2)+\frac8{15}H . \tag{1}
$$

The coefficients increase strictly, with $a_1=2/3$ and $a_2=6/5$. For **balance** $b=0$, $C=2/3$ precisely when $f(n)=Mn$. Continuity upgrades the harmonic expansion from almost everywhere. Unit norm then forces $M^TM=I$. Every such orthogonal transformation works and preserves $\operatorname{tr}P(n)P(m)=(1+n\cdot m)/2$. Proper rotations are unitary in ray space. A reflection of the second coordinate corresponds to complex conjugation, supplying the other component of $O(3)$. Setting $b=0$ alone is weaker than preserving the entire uniform measure. Purity is essential. A constant maximally mixed output is balanced at zero cost if mixed states are admitted.

For a quantitative statement let $Mn$ be the first projection, $M=3\int f(n)n^T$, and $\epsilon=b^2+H=\int|f-Mn|^2$. Since $\int|v\cdot n|=1/2$ for unit $v$, $\|M\|_{\rm op}\le3/2$. Set $B=M^TM-I$. By rotational fourth moments,

$$
 \frac{2\|B\|_F^2+(\operatorname{tr} B)^2}{15}
 =\int(n^TBn)^2
 \le (5/2)^2\epsilon .
$$

Indeed $\big||Mn|-1\big|\le|Mn-f|$. A closest orthogonal matrix $O$ from the singular value decomposition satisfies $\|M-O\|_F^2\le\|B\|_F^2$, since $|s-1|\le|s^2-1|$ for every singular value $s$. Orthogonality of harmonic degrees gives

$$
 \int|f-On|^2\le \frac{133}{8}\epsilon,\qquad
 \epsilon\le b^2+\frac{15}8\left[C-\frac23(1-b^2)\right].
$$

The constants are sufficient. No sharpness or pointwise control is claimed.

## Degree and invertibility fail to fix the scale

In the same two-mode coordinates replace $(x,y)$ by $(\lambda x,y)$ followed by normalization, $\lambda\ge1$. As a map of *known settings* this is an orientation-preserving Möbius diffeomorphism. Implementing it as a filter on unknown inputs would require accounting for failed transmissions. With $a=\lambda^2$, $r=|y|^2$ uniform, the new share is $r'=r/[a+(1-a)r]$. The axial mean is

$$
 \bar z=1-2\left(\frac{a\log a}{(a-1)^2}-\frac1{a-1}\right)
$$

with continuous limit zero at $a=1$. It tends to one. The map is conformal by stereographic scaling, so its squared differential is twice its area Jacobian. Its integrated squared gradient $E=\sum l(l+1)w_l$ is exactly two, independent of the squeeze. As $a_l^2\le l(l+1)$, Cauchy-Schwarz yields $C\le\sqrt{E(1-b^2)}\to0$. The infimum is zero even among smooth degree-one bijections. Only constants can attain zero, so the infimum in that class is unattained.

For comparison, in height and longitude coordinates the twist $(z,\phi)\mapsto(z,\phi+\beta z)$ preserves area. From the metric $dz^2/(1-z^2)+(1-z^2)d\phi^2$, the squared gradient is $2+\beta^2(1-z^2)^2$ and $E=2+8\beta^2/15$. The twist is nonlinear at any nonzero $\beta$, so (1) gives a strict penalty. At heights $\pm t$ and common initial longitude the output overlap is $(1-t^2)\cos^2(\beta t)$.
