# Single-angle stability on a real sphere

[Reader](oneanglelaw.md) · [Checks](oneanglelaw-check.md) · [Literature and protocol](oneanglelaw-protocol.md)

## Statement

Fix an event, a complete description of pure preparations by real unit vectors, and a Borel probability response $0\le f\le1$. Classical mixtures are independent of the instrument and their labels are unavailable to it. No identification of $x$ with $-x$ is required. Draw a uniform ordered orthonormal pair $x,y$ in dimension $d\ge3$. Put $c=1/\sqrt2$, $u=c(x+y)$, $v=c(x-y)$ and

$$
\Delta=(f(x)+f(y)-f(u)-f(v))/2,\quad D=E\Delta^2,\qquad
R=\min_{A=A^\top}E_x(f(x)-x^\top A x)^2 .
$$

Then $D\ge(1-c)R$. For even responses $D\ge R/2$. Both constants are sharp uniformly over dimension. This fit uses unrestricted symmetric matrices. An approximate fit need not be a positive effect. Exact equality of the mixtures **for every pair** gives $f(x)=x^\top A x$ everywhere with $0\le A\le I$.

## The spectrum

Use [55T's latitude formula](realcircles-proof.md) for the scalar function $f$. Denote degree weights by $w_l$ and normalized Gegenbauer polynomials by $P_l$. The pair correlation at dot product $t$ is $\sum_l w_l P_l(t)$. The diagonal and within-pair terms of $E\Delta^2$ contribute $1+P_l(0)$ per unit weight. The four cross products have dots $c,c,c,-c$. Hence

$$
D=\sum_l w_l\lambda_l,\qquad
\lambda_l=1+P_l(0)-[3P_l(c)+P_l(-c)]/2.
$$

Constants and traceless quadratics span exactly degrees zero and two. Each has zero discrepancy by expansion. The remaining weights sum to $R$.

Write $B=2P-1$ for $P$ beta distributed with both parameters $(d-2)/2$. The same generating function as in 55T gives

$$
P_l(\cos t)=E(\cos t+iB\sin t)^l,\qquad
M_j=EB^{2j}=\prod_{h=0}^{j-1}\frac{2h+1}{d-1+2h}
$$

by the beta integral. Odd degrees cost $1-P_l(c)$. At degrees one and three the values of $P_l(c)$ are $c$ and $c^3(1-3M_1)$. For $l\ge5$ the modulus is at most $E[((1+B^2)/2)^2]$, at most $19/32<c$ using $M_1\le1/2,M_2\le3/8$.

For $l=2k$, $k\ge2$, expansion gives

$$
\lambda_{2k}=1+(-1)^k M_k-2^{1-k}\sum_{j=0}^k(-1)^j {2k\choose 2j}M_j.
$$

For $k\ge19$, the amount subtracted from one is at most $M_k+2E[((1+B^2)/2)^k]$. This bound decreases with $k$ by pointwise comparison and with $d$ by the moment formula. At $k=19,d=3$ substitute $M_j={2j\choose j}/4^j$. The bound is $4481639461126101/9007199254740992<1/2$.

The remaining finite integer certificate is as follows. Multiply $\lambda_{2k}-1/2$ by $2^k\prod_{h=0}^{k-1}(z+2+2h)$, $z=d-3$. The result is

$$
\sum_{j=0}^k \left[2^{k-1}\mathbf1_{j=0}+(-2)^k\mathbf1_{j=k}
 -2(-1)^j{2k\choose 2j}\right]
 \prod_{h<j}(2h+1)\prod_{h=j}^{k-1}(z+2+2h)
$$

where products start at zero unless specified. For $k=2,\ldots,18$ every coefficient is nonnegative with positive constant. [Exact loop](oneanglelaw.py) in coefficients(k) checks this by starting with the displayed scalar times the odd product and replacing each coefficient $a_i$ by $(2h+2)a_i+a_{i-1}$ for successive factors, padding by zero. [Rows 1–17](oneanglelaw-data.csv) give minima and constants. This proves the bound for all real $z\ge0$.

A suitably shifted and scaled degree-one function attains the first bound. The even example $\frac12(1+\mathrm{Re}(x_1+i x_2)^4)$ has only degrees zero and four. Its ratio tends to $1/2$ as $d\to\infty$ from the moment formula.

## Recovering the exceptional points

When every discrepancy vanishes, $g=f-x^\top Ax$ vanishes almost everywhere for the best fit. Let $T_a$ average over the uniform latitude with dot product $a$ to the starting point. Holding $x$ fixed and averaging over $y$ gives $g=(2T_c-T_0)g$ everywhere. Apply this relation twice. Each two-step latitude has dot product to the initial direction distributed as

$$
ab+\sqrt{1-a^2}\sqrt{1-b^2}\,Z,\quad a,b\in\{0,c\}
$$

where $Z$ is the first coordinate of a uniform point of $S^{d-2}$. This has a density even at $d=3$. Rotational invariance around the starting point and the positive spherical dot density on $(-1,1)$ give absolute continuity relative to surface measure. Thus each two-step term vanishes at every starting point. This step would fail for an almost-everywhere premise.

The range now forces $0\le A\le I$ by the spectral theorem. For exhaustive events the matrices sum to the identity by polarization. A calibration giving probability one on $e_1$ and zero on every other basis vector forces $A=e_1e_1^\top$, since an extremal Rayleigh quotient fixes an eigenvector. Uncalibrated events need not be rank one.

## Boundaries

On the two-dimensional input circle $(1+\cos8t)/2$ passes every comparison by periodicity. Shrinking caps in higher dimension give even continuous responses with $D$ tending to zero but a peak of one at a specified pole. Take $f=\max(0,1-K(1-|x_1|))$ as $K\to\infty$. All four points avoid the caps with probability tending to one at fixed dimension. Any uniformly accurate quadratic with error $\eta$ lies within $\eta$ of one at the pole and within $\eta$ of zero just outside the cap. Averaging its values at opposite transverse tilts cancels the cross terms. The transverse diagonal entry is bounded by $\eta$, so $\liminf\eta\ge1/2$.
