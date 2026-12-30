# Exact joint floor from two endpoint overlaps

[Reader guide](halfway.md) · [Prior two-state results](halfway-protocol.md) · [Experiment](halfway-check.md)

## One geometry, two different claims

Use the boundary-history norm $A$ of [36H](clock-proof.md) and calibrated action scale $a$. For a matched shape $f$, let $\mu=A(f)/a$. Then
$$
 A(f-f/\sqrt2)=(1-1/\sqrt2)^2 A(f),\qquad
 s_{\rm wave}=\exp[-(1-1/\sqrt2)^2\mu].
$$
The first equality is quadratic geometry. The second is the proposed squared-overlap calibration. It is standard for coherent pulses in photon units. It is not an identity for a general source with that mean action.

Draw two local records before independently choosing a setting. At fixed records let the full-power click probabilities (in separate settings) be $A_L,A_R$, and the balanced click probabilities be $p,q$. The same record distribution applies in all three experiments. The local probability is unchanged by a remote adjustment holding its input fixed. Conditional residual noise is independent at balance, giving $C=\mathbb E[pq]$. Set $S=\mathbb E[A_L+A_R]$. Assume almost surely on each side
$$
 \sqrt{A_Lp}+\sqrt{(1-A_L)(1-p)}\ \ge\ \sqrt{s},
$$
and likewise for the other side. Use a single guaranteed lower limit $0\le s\le1$. It need not equal $s_{\rm wave}$. For any fixed binary measurement on two pure inputs this follows by resolving the inner product into the two effects and applying Cauchy. It thus has a physical justification if the local states and their conditional overlap are independently controlled. The assumption is stronger than measuring the same inequality on the averaged probabilities.

## From one station to the pair

For $p=\sin^2\theta$ write $\delta=\arccos\sqrt s$. The probability angle may increase by at most $\delta$. Thus $A_L\le f(p)$, where
$$
 f(p)=
 \begin{cases}
  (\sqrt{sp}+\sqrt{(1-s)(1-p)})^2,&0\le p\le s,\\
  1,&p>s .
 \end{cases}
$$
This is the [known pure-state discrimination boundary](halfway-protocol.md). For $p\le s$ it is attained by a real two-dimensional rank-one measurement with unit direction $(\sqrt p,\sqrt{1-p})$ on half and full vectors $(1,0)$ and $(\sqrt s,\sqrt{1-s})$. The two preparations suffice. Extra restrictions on a third vacuum state or on intermediate intensities are not imposed.

For optimizing the bound on $S$, clip $p,q$ from above at $s$. This leaves $f$ unchanged and can only decrease the product. For the clipped variables put $c=pq$, $t=p+q$. For $0\le c\le s^2$ define
$$
 \begin{aligned}
 F(t,c)&=2(1-s)+(2s-1)t\\
 &\quad+2\sqrt{s(1-s)}
 \sqrt{t-t^2+2c+2\sqrt{c(1-t+c)}} ,\\
 G(c)&=\max_{2\sqrt c\le t\le s+c/s} F(t,c).
 \end{aligned}
$$
Indeed the outer square root equals $\sqrt{p(1-p)}+\sqrt{q(1-q)}$, and the limits are the smallest and largest sums with that product. Extend $G$ by 2 above $s^2$. For $s=0$ use $G=2$. For $s=1$ use $G(c)=1+c$ on $[0,1]$.

**Conclusion.** $S\le G(C)$. For fixed sum $S$, and in particular for two equal bright rates, the exact minimum of $C$ is zero up to $S=2-s$. Above this value it is the unique solution $G(C)=S$. The following argument is needed because a hidden mixture can change individual products, and the feasible strip in $(t,c)$ is not convex.

## Why mixing cannot improve this bound

For $0<s<1$ the function $f$ is strictly increasing and strictly concave on $[0,s]$, with $f'(s)=0$. Increasing a smaller coordinate raises the sum at larger product until both reach $s$, so $G$ is strictly increasing up to saturation (if necessary increase both). At zero its value is $2-s$.

The function $F$ itself is concave on the larger convex domain where $c,1-t+c$ and the outer radicand are nonnegative. This follows by concavity of the geometric mean, $t-t^2$ and the increasing square root. It is strictly concave along each interior horizontal slice of fixed $c$. At the upper feasible end for $0<c<s^2$, the derivative in $t$ is
$$
 \frac{s f'(s)-(c/s) f'(c/s)}{s-c/s}<0 .
$$
At the lower end write $u=\sqrt c$. The right derivative is
$$
 2s-1+\frac{\sqrt{s(1-s)}}{2}
 \frac{1-6u+4u^2}{\sqrt u(1-u)^{3/2}} .
$$
The fraction has derivative $-(1+2u)/(2u^{3/2}(1-u)^{5/2})$. The derivative in $t$ starts positive and ends negative (its limiting value at $u=s$ is $f'(s)+s f''(s)<0$). There is one transition. Below it the maximum is interior with $F_t=0$, above it $G(c)=2f(\sqrt c)$.

On the interior branch the tangent plane of $F$ has zero $t$ coefficient and supports $G$ from above, even if a straight segment between feasible points leaves the strip. On the symmetric branch $2f(\sqrt c)$ is concave. At the transition the slopes agree since $F_t=0$ there. Continuity at the endpoints and constant extension preserve concavity. This proves the necessary Jensen step
$$
 S\le\mathbb E G(c)\le G(\mathbb E c)\le G(C).
$$

**Attainment.** Choose the two roots of $z^2-tz+c=0$ at the maximizing $t$. Use one fair shared bit to exchange their station assignments. Use the above effects with independent private randomization. The two full rates are each $G(c)/2$ and the coincidence is $c$. For sums below $2-s$ randomly disable both stations on a fraction of launches, starting from the $c=0$ optimum. This achieves the stated bound, with the freedom to adjust unobserved half rates. No claim that the same extremizer also matches prescribed half marginals or arbitrary unequal full rates.

## A line for a finite experiment

For $s=.75$ take the tangent of $F$ at $(.74,.08)$. Its $t$ slope is negative and its $c$ slope is below 2.4. Its intercept is below 1.4. These signs and roundings can be checked directly by substituting $.16492<\sqrt{.08(1-.74+.08)}<.16493$ into the displayed formula and derivatives, or see the [coefficients](halfway-line.csv). Dropping the negative term and unclipping the product gives
$$
 S-2.4 C\le1.4 .
$$
This also applies to any stronger conditional overlap guarantee. If the true limit is smaller the constants must be recomputed. An exceptional fraction $\epsilon$ of launches allowed to violate the assumptions adds at most $.6\epsilon$ to this right side since $A_L+A_R-2.4pq\le2$.

For two .8 full rates the [exact solution](halfway-data.csv) uses $.592799$ and $.145498$ at balance, with full rates $.971889$ and $.628111$ before swapping roles. The resulting coincidence is .086250886. In contrast, the simple line guarantees .0833333. The extreme pair has mean half rate .36915 and is not required to match .4. Even the weaker test excludes the ideal one-photon coincidence of zero under these model assumptions.
