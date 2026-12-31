# Exact visible photon cost of two quadrature responses

[Reader](seenblank.md) · [Checks](seenblank-check.md) · [Literature and protocol](seenblank-protocol.md)

## Setup and result

Use a fixed trace-preserving quantum channel on the span of $|0\rangle,|1\rangle$ into $m\ge1$ collected bosonic modes. Uncollected modes and environment are unrestricted. Assume finite output mean photon numbers on the probes and blank. Write $R=(Q_1,\ldots,Q_m,P_1,\ldots,P_m)$ in dimensionless units, vacuum variances $1/2$, and

$$
[R_i,R_j]=i\Omega_{ij},\qquad
\Omega=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
$$

For $\alpha=1,-1,i,-i$ measure $r_\alpha=\langle R\rangle$ at the output from $(|0\rangle+\alpha |1\rangle)/\sqrt2$. Put

$$
u=(r_1-r_{-1})/\sqrt2,\quad v=(r_i-r_{-i})/\sqrt2,\quad
a_j=\|u_j\|^2,\quad b_j=\|v_j\|^2
$$

where each group includes whole pairs. Put $A=\sum a_j,B=\sum b_j,M=(A+B)/2,K=\sum\sqrt{a_j b_j}$. The mean photon number $N$ of the collected outputs on $|0\rangle$ obeys the sharp bound

$$
\boxed{\displaystyle
 N\ge\frac{M+\sqrt{AB-K^2+[1+(1-K)_+]^2}-2}{2}.}
$$

Here $x_+=\max(x,0)$. Only the two arrays are fixed. Their overall sizes matter. With $K\ge1$ the result agrees with [56C](blankphase-proof.md) at the measured gains. At $K<1$ the radicand is $AB+4-4K$. There is no lower restriction on $K$ when outputs can go unobserved.

## A finite probe argument

Dilate the channel to an isometry with orthonormal images $\psi,\phi$ of vacuum and one photon, keeping the unused environment in the vectors. The quadratures act on the collected output. Let $\chi_j=\sqrt2 R_j\psi$. The four differences give exactly $\langle\phi|\chi_j\rangle=u_j+i v_j$. Constant field offsets cancel. The Gram matrix of the $\chi_j$ has trace $4N+2m$ and imaginary part $\Omega$. These quadratic-form identities hold at finite energy by expansion in the number basis, or by approximating vectors in the domain of the square root of total number by finite number truncations.

Remove the projection onto $\phi$. The residual Gram matrix is positive with trace $4N+2m-A-B$ and imaginary part

$$
C=\Omega-u v^\top+v u^\top=\Omega-X\Omega_1 X^\top,\qquad X=[u\ v].
$$

Here $\Omega_1$ is the two-dimensional version. For a positive Gram matrix the trace is at least $\|C\|_*$, the sum of singular values of its imaginary part. Rotate the real coordinates to skew blocks with off-diagonal entries $\pm s_j$. Each two by two principal minor requires its two diagonal entries to sum to at least $2s_j$. Thus for the measured **vectors** the bound is $(A+B+\|C\|_*-2m)/4$.

## Why this is attainable

Use a linear Gaussian channel with quadrature map $R_{\rm out}=X R_{\rm in}+Y R_{\rm anc}$. For each skew block of $C$ take one vacuum auxiliary pair weighted by $\sqrt{s_j}$ in the appropriate orientation and undo the orthogonal block rotation on the rows. Then $Y\Omega_{\rm anc}Y^\top=C$ and $\|Y\|_F^2=\|C\|_*$. The resulting output rows are canonical. They can be completed to a symplectic basis by adjoining pairs from their nondegenerate symplectic complement. Discard remaining outputs. The input differences are precisely the two coordinate vectors in our units. Vacuum output covariance $(XX^\top+YY^\top)/2$ attains the bound. Ancillary modes may include unused zero columns. This is the standard Gaussian realization of the Gram constraint, with no Gaussian restriction on the preceding inequality.

## Eliminate all unobserved phases

Write $L=u^\top v$, $c=u^\top\Omega v$. Pad by a vacuum mode for the calculation if $m=1$. The signal vectors and their quarter-turns span at most two complex dimensions. In an orthonormal complex basis covering this span, all other canonical blocks of $C$ are unchanged. Let $s_1,s_2$ be the two remaining skew singular values, one per pair. Expansion of the Frobenius norm and the determinant lemma give

$$
s_1^2+s_2^2=2+AB-L^2-2c,\qquad
s_1s_2=|1-c|.
$$

Indeed the perturbation has squared Frobenius norm $2(AB-L^2)$ and inner product $-2c$ with $\Omega$. Also $\det C=\det(I+\Omega_1 X^\top\Omega X)=(1-c)^2$. Hence
$s_1+s_2=\sqrt{AB-L^2+4(1-c)_+}$.

The modulus of the complex inner product gives $L^2+c^2\le K^2$ by Cauchy on each group. At fixed $c$ the best possible value of $L^2$ is $K^2-c^2$, attained by using a single coordinate per group and the same relative phase between $u$ and $v$ in every group. Minimize $c^2+4(1-c)_+$ on $[-K,K]$. It is $(2-c)^2$ below one and $c^2$ above one, minimized at $c=\min(K,1)$. For $K=0$ take orthogonal group supports. Otherwise take complex coordinates $\sqrt{a_j},e^{i\gamma}\sqrt{b_j}$ with $\sin\gamma=\min(K,1)/K$. This proves the stated optimum.

## The exact dark case

If $N=0$ then $\psi$ is vacuum on all visible modes. In each pair $P_j\psi=iQ_j\psi$ so $v=-\Omega u$ and $A=B\le1$ by Bessel's inequality on the visible one-photon directions. This works for any hidden environment. An attenuating passive device realizes every such pair. Identical profiles alone cannot establish this phase relation. And even an exactly dark device could apply the identity on zero and one photon and an arbitrary phase to two photons, invisible to this experiment.

This bound uses the quantum state space and the commutator. A classical linear device can start from exact zero with a phase-dependent response and have exactly zero blank field. It has no independent rule for preparing the four specified states or converting a field into a photon record.
