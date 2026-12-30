# Three returns and the sharp bound for mixtures of histories

[Reader explanation](threewaves.md) · [Attribution and screen](threewaves-protocol.md) · [Tests](threewaves-check.md)

## Minimal obstruction from reversal

Let $x$ be a pure preparation balanced between two records. Let $T,U$ be linear filters as in [45Y](twodimmers-proof.md), with $UT=TU=sI$, $0<s<1$, and opposite transmission weights $(1,s),(s,1)$. A positive inverse up to scale preserves pure rays. Only use a symmetric bilinear extension of the verification probabilities, $K(v,v)=1$ on normalized pure inputs, with $T,U$ self-adjoint for this pairing. In particular **positive definiteness of the pairing, finite dimension and the 45Y spectral conclusion are unnecessary** for the following three identities. Assume the relevant verifiers exist.

Put $m=(1+s^2)/2$, $y=T^2x/m$, $z=U^2x/m$. Define $A=K(x,y)$, $B=K(x,z)$ and $C=K(y,z)$. Reciprocity gives
$$
 A=B=\frac{K(Tx,Tx)}m=\frac{(1+s)^2}{2(1+s^2)},\qquad
 C=\frac{K(x,T^2U^2x)}{m^2}=\frac{4s^2}{(1+s^2)^2}.
$$
The $U$ branch has the same intermediate mass as the $T$ branch. Thus $A+B=1+\sqrt C$. In the ordinary single-excitation model the normalized vectors are proportional to $(1,1),(1,s),(s,1)$, and the same numbers are immediate. For unequal weights $p,q=1-p$ the denominators are $d=p+s^2 q,e=q+s^2 p$ and the three probabilities are $(p+sq)^2/d,(q+sp)^2/e,s^2/(de)$.

Suppose all three normalized preparations were individual wave histories with the [36H law](clock-proof.md) $K(f,g)=\exp[-\mathcal A(f-g)/a]$. The action scale $a>0$ has units of action. The square root of the exponent's magnitude is a metric modulo constants. Any metric with this exponential law requires
$$
 \sqrt{-\log C}\le\sqrt{-\log A}+\sqrt{-\log B}.
$$
At equal $A,B$ this means $C\ge A^4$. But $A=(1+\sqrt C)/2>C^{1/4}$ whenever $0<C<1$. The dimensionality of the boundary and the choice of a fixed unit cannot help. Two positive matches considered alone would allow an arbitrary separation. It is the third comparison that fails.

## Sharp sum bound including common randomization

Suppose a random label selects a triple of histories, independently of the pair tested. Conditional on the label use one metric and the same Gaussian match for all pairs. Even the metric and unit may vary with that label. Now write $A,B,C$ for the **averaged** matches in the same order. The sharp upper envelope in closure is
$$
 \boxed{\quad A+B\le H(C)=
 \begin{cases}
 1+\frac{27}{16}C,&0\le C\le16/81,\\
 2C^{1/4},&16/81\le C\le1.
 \end{cases}\quad}
$$
This concerns the sum. It need not characterize every triple with a given sum.

**Support lines.** For $\lambda\ge1/2$, let $u,v\ge0$ be the two distances to the original at one label. The triangle inequality implies
$$
 A_\ell+B_\ell-\lambda C_\ell\le
 F(u,v)=e^{-u^2}+e^{-v^2}-\lambda e^{-(u+v)^2}.
$$
We claim its supremum is $\max\{1,\tfrac32(2\lambda)^{-1/3}\}$. The limit superior at infinity is at most 1 and 1 is approached. On an axis the supremum is $\max(1,2-\lambda)$, with the origin also on the diagonal. On the diagonal maximize $2r-\lambda r^4$ for $r=e^{-u^2}$, giving $r=(2\lambda)^{-1/3}$.

It is important to check unequal interior extrema. At one with $0<u<v$,
$$
 u e^{-u^2}=v e^{-v^2}=\lambda(u+v)e^{-(u+v)^2}.
$$
Writing $z=u/v$ gives $e^{-v^2}=z e^{-u^2}$ and $u^2=-z^2\log z/(1-z^2)>z^2/(1+z)$ by $-\log z>1-z$. Consequently
$$
 F=e^{-u^2}\left(1+\frac{z^2}{1+z}\right)<1.
$$
Interchange the two variables for the other ordering. This proves the claim without assuming symmetry of the maximizer.

Averaging preserves every support line. Choose $\lambda=27/16$ for the first branch of $H$ and $\lambda=1/(2C^{3/4})$ for the second. For sharpness use three collinear histories $0,\pm u$ along a single normalized waveform. They give $A=B=r,C=r^4$. On the linear segment mix the tangent triple $r=2/3$ with the limit $A=1,B=C=0$ obtained by taking the third point far away. Symmetrize the limiting triple if desired. This limiting construction needs unbounded allowed distances. The inequality holds for any smaller domain as well.

The balanced filter gives a strict violation everywhere inside $0<C<1$. On the first branch $\sqrt C>(27/16) C$, and on the second the excess is $(1-C^{1/4})^2$. Uniform transmission gives three identical preparations. Complete blocking for both directions has no inverse and gives the other endpoint in the limit. A highly unbalanced input can evade the sum test.

## One choice before taking data

For unit quantum rays $y,z$ the operator $|y\rangle\langle y|+|z\rangle\langle z|$ has largest eigenvalue $1+|\langle y|z\rangle|$ by its two-vector Gram matrix. Thus $A+B\le1+\sqrt C$ for every original ray. This is consistent with the [known three-overlap region](threewaves-protocol.md). Equality uses the in-phase bisector. Maximizing $1+t-\lambda t^2$ over $t=\sqrt C$ gives $1+1/(4\lambda)$ at $t=1/(2\lambda)$ for $\lambda\ge1/2$.

For a single test take $\lambda=27/16$. Then
$$
 S=A+B-\frac{27}{16}C\le1\quad\text{for histories},\qquad
 S_{\rm peak}=1+\frac4{27}\quad\text{for quantum rays}.
$$
The balanced choice $s=8/(27+\sqrt{665})$ yields $t=8/27$, $A=B=35/54$, $C=64/729$. This weight maximizes the **absolute gap** in this family with both positive coefficients fixed at one. Up to $27/16$ the derivative of the gap is $(2\lambda)^{-4/3}-(2\lambda)^{-2}\ge0$, and beyond it the gap decreases. This does not optimize shot noise. At $\lambda=1$ the corresponding maxima are $3/2^{4/3}$ and $5/4$.

## Domain

The labels must represent a common triple. The three comparisons cannot be assembled from different selected populations. For example, on the first two tests always prepare matching histories, then on the third choose distant ones. The score approaches 2. A setting leak or preparation-dependent postselection can simulate this invalid construction. A randomized ensemble in which all three inputs have positive coherent-state distributions and pairwise Hilbert–Schmidt overlaps are used fits the bound by independently drawing one history per input in each triple. Verification by a general instrument is a different observable. Nothing requires its transfer function to be a Gaussian of a distance.
