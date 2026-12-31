# 59I · An exact small-leakage bound for mixed conditional states

[Reader](mixedport.md) · [Checks](mixedport-check.md) · [Literature and protocol](mixedport-protocol.md)

### Observables

Use $m\ge3$ and a fixed aligned input direction $u=\mathbf1/\sqrt m$. The reported state $\rho$ can be any density operator conditional on the available classical record. All phases and all hidden mixing are allowed. Put $x_i=\rho_{ii}$, $P=I-uu^\dagger$, $R=\operatorname{Tr}P\rho$, $q=\|x-\mathbf1/m\|^2$. The per-report unused probability $w$ is measured by the spectator experiment of [59G](unusedport-proof.md) with spectator distribution $x$. Let $D=ER$, $W=Ew$, $Q=Eq$. Write
$$
T=(m-1)/m,\qquad k=(m-2)/(m-1),\qquad
g(t)=\frac{(\sqrt{1+(m-1)t}-\sqrt{1-t})^2}{m}.
$$
Here $T$ is just a dimensionless constant. For $D>0$,
$$
Q\ge D\,g\!\left(1-\frac{W}{kD}\right).
$$
If only an upper limit on $W$ is known, replace the argument by the larger of zero and $1-W_{\rm upper}/(kD)$. With $D=0$ the wave is always $u$ up to phase and $Q=W=0$. These statements need no trajectory model. A physical writing cost requires the additional assumptions of [59A](jumpcost-proof.md), including a suitable time schedule and fair shares. At common dephasing factor $C$ the conventional reference price is $D=T(1-C)$.

### The centered diagonal

Let $z=\operatorname{diag}(P\rho P)$, $h=z-R\mathbf1/m$, $d=x-\mathbf1/m$. The lost directions for spectator $j$ are the complement of the span of $u$ and $e_j$. Inside $u^\perp$ remove the unit vector $Pe_j/\sqrt T$. Hence
$$
w=R-\frac{x\cdot z}{T}=kR-\frac{d\cdot h}{T}.
$$
Two estimates control the change of diagonal during projection,
$$
\|h\|\le k\sqrt T R,\qquad
\|d-h\|\le2\sqrt{R(1-R)/m}.
$$
For the latter expand $\rho$ into the $u$ block, its orthogonal complement and the off-diagonal block. Then $d-h=2\operatorname{Re}(P\rho u)/\sqrt m$ and $\|P\rho u\|^2\le R(1-R)$ by positive semidefiniteness.

For the former take the real part of $P\rho P$ in this basis. It is positive semidefinite as a real matrix, centered and has the same diagonal and trace. By spectral decomposition and convexity it suffices to bound the centered squares of a real unit vector $y$ of zero sum. Put $F=\sum y_i^4$. The [classical sample kurtosis bound](mixedport-protocol.md) follows from
$$
mF-1=\sum_{i<j}(y_i-y_j)^2(y_i+y_j)^2
\le (m-2)\sum_{i<j}(y_i-y_j)^2(1-y_i^2-y_j^2)
=(m-2)(m-mF-1).
$$
Use $y_i+y_j=-\sum_{l\ne i,j}y_l$ for the inequality. Rearrangement yields $F-1/m\le k^2T$.

### Eliminate the unseen geometry

Ignore rows at $R=0$ which contribute zero throughout. Set $t=1-w/(kR)$ and $b=q/R$. From $d\cdot h=TkRt$ the first estimate gives $Tt^2\le bR$. The second gives
$$
(b-Tkt)^2\le 4b(1-R)/m\le4(b-Tt^2)/m .
$$
The discriminant requires $-1/(m-1)\le t\le1$. The smaller root in $b$ is exactly $g(t)$. This function is convex on that interval since its only nonlinear term is a negative multiple of the geometric mean of two nonnegative affine functions. It increases from its minimum at zero on the positive half. Average using weights proportional to $R$ and apply Jensen. That gives the displayed inequality without separating events by success.

At $W=0$ more is true. Each occupied spectator forces $\rho$ to be supported in $\operatorname{span}(u,e_j)$. If two indices are occupied the intersection of these two planes is the line of $u$ because $m\ge3$. Otherwise the state is a pole. If the mean diagonal is uniform, the pole probabilities are equal. With $D=T(1-C)$ the total probability of a pole is $1-C$. The outcome law is conditional on testing the true available state. Extra hidden labels cannot turn a pure conditional state into a nontrivial mixture.

### Attainability and scope

For $0\le t\le1$ put $a=\sqrt{(1+(m-1)t)/m}$ and $b_0=\sqrt{(1-t)/m}$. Take the signed amplitude vector $(a,-b_0,\ldots,-b_0)$ and its $m$ cyclic permutations. Each has
$$
R_*=T(a+b_0)^2,\qquad q=Tt^2=R_* g(t),\qquad w=kR_*(1-t).
$$
If $D\le R_*$ use this family with total weight $D/R_*$, uniform among its permutations, and otherwise report the undisturbed $u$. For a physical diagonal measurement take each signed vector as a row of amplitudes multiplied by $\sqrt{D/R_*}$ and add the row $\sqrt{1-D/R_*}\mathbf1$. Unit column norms follow by permutation. Every distinct column overlap is $1-D/T$. These are ordinary diagonal quantum operators, with signs allowed.

The function $(a+b_0)^2$ is concave with endpoint values $4/m$ and 1. For $m=3,4$ and $0\le D\le T$ this construction covers all nonnegative $t$. For other finite $m$ it works near $t=1$, including $D=T$ since the square root term initially increases as $t$ decreases from 1. At fixed $0<D\le T$ the maximum price saving for small allowed leakage is therefore
$$
D-Q_{\min}=2\sqrt{DW/(mk)}+O(W).
$$
For allowances above $kD$ the displayed lower guarantee is zero. A density matrix with uniform diagonal and suitable mean coherence realizes $Q=0$ and $W=kD$ for $0\le D\le T$, even when the signed construction at $t=0$ is unavailable. In the remaining interval $0<t<1$ with $D>R_*$ this particular construction is inadmissible. Numerical gaps alone do not settle the optimum.
