# 36T · What an optical inverse plus one reciprocal ratio implies

[Picture](reverse.md) · [Protocol and literature](reverse-protocol.md) · [Measured comparison](reverse-check.md)

## Operational setup

Use one complex optical mode in coordinates $z=(x,y)$, the [area calibration](attenuate-proof.md) and the [one-mode representation](silent-proof.md#a-weak-tap-gives-the-local-inequality) inferred from passive controls and displaced threshold measurements on every available single output. Every preparation $X$ has a quiet function $Q_X(z)$ of integral one under $d\lambda=d^2z/\pi$. Regard this as a probability density for choosing classical settings. Write $G(z)=e^{-|z|^2}$ for the blank scan and $D_u$ for a displacement, $Q_{D_u X}(z)=Q_X(z-u)$. Classical mixtures average the functions. These are significant assumptions about the measured mode and apparatus.

Let $P$ be the output of a forward drive on vacuum $0$, with scan $f$. The reverse device $L$ on blank produces a pulse with scan $b$. Choose axes and calibrate
$$
S=\mathrm{diag}(g,1/g),\quad g>1,\quad h=g^2,\quad R=SS^T,\quad D=I+R .
$$
In these equations $D$ without a subscript is a positive matrix. Assume the following.

1. $LP$ has blank scan $G$. For inputs $X=0,P$ and real two-component shifts $u$, the entire scan of $L(D_u X)$ equals that of $D_{S^{-1}u}(LX)$. This is a condition on the response to actual displacements, stronger than a statement about first moments.
2. The device acts on randomized inputs without knowing the recipe. Two inputs with identical full quiet scans remain identical in that scan after $L$. Only the pair of mixtures below is needed. Their shift distributions must be available. They are mathematical densities for classical sampling, with no requirement that the same detector read out a continuous coordinate.
3. The mean setting in the forward scan is zero or has been canceled by a measured displacement with the compensating change to the reverse operation. The convolution below ensures finite moments and fixes the other center.

There is no assumption of a channel on the entire state space, a Gaussian pulse, a dark reference source or even a specified action of the forward device away from vacuum. There is no use of a reverse-time signal in spacetime.

**Result.** Both scans are Gaussian. The following two positive ratios, compared at any one $d\ne0$ with $e=(1,0)^T$, obey
$$
\frac{f(de)}{f(0)} \ \le\ \frac{b(-S^{-1}de)}{b(0)}. \tag{1}
$$
Equality holds precisely when the two empty-input pulses are the pure, mutually inverse stretches of vacuum. In that case $f$ saturates [36S](ruler-proof.md#scope-and-observable). The right numerator is the probability that the reverse device with input wave $de$ leaves the detector silent at zero.

## Exchange the distributions

Displace $P$ by an independent draw from $G$. Separately displace blank by a draw from $f$. The two input scans are $G*f$ and $f*G$ under $d\lambda$, equal identically. By substitution and the shift law their output scans obey
$$
(S^{-1}_*G)*G=(S^{-1}_*f)* b .
$$
A star with subscript denotes pushforward of a distribution. Push through $S$ to see
$$
G*(S_*G)=f*(S_* b). \tag{2}
$$
All matrices here have determinant one. Equation (2) expresses the law of the sum of two independent random vectors, one of density $f$ and one of density $S_* b$. The sum is centered Gaussian of covariance $D/2$. By [Cramér's normal decomposition theorem](https://doi.org/10.1112/jlms/s1-11.4.290) applied to each real projection, each vector is Gaussian. Absolute continuity rules out singular supports. Thus the preparations' quiet scans have Gaussian shape. They have opposite transformed centers, both zero by assumption 3. This part is ordinary probability theory.

## The allowed widths

Let $A=4\operatorname{Cov}(f)$, $B=4\operatorname{Cov}(S_*b)$. Hence $A+B=2D$. In our units a centered scan with this matrix $A$ has form
$$
f(z)=\frac{2}{\sqrt{\det A}}\,e^{-2 z^T A^{-1}z}.
$$
For the one-mode optical table, the physical quadratures $a+a^\dagger,(a-a^\dagger)/i$ have vacuum variance one and commutator $2i$. Their symmetrized covariance $V$ gives $A=I+V$. For instance, integration of the coherent projectors gives $\int |z|^2 Q\,d\lambda=1+\langle a^\dagger a\rangle$ and $\int z^2 Q\,d\lambda=\langle a^2\rangle$ in complex notation. The Gaussian tail makes the moments finite. Thus
$$
A=I+V,\quad B=R+W,\quad W=S V_b S^T,
\qquad V,W>0,\quad \det V,\det W\ge1 .
$$
The last inequalities are the one-mode uncertainty relation. The one-mode table and its use for moments precede any assertion about joint optical states beyond known passive products.

Write $A=D+H$, $B=D-H$ and $H=\begin{pmatrix}-t&c\\c&y\end{pmatrix}$. Then
$$
V=\begin{pmatrix}h-t&c\\c&1/h+y\end{pmatrix},\qquad
W=\begin{pmatrix}1+t&-c\\-c&1-y\end{pmatrix}.
$$
Taking determinants gives
$$
\frac{1}{h-t}-\frac1h\le y\le \frac{t}{1+t}.
$$
If $-1<t<0$ the left side $t/[h(h-t)]$ strictly exceeds the right side. Hence $t\ge0$ and $0\le y<1$. For $t=0$, $y=c=0$. For $t>0$ the second determinant also gives $c^2\le t(1-y)-y$.

## One offset is enough under these hypotheses

Set $a_0=1+h$ and $b_0=1+1/h$. The effective horizontal widths in the two normalized scans are
$$
u=a_0-t-\frac{c^2}{b_0+y},\qquad
w=a_0+t-\frac{c^2}{b_0-y}.
$$
These are the positive Schur complements. Their inverse values enter the exponents in (1). The correlation term cannot compensate for the difference in horizontal variances. Indeed
$$
w-u=2t-\frac{2yc^2}{b_0^2-y^2}
\ \ge\ 2t-\frac{2ty}{1+y}\ \ge\ t,
\qquad uw\le a_0^2.
$$
Consequently the log ratio difference
$$
\delta=\log\frac{b(-S^{-1}de)}{b(0)}
-\log\frac{f(de)}{f(0)}
=2d^2\frac{w-u}{uw}\ \ge\ \frac{2d^2 t}{(1+h)^2}. \tag{3}
$$
Zero forces $H=0$ without an assumption on correlation or equal peak heights. In inverse-stretch coordinates the first state's covariance is then $I$. Its mean occupation is zero, so by positivity it is precisely vacuum. The same applies to the other state in the opposite coordinates. This identifies the output and yields the equality case directly. Taking $d=0$ would give no constraint. At gain one the determinant bounds already force the blank in both directions. At gain below one exchange the axes first.

For small positive $\delta$, let $F$ denote the forward state's weight on the ideal stretch. With all other hypotheses exact, the probability of a nonzero occupation after the mathematical inverse stretch is bounded by its mean, giving
$$
1-F\le\frac{h y-t/h}{4}
\le\frac{(h-1/h)(1+h)^2}{8d^2}\,\delta . \tag{4}
$$
This bound deteriorates as $d\to0$. It is not an error estimate for approximate substitution, a miscentered receiver or a disturbed return. In particular a nonzero deficit does not imply an exact missing occupation for use in [36R](missing-proof.md).

## A continuum of counterexamples to inversion alone

For each $0<a\le1$, take available optical preparations to be the range of uniform ideal power loss $\mathcal L_a$ on underlying states. Use the underlying calculation for a **countermodel**, not a premise of the proof. A wave of reading amplitude $u$ comes from amplitude $u/\sqrt a$ in this description. On the available preparations let the physical drive mean
$$
\mathcal L_a(\rho)\ \longmapsto\ \mathcal L_a(U_S\rho U_S^\dagger).
$$
Use the inverse underlying unitary for $L$. This is well defined on the range because the characteristic function after loss at argument $\xi$ is the original at $\sqrt a\,\xi$ times a nonvanishing Gaussian. The map respects mixtures. The same loss on every mode commutes with passive mixing. Independent preparation and displacements are preserved with the stated scaling. A local measurement on other modes conditions an underlying state through the loss-adjusted measurement on those modes. The remaining modes still have the same final loss. Thus classical conditioning, passive controls and repeated drives are consistent. In physical language the drive acts before fixed readout loss. There is no physical inverse of arbitrary attenuation being claimed. Treating the induced transformation as a quantum channel on all already attenuated inputs would add a premise.

Both orders return every available input exactly and both shift laws hold. The measured forward covariance is $V=(1-a)I+aR$ and $V_b=(1-a)I+aR^{-1}$. This gives $t=(1-a)(h-1), y=(1-a)(1-1/h), c=0$. At $a<1$ the reciprocal ratio fails despite perfect return. Both peak heights still agree. The ordinary-wave endpoint $a=0$ has a separate realization. Prepare mixtures of coherent labels, change each label by $S$ or $S^{-1}$, and register ordinary optical probabilities conditional on the label. Gaussian convolution with $G$ is injective on label distributions, so equal full scans imply equal label laws. Passive operations, updating the distribution on observed events and inversion are consistent on that restricted family. This operation cannot be presumed available on arbitrary unknown quantum states.

## Conventional comparison and remaining premise

For a literal unitary $U$ followed by the inverse, $|\langle de|U|0\rangle|^2=|\langle0|U^\dagger|de\rangle|^2$. It implies equal heights and reciprocity at every displacement. For a unitary implementing the full displacement intertwining, the ordinary squeezed-vacuum formula is immediate. For a covariant quantum channel on the entire mode, [Lemma 3 of the phase-space benchmark](https://arxiv.org/pdf/0808.2260#page=17) gives the independent displacement noise representation after undoing the symplectic part. The present proof uses less device structure, at the price of an additional reciprocal test. It also shows why identifying a reversal of preparation labels with this amplitude relation would be circular.
