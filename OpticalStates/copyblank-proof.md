# A sharp dark-output cost for the two-count question

[Reader](copyblank.md) · [Checks](copyblank-check.md) · [Literature and protocol](copyblank-protocol.md)

## What the two inputs must share

Assume a finite real vector of whitened records, blank $G\sim N(0,I_m)$, all coordinates relevant to a fixed classical reader included, and a balanced optical or engineered mixer acting on each coordinate. Let $X,X'$ be independent draws of the identical pulse law in a fixed reference frame. There is no preparation label at the reader. The difference record is $D=(X-X')/\sqrt2$. The direct experiment sees one copy with this same law. The choice between experiments must not change preparation.

If $D$ is exactly distributed as $G$, apply [Cramér's theorem](copyblank-protocol.md) to each real projection. Each projection of $X$ must be Gaussian, with variance equal to that of the corresponding blank projection by independence. Hence $X\sim N(\mu,I_m)$. This requires only one full difference marginal. No independence of the two **outputs** is needed. It gives no bound on $\mu$.

For the finite test take $X=G+S$ with a random shift independent of $G$, $E S=\mu$, $d=\|\mu\|$, $V=E\|S-\mu\|^2<\infty$. Then
$$
 E\|D\|^2-m=V,\qquad E\|S\|^2=d^2+V .
$$
A shared random $S$ violates the copy independence and gives zero excess. The relation also needs every signal coordinate in the difference monitor. If that premise is unavailable the finite bound remains conditional.

## A bound for any event

Let $x$ be the reader's blank event rate, $y$ its pulse rate, $c=-\Phi^{-1}(x)$ and $g(r)=\Phi(r-c)$. For each fixed signal the optimal rate at that level is $g(\|S\|)$ by the normal likelihood ratio test. Thus $y\le E g(R)$ with $R=\|S\|$. If $Q(r)=Ar^2+Br+C\ge g(r)$ for $r\ge0$, $A>0$, $B\le0$, then
$$
 y\le A(d^2+V)+Bd+C .
$$
The sign restriction uses $E R\ge d$. A calculation using only total power misses this independent constraint on the vector mean. [Dulek et al.](copyblank-protocol.md) give the power-only comparison.

## Two contacts give exact equality in the worked case

Choose $b=0.04$, $\lambda=0.84$ and $d=2$. For at least two counts use $x=1-(1+b)e^{-b}$, $y=1-(1+\lambda)e^{-\lambda}$. Write $h(r)=g'(r)=\phi(r-c)$. Seek $0<a<d<z$ with
$$
 F(a,z)=g(z)-g(a)-(z-a)(h(a)+h(z))/2=0,\qquad
 g(a)+(d-a)\frac{g(z)-g(a)}{z-a}=y.
$$
Put $A=(h(z)-h(a))/(2(z-a))$, $B=h(a)-2Aa$, $C=g(a)-Aa^2-Ba$. The first equation makes $Q$ tangent at both points. In the intervals below $0.093<A<0.095$ and $-0.17<B<-0.16$.

**Existence and numerical enclosure.** The [rational check](copyblank.py) brackets $c$ in $(3.163663795163,3.163663795164)$. For $a=1.19136645$ the root in $z$ is in $(2.969940363,2.969940365)$ and the chord at $d$ exceeds $y$. For $a=1.19136646$ the root is in $(2.969940356,2.969940358)$ and the chord is below $y$. Throughout this rectangle $F_a,F_z$ are positive, since each equals $(h(z)-h(a)-(z-a)h'(t))/2$ at $t=a,z$ respectively, with $h(z)-h(a)>0.33$ and $h'(t)<0.12$. Hence the root is continuous and the second equation holds somewhere between the endpoints. The code bounds the normal integral and exponential by alternating series through terms 52 and 53 with rational arithmetic. Terms decrease from index six on for the arguments used. The bounds on $1/\sqrt{2\pi}$ follow from the stated decimal enclosure of $\pi$.

**Global check.** At both contacts $Q''-g''>0$. The equation $g''(r)=2A$ has at most two roots since $(c-r)\phi(r-c)$ is unimodal before $c$ and negative after $c$. Thus $Q'-g'$ has at most three zeros. It already has both contacts and an interior zero by Rolle's theorem. Both contacts are strict local minima of $Q-g$. There can be no further stationary point left or right, or between them. Consequently $Q-g\ge0$ everywhere on the nonnegative axis.

Choose $S$ on the ray of $\mu$, with lengths $a,z$ and probability $(d-a)/(z-a)$ of the larger. Then $E S=\mu$, $E g(R)=y$ by the chord equation, and the same upper threshold on the axial component is optimal at both lengths. Equality holds in all bounds. The minimum is
$$
 V_{\min}=(d-a)(z-d)\in(0.78432630,0.78432633).
$$
The existence proof is for this event and pair. Other parameters can give a different contact pattern.

## Simpler certificate for uncertain rates

Since $g''(r)\le\phi(1)$, use the Taylor upper bound at $d$. With $E(R-d)^2+2d(E R-d)=V$, $E R\ge d>0$,
$$
 y\le g(d)+\tfrac12\max(\phi(1),h(d)/d)\,V .
$$
For $1.98\le d\le2.02$, $h(d)/d\le\phi(0)/1.98<\phi(1)$. A conservative blank bound $x\le\Phi(-3.06)$ and pulse bound $y\ge0.20005$ therefore require $V>0.4205$. This loses sharpness while allowing simple uncertainty propagation.

## Failure of the variance inference without additivity

Take a scalar pulse equal to $d-\sqrt{p/(1-p)}$ with probability $1-p$, otherwise $d+\sqrt{(1-p)/p}$, for $p=0.21$. Its variance is one and mean is two. The independent difference has unit variance. Nevertheless the same threshold $c$ selects 21% of pulses. Add independent blank coordinates if desired. The full difference distribution is non-Gaussian. This counterexample defeats using a variance test alone for arbitrary pulse-dependent noise.
