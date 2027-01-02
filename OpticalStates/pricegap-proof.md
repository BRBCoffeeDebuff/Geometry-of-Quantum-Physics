# 59J · A second certificate and its discrete equality conditions

[Reader](pricegap.md) · [Checks](pricegap-check.md) · [Literature and protocol](pricegap-protocol.md)

### An independent lower bound

Retain the notation of [59I](mixedport-proof.md). Write $D=ER$, $W=Ew$, $Q=E\|d\|^2$, $T=(m-1)/m$, $k=(m-2)/(m-1)$. Assume $0<D\le T$ and a leakage allowance $W\le kD$. The argument works for measured values as well. For $f=D(1-D)/m$,
$$
Q\ \ge\ (\sqrt{f+T(kD-W)}-\sqrt f)^2 .
$$
Indeed $TkR-Tw=d\cdot h=q-d\cdot(d-h)$. The bound on $\|d-h\|$ from the two orthogonal blocks gives
$$
T(kD-Ew)\le Q+2\sqrt{Q E[R(1-R)]/m}\le Q+2\sqrt{Qf}.
$$
Invert the increasing right hand side. This uses no assumption about real phases, efficiency, or path uniformity after a report.

At fixed $0<t=1-W/(kD)<1$ the new lower price divided by $D$ increases strictly with $D$, since it is
$$
(\sqrt{Tk t+(1-D)/m}-\sqrt{(1-D)/m})^2 .
$$
Recall $R_*(t)=T(a+b)^2$ where $a^2=(1+(m-1)t)/m$ and $b^2=(1-t)/m$. When $D>R_*$ the signed vector $(-a,b,\ldots,b)$ has positive sum. Indeed $R_*<T$ implies $a+b<1$, and $(a+b)^2$ is at least one from its maximum at $t=(m-2)/(m-1)$ to $t=1$. Below the maximum point $(m-1)b>a$. For this signed vector $d-h$ is antiparallel to $d$ and has the largest permitted norm. Substitution at $D=R_*$ therefore gives exactly $g(t)$ as the price divided by $D$. Strict increase proves that the old bound is too low throughout the failed region for positive $t$. At $t=0$ the zero price remains possible.

### Testing equality of the new certificate

For positive saving parameter $t$ and equality in the new price floor, $Q>0$ and the leakage allowance is exhausted. Strict concavity of $R(1-R)$ forces $R=D$ on every report. Cauchy equality forces the same positive $\|d\|$ on each and $d-h$ opposite to $d$. Equality in the block estimate forces a real pure state up to a global phase. In detail the centered block dominates $(P\rho u)(P\rho u)^\dagger/(1-D)$, and at equality their traces coincide. The cross vector has no imaginary component. Thus write the state vector as
$$
v=\sqrt{1-D}\,u+\sqrt D\,y,\qquad \mathbf1^T y=0,\quad y^T y=1.
$$
Its diagonal terms obey $h_i=D(y_i^2-1/m)$ and $d-h=2\sqrt{D(1-D)/m}\,y$. Hence the centered squares are a strictly negative multiple of $y$. Each entry solves the same quadratic. The two values have opposite signs. Let $j$ count the negative entries. Normalization requires them to be $-\sqrt{(m-j)/(mj)}$, with the other entries $\sqrt{j/[m(m-j)]}$. Put
$$
A_j=\frac{m-2j}{\sqrt{mj(m-j)}},\qquad
b_j=D A_j-2\sqrt{D(1-D)/m}.
$$
Then $h=-D A_j y$, $d=-b_j y$. Equality requires $j<m/2$, $b_j>0$ and
$$
Q=b_j^2,\qquad W=kD-D A_j b_j/T .
$$
Conversely uniform permutations of any such vector attain those data. With $m=8$, $D=7/8$, the possibilities $j=1,2,3$ give no $W=3/5$ with $b_j>0$. For example the first gives $W=3/8$ and the second gives $W=3/4-(7/8) A_2 b_2/T>0.6$. The third has $b_j<0$. The actual minimum is strictly above the second certificate there. The achievable triples form a compact convex hull of the continuous image of the compact density-matrix set. Permuting the basis and averaging real and conjugate copies preserves all three scalars, yields a uniform mean diagonal and makes every mean pair coherence identical. A row of diagonal amplitudes for a pure component $v$ of probability $p$ is $\sqrt{mp}\,v$. Group hidden components back into their original reports. This realizes the symmetrized triples as a physical instrument, with no limit on report alphabet required. Compactness rules out an unattained infimum at equality.

### Rational upper witness

Use three families of permuted real vectors, each normalized after assigning the first $j$ entries value $-a$ and the others 1. Take $(j,a)=(1,2.40153),(1,2.40299),(2,1.69171)$. Unitary projections and squared movement are rational functions of these numbers because normalization appears squared. Solve the three linear equations for total mass, $D=7/8$ and $W=3/5$. The weights are about 0.314359, 0.073754 and 0.611887. [Exact arithmetic](pricegap_exact.py) verifies positivity and the bounds
$$
0.069568<Q_{\min}<0.070516 .
$$
Here $Q_{\min}$ refers to this fixed $D$ and leakage ceiling. Neither the number of two-level families searched nor the digit precision of the linear program is part of the proof.
