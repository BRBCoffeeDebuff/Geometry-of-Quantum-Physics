# The unique optimal local response on the continuous triangle

[Reader](continuousports.md) · [Checks](continuousports-check.md) · [Literature and protocol](continuousports-protocol.md)

Take a positive classical action in one mode. A fresh independent Haar unitary sends its normalized complex amplitude to three components. Squared fractions $(x,y,1-x-y)$ have density 2 in the usual $(x,y)$ triangle. The three phases conditional on those fractions are independent and uniform. Fix any common state and input action *before* this draw. Each binary reader sees only its local amplitude, uses the same measurable rule with the same phase convention, and samples independently given these variables. Integrating each local phase gives the same response $f(x)\in[0,1]$ at all sites. This reduction would fail for a leaked setting, a second correlated field or an assigned special site.

Let $C$ count reports. We prove $E[(C-1)^2]\ge1/7$ with equality only for $f(x)=\mathbf1_{x>3/7}$ almost everywhere. The inequality survives mixing over common states and action. At zero action all three have a common independent Bernoulli probability $h$ with score $1-3h+6h^2\ge5/8$. The same polynomial applies to an equal split with independently randomized phases. Attainability for fluctuating positive action may require knowledge of that action.

## Eliminate half the function

Write $s=2x,t=2y,a(s)=f(s/2)$. Using $(C-1)^2=1-C+2{C\choose2}$, twice the score is

$$
L=2-3\int_0^2(2-s)a(s)\,ds+6\int_{s+t\le2,\ s,t\ge0}a(s)a(t)\,ds\,dt .
$$

All pairs in the low half $[0,1]$ fit. No two high coordinates fit except on a null set. Write $S(j)=\int_0^j a(s)\,ds$ and $q=S(1)$. The low linear integral is $q+\int_0^1 S(j)\,dj$. The coefficient of $a(2-j)$ is $12S(j)-3j$. Minimizing independently at each high coordinate gives

$$
\begin{aligned}
L&\ge 2-3q+6q^2-3\int_0^1\max(S(j),j-3S(j))\,dj\\
 &=\tfrac12-3q+6q^2+3\int_0^1\min(j-S(j),3S(j))\,dj.
\end{aligned}
$$

Put $r=1-j,\ u=\min(q,(1-q)/3)$. The minimum is nonnegative and at least $3(u-r)$, since $q-r\le S(j)\le q$. Integrate its positive part to obtain $L\ge1/2-3q+6q^2+9u^2/2$. For $q\le1/4$ this is $2/7+(21/2)(q-1/7)^2$. For larger $q$ it is $1-4q+13q^2/2\ge5/13>2/7$.

## Equality

We must have $q=1/7$. On $j>1-q$, $j-S(j)>1-2q>3q$. Thus equality requires $S(j)=q-(1-j)$ there, first almost everywhere and then everywhere by continuity. Monotonicity gives $S=0$ below this interval. The high coefficient $12S(j)-3j$ is strictly negative almost everywhere, forcing the entire high half on. Returning to $x$ gives the claimed rule.

For any threshold $b\in[0,1]$, translating one or two coordinates by $b$ leaves triangles of relative area $(1-b)^2$ and $(1-2b)_+^2$. The score is $1-3(1-b)^2+6(1-2b)_+^2$. At $3/7$ no triple is possible, giving probabilities $(4,42,3,0)/49$ and establishing attainability.
