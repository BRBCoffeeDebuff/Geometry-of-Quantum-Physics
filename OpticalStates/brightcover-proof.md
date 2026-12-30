# Full transmission and a sharp conditional coincidence bound

[Reader's guide](brightcover.md) · [Screen](brightcover-protocol.md) · [Checks](brightcover-check.md)

## Passive construction

Take $0<\lambda\le1/2$ by swapping ports, $\mu=1-\lambda$, and $y=(\sqrt\lambda,\sqrt\mu)^T$. Total incident power is one. The columns $F_i$ below give the two real field contributions divided componentwise by $y$. Use two U, two W, and $m\ge3$ T paths, with $s=(1-2t)/m$ and $0<t<1/2$.

|Path|Left relative field|Right relative field|
|---|---:|---:|
|U|$1/m$|0|
|W|$-1/m$|$t$|
|T|$1/m$|$s$|

Thus $\sum F_i=y$. Let a contraction $M$ send illuminated inputs $v_i=\sqrt{p_i}$ to the two outputs, absorbing input phases into its columns. Unit transmission means $Mv=y$ and $\|v\|=\|y\|=1$. Positivity of $I-M^\dagger M$ gives $M^\dagger y=v$. Consequently $p_i=y^TF_i$ is forced and $M_i=F_i/\sqrt{p_i}$. No column here can have zero input. Conversely these powers sum to one. If positive, set $G=MM^T$. Then $Gy=y$, so $G\le I$ precisely when its off-diagonal is nonnegative. Indeed $I-G$ is a multiple of the projector perpendicular to $y$. Directly,
$$
 \frac{G_{12}}{\sqrt{\lambda\mu}}
 =\frac{ms}{\lambda+m\mu s}-\frac{2t}{-\lambda+m\mu t}.
$$
With positive denominators this gives $m(m-2)\mu st\ge\lambda$. The maximum $st=1/(8m)$ is attained at $t=1/4$, which also makes $p_W>0$ whenever the inequality holds there. The exact feasibility condition **in this family** is
$$
 m\ge 2+8\lambda/\mu .
$$
Append unilluminated columns factoring $I-G$ and complete the orthonormal rows to an orthogonal matrix. The blocked paths dump their inputs without disturbing the others. No normalization after blocking is allowed.

At balance take $m=10,t=1/4$. The powers are .05 per U and .075 per W or T. Both rows are already orthonormal. At 30/70 use $m=6$, and at 10/90 use $m=3$. Full transmission holds on the intended launch. A different launch may light other outputs. This is no lower bound on the size of an unrestricted device.

## What the shutters must obey

Let $C(A)\in[0,1]$ be the unconditional probability of a coincidence for open subset $A$. Require a degree at most two multilinear polynomial of the mask bits, including a possible constant. This is equivalent to vanishing third inclusion-exclusion differences for every three disjoint groups with arbitrary remaining mask. Testing selected triples of single paths on an empty background alone would miss higher degrees.

Write $C_{uwk}$ for the **mean** over subsets with $u$ U, $w$ W and $k$ T paths open. Averaging over permutations preserves degree, the full-mask value and bounds on whole classes. It produces a polynomial in $1,u,w,k,\binom u2,\binom w2,\binom k2,uw,uk,wk$. No symmetry of the instrument's error is needed.

The two fields are proportional to $u+k-w$ and $wt+ks$. The following classes therefore have a dark port. Require an actual coincidence ceiling $\delta$ on them. Optical darkness alone does not guarantee this in a noisy counter.
$$
 000,\quad 200,\quad 110,\quad 220,\quad 121,\quad 022 .
$$
There are $1+1+4+1+2m+\binom m2$ settings, 72 at balance. Concatenated digits denote counts here.

## Proof by counting

First, with both W paths open, take the other $r=m+2$ paths in groups of size 0, 1 or 2. Denote the means by $D_0,D_1,D_2$. Counting single and pair terms gives the [subset identity](manyshutters-proof.md)
$$
 C_{\rm full}=\binom r2D_2-r(r-2)D_1+\binom{r-1}2D_0 .
$$
Here $D_2$ uses only dark masks. Expanding in the same basis at $k=0$ gives
$$
 D_0=C_{220}+3C_{200}+4C_{110}+C_{000}-4C_{100}-4C_{210}.
$$
Dropping negative terms proves the zero result, or a ceiling of $561\delta$ at balance. This uses the same principle as the [known level-two cover](doublezero-protocol.md).

We can do better. The linear program suggested retaining the distinction between U and T. The following identity is exact. A short independent check is to substitute the ten basis functions above. The right side returns respectively $1,2,2,m,1,1,\binom m2,4,2m,2m$.
$$
\begin{aligned}
 C_{\rm full}={}&\binom{m+1}2 C_{000}+\tfrac{m(3m-1)}2 C_{200}
 +2m(m-1)C_{110}\\
 &+\binom{m-1}2 C_{220}+2m C_{121}+\binom m2 C_{022}\\
 &-2m^2 C_{100}-2m(m-1)C_{210}-m^2 C_{021}.
\end{aligned}
$$
By nonnegativity,
$$
 C_{\rm full}\le\min(1,H\delta),\qquad H=5m^2-2m+1 .
$$
If every actual table entry is within $\epsilon$ of the same quadratic table, use the identity on the latter and bound the discrepancies. This adds at most $2H\epsilon$ because the positive weights sum to $H$, the negative magnitudes to $H-1$, and the target contributes one. A few small third differences alone do not supply such a uniform approximation.

## Sharpness under just the stated rate constraints

Set
$$
 P=1-u+3w+k+2\binom u2+2\binom w2+10\binom k2-2uw+6uk-5wk .
$$
At $w=0$ every term after $(1-u)^2$ in the simplified expression is nonnegative. At $w=1$ the constant in $k$ for $u=0,1,2$ is respectively $4,1,0$ and the linear coefficients outside $10\binom k2$ are $-4,2,8$. At $w=2$ these lists are $9,4,1$ and $-9,-3,3$. Checking $k=0,1$ suffices since the increments thereafter are positive. All dark classes have $P\le1$ including the additional single U. The full value is $H$. Thus $C=\delta P$ attains the bound for $0\le\delta\le1/\max P$. This extremizer is an admissible table, with no claim of a specific photodetector realizing it. Additional marginal, background or detector constraints could improve the bound.

## When is there exactly one record?

At the three specified designs each scalar field contribution at either port has magnitude below $1/4$. Every pair therefore lies inside the [local square-law domain](darksum-proof.md). For each port the sum of the absolute contributions is at most one by Cauchy–Schwarz on its row and the input. If the same single and pair functions established using the auxiliary short lists apply to these longer lists, the marginal probabilities at full transmission are $c_L\lambda,c_R\mu$. That argument requires comparison across realizations. The coincidence bound itself uses a single fixed circuit.

For unit calibration $c_L=c_R=1$, no doubles implies no blanks by inclusion-exclusion. For smaller calibrations the blank rate under exclusion is $1-c_L\lambda-c_R\mu$. A detector model or an independent physical derivation of these calibrations remains necessary. None of the counting identities fixes a dimensional unit of action.
