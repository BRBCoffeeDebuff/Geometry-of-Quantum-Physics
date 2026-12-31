# Optimal leading cost as the probability of a false click tends to zero

[Reader](softinterval.md) · [Checks](softinterval-check.md) · [Literature and protocol](softinterval-protocol.md)

Let $0<\eta\le1$, $0<d<1$, and require the same common classical record as [57F](nearzeros-proof.md) with quiet probability $(1-d)e^{-\eta(a-b)^2}$ at all real $a,b$. Ordinary coherent detection with independent dark probability $d$ and classical Poisson detection give this same law. No independence of the background from the record is imposed on a competing representation.

Write $D=1-A$ for loss of square-root affinity. For each model take $K(a)=\liminf_{h\to0}D(P_a,P_{a+h})/h^2$. At fixed $\eta$, the infimum over models is

$$
\inf K(a)=\frac{\eta}{4}\log(1/d)+O_\eta(1)\qquad(d\downarrow0).
$$

The lower bound holds pointwise without regularity assumptions, and a single family at each $d$ attains the leading order for all $a$. The limit in $h$ is taken first. No exact constant term is claimed.

### Necessary information

Use scaled displacement $s$ and separation $t=\sqrt\eta |h|$. Set $q(s)=1-(1-d)e^{-s^2}$ and $s_0=2\sqrt d$. For $0<d\le.01$ use the two reflected sides of [57F](nearzeros-proof.md) starting at $s_0$ and ending at .4, joining to the origin and final corner by straight segments. The middle connector still has slope one for sufficiently small $t$. The first segment has slope $q(s_0+t)/q(s_0)$. This exceeds $q'(s_0+t)/q'(s_0)$ for small positive $t$ since $q'/q>q''/q'$ there. Indeed this inequality reduces to $(1-d)e^{-s_0^2}>1-2s_0^2$, which follows from $s_0^2>d$ and $e^{-x}\ge1-x$. Thus the curve remains concave. The finite comparison, followed by mesh refinement at fixed $t$, gives

$$
D\ge(\sqrt{q(s_0+t)}-\sqrt{q(s_0)})^2+
\int_{s_0}^{.4}(\sqrt{q'(s+t)}-\sqrt{q'(s)})^2\,ds .
$$

For fixed $d$ the derivatives are smooth on this interval. Dividing by $h^2$ and passing to the limit yields

$$
K(a)\ge\eta\left[\frac{q'(s_0)^2}{4q(s_0)}
+(1-d)\int_{s_0}^{.4}\frac{e^{-s^2}(1-2s^2)^2}{2s}\,ds\right].
$$

The first term in brackets is bounded, and the integral has leading term $\tfrac14\log(1/d)$.

### A matching record

Put $c=-\tfrac12\log(1-d)>0$. For two independent unit exponential variables $U$ form two independent signed lengths

$$
R=\frac{\sqrt U-c/\sqrt U}{\sqrt\eta}.
$$

Store $(a-R_-,a+R_+)$. The response is quiet when the left endpoint is at or below $b$ and the right at or above $b$. For a scaled offset $x=\sqrt\eta(b-a)$, invert the strictly increasing length formula to get

$$
S(x)=\Pr(\sqrt\eta R\ge x)=\exp[-u(x)],\qquad
u(x)=\left(\frac{\sqrt{x^2+4c}+x}{2}\right)^2 .
$$

Since $u(x)+u(-x)=x^2+2c$, the coverage is exactly $S(x)S(-x)=(1-d)e^{-x^2}$. Crossing endpoints are retained. These signed lengths have infinite second moment from $U$ near zero. Smooth statistical behavior gives no finite mean squared physical displacement guarantee.

In scaled coordinates $x=\sqrt u-c/\sqrt u$, the endpoint density is $g(x)=2u^{3/2}e^{-u}/(u+c)$. Its location Fisher information by differentiation is

$$
I_c=\int_0^\infty e^{-u}u\left(\frac{u+3c}{(u+c)^2}-\frac{2u}{u+c}\right)^2\,du.
$$

This is finite for $c>0$. For $c\downarrow0$ the part below $c$ is bounded by integrating $O(u/c^2)$, and the part above 1 is uniformly integrable. On $[c,1]$ the integrand is $1/u+O(1+c/u^2)$, giving $I_c=\log(1/c)+O(1)$.

For completeness $\|(\sqrt g)'\|_2^2=I_c/4$. Difference quotients converge in $L^2$ to that derivative by expressing them as averages of translations and using continuity of translations in $L^2$. One endpoint therefore has affinity $1-t^2 I_c/8+o(t^2)$. The two affinities multiply, so $K(a)=\eta I_c/4$. Since $c\sim d/2$ this achieves the claimed leading coefficient. In contrast, the largest allowed variance of the [57F Gaussian example](nearzeros-proof.md) gives $K=\eta/[4d(2-d)]$.

### Which noise can be removed?

If the conditional quiet kernel $w_b(z)$ is at most $1-d$ for every $b,z$, then $w_b/(1-d)$ is itself a legal reader for the ideal law. The [ideal divergence](nearzeros-proof.md) applies to that very record. This includes a forced click independent of the record with probability $d$. If only a smaller fraction $d_0<d$ is independently forced, the remaining effective background is $(d-d_0)/(1-d_0)$ by division. Neither a blocked-beam rate nor the minimum observed click probability proves a pointwise conditional cap. The constructed interval reader answers with probability one inside the interval and evades it.
