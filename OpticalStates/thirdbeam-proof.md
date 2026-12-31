# Two families of triples on a passive disk

[Reader version](thirdbeam.md) · [Literature and comparison](thirdbeam-protocol.md) · [Numerical checks](thirdbeam-check.md)

## Claim and domain

Consider one prepared input, one recorded event, three complex scalar path contributions $z_i$ and shutters. Use dimensionless contributions with $\sum_i|z_i|\le1$, physically realized by the splitters in [45C](twosizes-check.md). No shutters alter other contributions. Assume **resultant sufficiency** for all masks $S$ and all these preparations,
$$
 p(S)=P\left(\left|\sum_{i\in S} z_i\right|^2\right),\qquad P:[0,1]\longrightarrow[0,1].
$$
This is a substantive assumption of invariance under changes of decomposition and absolute phase. Writing the argument as the square does not constrain the radial function since every function of length can be expressed this way. Set $f(s)=P(s)-P(0)$. Do not assume continuity, monotonicity or normalization by transmitted flux.

Define the unconditional third difference
$$
 I=p(123)-p(12)-p(13)-p(23)+p(1)+p(2)+p(3)-p(\varnothing).
$$
Test the following two families, with $0\le s\le1$, $u,v\ge0$, $\sqrt u+2\sqrt v\le1$.
$$
\begin{aligned}
 B(u,v)&=I(\sqrt u,i\sqrt v,-i\sqrt v)=2[f(u)+f(v)-f(u+v)],\\
 A(s)&=I(\sqrt{s}/3,\sqrt{s}/3,\sqrt{s}/3)
       =f(s)-3f(4s/9)+3f(s/9).
\end{aligned}
$$
The formulas follow by listing the eight masks. If $|B|\le b$ and $|A|\le a$ throughout those families, then
$$
 \boxed{\quad |P(s)-P(0)-s[P(1)-P(0)]|\le (1+s)(21b+4a).\quad}
$$
The constant is conservative. With exact zeros the event follows an affine square law. Conversely this law makes every third difference vanish, by expansion into one- and two-path terms. It includes the ideal Born rule when $P(0)=0$, $P(1)=1$. It applies to this one scalar port under a fixed preparation. Existence, normalization across records and state update are separate issues.

## Proof

Put $h=2/9$, $\delta=b/2$. For $u+v\le h$ assign the smaller term to $v$. Then $\sqrt u+2\sqrt v\le 3\sqrt{(u+v)/2}\le1$ by maximizing at $u=v$ on this half of the interval. Consequently the additive defect of $f$ on $[0,h]$ is at most $\delta$.

Subtract the line of slope $f(h)/h$ to obtain $g$ with $g(0)=g(h)=0$. On a circle of circumference $h$ its additive defect is at most $2\delta$. Without wrap this is immediate. If $x+y=h+r$, write $x=(h-y)+r$ and add the errors at $(h-y,r)$ and $(h-y,y)$. Thus $|g(nx\bmod h)-ng(x)|\le2(n-1)\delta$. Boundedness and division by $n\to\infty$ give $\sup_{[0,h]}|g|\le2\delta=b$. No integration of an unmeasurable function is needed.

The line drops out of $A$ as well. For $s\le1/2$, both smaller arguments are in $[0,h]$. Therefore $|g(s)|\le6b+a$. For all $s\le1$ the first smaller argument is at most $4/9<1/2$ and the second at most $1/9$. Hence $|g(s)|\le3(6b+a)+3b+a=21b+4a$. Subtracting $s g(1)$ proves the claim.

If the assumed mask probabilities differ from the radial description by at most $\eta$ each, replace the two discrepancy limits by their observed upper limits plus $8\eta$. Allow a further $2\eta$ on a comparison with measured endpoints and the target. The discrepancy itself does not certify $\eta$.

## Seven triples for one selected fraction

Let $B_s=B(s/2,s/2)$ and $D(s)=f(s)-2f(s/2)$. For $s\le2/9$, $D(s)=-B_s/2$. For any $s$,
$$
 D(s)=A(s)-2A(s/2)+3D(4s/9)-3D(s/9).
$$
Apply at $1$ and $4/9$ to obtain the exact identity
$$
\begin{aligned}
 P(1/2)-[P(0)+P(1)]/2={}&-\tfrac12 A(1)+A(1/2)-\tfrac32 A(4/9)+3A(2/9)\\
 &-\tfrac34 B_{1/9}+\tfrac94 B_{16/81}-\tfrac94 B_{4/81}.
\end{aligned}
$$
This needs four aligned and three perpendicular triples. All are passive. The error is bounded by $6a+21b/4$ using limits for just these seven settings. The identity reuses the half-intensity **resultant** in $A(1/2)$. It is a consistency test across different implementations. It is not a prediction entirely avoiding that resultant. [Finite linear programs](thirdbeam-lp.csv) test omission of each setting for arbitrary radial tables. No claim of optimality across other designs.

## Failed reductions

1. **Only perpendicular.** With $P_K(s)=[1-K(1-s)]_+$, $K\ge2$, the endpoints are 0 and 1, but the halfway value is zero. We have $v\le1/4$ and $v\le(1-u)^2/4$. For a nonzero difference, $1-u<1/K+v$ implies $1-u<4/(3K)$. By the Lipschitz constant $K$, $|B|\le2Kv\le8/(9K)$. The law is continuous and monotone. For $K\ge2$, $A(1)=1$. In the discontinuous limit $P=\mathbf1_{\{1\}}$ the perpendicular tests pass exactly.
2. **Only aligned.** $P(s)=\sqrt{s}$ gives $A(s)=0$ throughout and $B(1/9,1/9)=2(2-\sqrt2)/3$. Endpoint calibration alone misses it.
3. **No resultant sufficiency.** The triple-phase model of [45A](fourcopies-proof.md) passes both families and all other path-order tests. At fixed calibrated magnitude $\sqrt3/2$ it gives either $3/4$ or zero depending on the paths used. The [context table](thirdbeam-context.csv) displays the discrepancy. Unconditional path order alone has still failed to specify a click response.
