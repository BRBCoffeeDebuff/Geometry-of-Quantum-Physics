# 59H · A uniform pilot and the sharp error exponent

[Reader](unequalport.md) · [Checks](unequalport-check.md) · [Literature and protocol](unequalport-protocol.md)

### Setup

Use the same nonnegative likelihood amplitudes $L_{yi}$ for every input. Here $L$ denotes amplitude, so that the likelihood in [59E](anyinput-proof.md) is $L_{yi}^2$. Each column has unit norm and all distinct column inner products equal $C$. Write $Q(p)$ for expected squared share movement, $D(p)=1-\sum p_i^2$, $S_p=(1-C)D(p)-Q(p)$ for the saving over occasional revelation, and $W_0$ for the [59G score](unusedport-proof.md) on the uniform preparation. For $m\ge3$,
$$
S_p\le \min\{(1-C)D(p),\ m\sqrt{352 W_0}\}.
$$
The constants are deliberately loose. The exponent $1/2$ is sharp already at fixed positive shares for $m=3$. The preparation may be used for interpreting the report and setting the final splitter. Changing the meter itself invalidates the comparison.

### Why the exponent cannot be one

For $0<C<1$ and small positive $t$ set
$$
a=\sqrt C e^t,\quad b=\sqrt C e^{-t},\quad
h=\sqrt{1-b^2},\quad g=(C-b^2)/h .
$$
Use these four rows of amplitudes,
$$
(a,b,b),\quad(\sqrt{1-a^2},0,0),\quad(0,h,g),\quad(0,0,\sqrt{1-b^2-g^2}).
$$
At zero this is the reference. For sufficiently small $t$ the roots are real. The columns have pair products $ab,ab,b^2+hg$, all $C$. The third row restores the lost overlap of the second and third columns without an appreciable risk of confusing their labels.

For $p=(p_1,p_2,p_3)$ positive let $B=\sum p_i^2$. A row $u$ contributes $r-\sum p_i^2u_i^4/r$ to mean residual uncertainty with $r=\sum p_i u_i^2$. This is zero on singleton rows and $O(t^2)$ on the third row. Differentiation of the first row gives
$$
S_p=2Ct[2p_1(1+B-2p_1)-(1-B)]+O(t^2).
$$
At $(.20,.75,.05)$ and $C=1/2$ the coefficient is $0.087$. Directly on the equal-input pilot the first and third rows give
$$
W_0=\frac{2 b^2}{a^2+2b^2}\frac{(a-b)^2}{6}
+\frac{h^2g^2}{3(h^2+g^2)}
=\left(\frac{4C}{9}+\frac{4C^2}{3(1-C)}\right)t^2+O(t^3).
$$
For $C=1/2$ the leading factor is $8/9$. For a matched test on $p$ choose the spectator from its posterior, and recombine the others into the initial direction proportional to $\sqrt{p_i}$ on those arms. At each report with posterior $x$ the **joint** unused weight contributed by the row, summed over choices, is
$$
\sum_j\frac{x_j}{1-p_j}\sum_{i<k,\ i,k\ne j}p_i p_k(u_i-u_k)^2 .
$$
This is again of order $t^2$ for the example. On the first row all differences are $O(t)$. On the third row the large difference is multiplied by a posterior of order $t^2$ or zero. Both variants therefore fail any linear upper estimate. Swapping path names leaves the example intact.

### Why a square-root guarantee still holds

Under the pilot use probability $\mu_y=\sum_i L_{yi}^2/m$ and unit row $v_i=L_{yi}/\sqrt{m\mu_y}$. For this row define $M=\max v_i^2$, $R=1-(\sum v_i)^2/m$, $\bar v=\sum v_i/m$, and $w=\sum_j v_j^2 d_j$ as in 59G. Projection first off the uniform direction and then off the centered spectator gives
$$
w=R-\frac m{m-1}\sum_j v_j^2(v_j-\bar v)^2 .
$$
If $M\le0.65$, then $w\ge R/40$. Otherwise every spectator except the largest leaves that largest amplitude and at least one other for comparison. Its unused probability is at least $(\sqrt M-\sqrt{1-M})^2/2>1/44$, by projection onto their difference. Thus $1-M\le44w$ in this second case.

For $r=\sum_i p_i v_i^2$ the saving equals $m E_\mu F$ with
$$
F=\sum_{i\ne j} p_i p_j\,\frac{v_i v_j}{r}(v_i v_j-r)
$$
by the pair overlaps, with $F=0$ on a row dark for this input. For the first case the nonnegative coefficients sum to at most 1 by Cauchy–Schwarz. Every $v_i v_j$ and $r$ lies between the extreme squares. Their range is at most $2\sqrt{2R}$ by comparison of two coordinates of the centered vector. Thus $F\le\sqrt{320w}$. In the second case omit the subtracted overlap. The remainder is $r$ times residual uncertainty of the posterior, at most twice the mass outside the largest pilot coordinate after multiplication by $r$. Thus $F\le\min(1,2(1-M))\le\sqrt{88w}$. Jensen yields even the constant 320 in place of 352. The stated single constant uses 44 in both cases. This is an upper bound on positive savings. No lower bound on signed savings is needed.
