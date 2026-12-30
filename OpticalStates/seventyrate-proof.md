# 43Z · Finite trine shapes and a conditional probability bound

[Reader version](seventyrate.md) · [Prior work](seventyrate-protocol.md) · [Data and controls](seventyrate-check.md)

## Averaging exposes a finite problem

Use a Borel table $P(n,t)\in[0,1]$ on ordered unit vectors in $\mathbb R^3$. Let $K=2P-1$. Rotate both arguments by a common uniform rotation $R$ and let $k(x)=\mathbb E_R K(Rn,Rt)$ for $x=n\cdot t$. Two ordered pairs with the same dot product are related by a rotation. This is an experimental randomization, with no isotropy premise. Let $p=(1+k(-1/2))/2=1/4+\delta$.

For each selected shape take the [43Y inequality](threepoints-proof.md) $D_t^2\le W+e$ after simultaneous rotation, with $e\ge0$. Only its rotation average is necessary. Jensen yields

$$
 |k(x)+k(y)+k(z)|\le\rho=\sqrt{12\delta+e},
 \qquad (x,y,z)=(a\cdot t,b\cdot t,c\cdot t),
$$

where the trine $a,b,c$ has pairwise dot products $-1/2$. Feasibility requires $12\delta+e\ge0$. The allowed triples are precisely

$$
 x+y+z=0,\qquad x^2+y^2+z^2\le3/2 .
$$

Indeed $\sum a_i a_i^T$ is $3/2$ times projection onto their plane. Conversely the vector $(2/3)(xa+yb+zc)$ has the prescribed projections and squared length $(2/3)(x^2+y^2+z^2)$. Add a normal component to reach unit length.

## Three shapes

Let $X=k(2/5)$, $Y=k(-1/5)$, $Z=k(1/10)$ and $B=k(-1/2)$. The [three feasible rows](seventyrate-shapes.csv) give sums $s_1=X+2Y,\ s_2=X+Z+B,\ s_3=2Z+Y$. Then

$$
 s_1+4s_2-2s_3=5X+4B,\qquad
 \left|\frac{1+X}2-(0.7-0.8\delta)\right|\le0.7\rho . \tag{1}
$$

No complementarity, self-match, common ambient dimension, measurement of simultaneous trine outcomes, or continuity of $P$ is needed beyond the given inequalities. A common positive Gram representation of contrasts is one sufficient extra physical premise. The coefficient $0.7$ is exact for the **linear relaxation** of these three sum inequalities for sufficiently small errors. Choose each $s_i$ at the endpoint with the desired sign in the combination, and solve the invertible system. At exact calibration the solution is strictly inside the box $[-1,1]^3$. This need not give a valid globally geometric response at nonzero error.

**Restricted minimality.** Consider only exact zero sums of three contrasts, the one given number $B=-1/2$, and formal linear inference without any other known values, symmetry identities or inequalities. With two rows determining $X$ there can be at most one independent nuisance column. If it exists, eliminate it using a nonsingular two-column minor of the target and one nuisance. No nonzero height can occur three times in a row. If all unknown coefficients are at most two, the determinant has absolute value at most four, since all coefficients are nonnegative integers. A ratio with denominator five in lowest terms cannot result. A coefficient of three occurs only for the all-zero height row, fixing just $k(0)=0$. The other row alone after this substitution cannot give denominator five either. With no nuisance column one usable row suffices and has the same obstruction. This establishes minimality for that linear task only. It says nothing about stronger matrix tests or other calibrations.

## Other angles

The same idea gives arbitrarily fine control at any particular separation. Use the zero triple and $(1/2,-1/2,0)$ to get $|k(0)|\le\rho/3$ and $|k(1/2)-1/2|\le4\rho/3+2|\delta|$. For $|x|\le1/2$ let $s=1/2$ when $x\ge0$ and $s=-1/2$ otherwise. Put $y=2x-s$. Use $(x,x,-2x)$ and $(s,y,-2x)$. Their squared norms are bounded by $3/2$ by convexity on either half-interval and the endpoint values. Subtracting the sums gives

$$
 |2k(x)-k(s)-k(y)|\le2\rho .
$$

Since $y$ stays in $[-1/2,1/2]$, $m$ iterations imply

$$
 |k(x)-x|\le (10/3)\rho+2|\delta|+(3/2)2^{-m}.
$$

For $|x|>1/2$ use $(x,-x/2,-x/2)$ first. Its error is at most $\rho$ plus twice the previous bound. This procedure needs at most $2m+3$ relative shapes and no interpolation assumption. At exact calibration with all required shapes, the mean law follows by taking the bound to zero. A finite list of shapes still uses a distribution of absolute orientations. It gives no general pointwise bound for a fixed laboratory direction.

## What a holdout means here

If no law connects the target to other entries, excluding its entire separation from the data cannot identify it even with many nearby but finitely separated measurements. For the present list let

$$
 k_{\rm false}(x)=x+0.2\operatorname{sgn}(x)
       \max(0,1-||x|-0.4|/0.08).
$$

It stays within $[-1,1]$, is odd, continuous and reciprocal as a function of the dot product, and changes the target probability by 0.1. All other queried heights are unchanged. The first two trine sums become 0.2, violating the premise at exact calibration. For any finite list avoiding the target and its negative one can narrow the support. This is a counterexample to inference from those data alone. The conditional result (1) remains valid.
