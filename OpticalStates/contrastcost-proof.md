# 44N · A sharp information curve for isotropic visibility

[Explanation](contrastcost.md) · [Originality screen](contrastcost-protocol.md) · [Numerical tests](contrastcost-check.md)

## Result

Use the [44L classical record model](bias-proof.md) on the circle or sphere with uniform input. Replace the target by $q_\gamma(x,y)=(1+\gamma x\cdot y)/2$ at visibility $0\le\gamma\le1$. Let $c=\pi$ on the circle and $c=4$ on the sphere. Write $z$ for the final coordinate of a uniform direction and $a=c\gamma/2$. Choose $b\ge0$ so that
$$
 E\sqrt{b^2+a^2z^2}=1.
$$
At $b=0$ this expectation is $\gamma$. It is continuous, strictly increasing with $b$ and unbounded, so the solution is unique. The minimum mutual information in nats is
$$
 \boxed{ I_\gamma=E[f(z)\ln f(z)],\qquad f(z)=\sqrt{b^2+a^2z^2}+az .}
$$
The function is positive for $\gamma<1$. At zero visibility it is uniform. At one we recover [44L](bias-proof.md), interpreting $0\ln0=0$. The analogous shape on finite planar settings occurs in [Montina, Pfaffhauser and Wolf, Eq. (12)](contrastcost-protocol.md). The assertion here is optimality for the stated continuum problem.

## Achievability

Given $x$, send a direction $v$ with density $f(v\cdot x)$ relative to $\sigma$. Answer yes when $v\cdot y>0$. The even part of $f$ integrates to one, contributing exactly half to any hemisphere. The odd part contributes $a(x\cdot y)/c$ by the hemisphere centroid. This gives the required probabilities for every pair. The marginal $v$ is uniform and the posterior has the same profile. Thus the claimed information is attained.

## Matching lower bound for any record

For $\gamma<1$, put $\lambda=a/b$, $r=\lambda/\sqrt{1+\lambda^2}$. Then
$$
 f(z)=b\exp(\operatorname{arsinh}(\lambda z)).
$$
In the [polynomial construction of 44L](bias-proof.md) multiply the coefficient of $u^{2j+1}$ by $r^{2j+1}$. At $r<1$ the series converges uniformly and is bounded, odd and increasing for positive $r$. With $t=ru$ its sum is
$$
 K_r(u)=\begin{cases}
 \pi t/\sqrt{1-t^2} & \text{circle},\\
 2[t/(1-t^2)+\operatorname{artanh}t] & \text{sphere}.
 \end{cases}
$$
For the sphere this uses $b_j/b_{j+1}=(2j+2)/(2j+1)$ in the notation of 44L. The derivative in $z$ of its hemisphere potential is
$$
 V_r'(z)=r\sum_{j\ge0} b_j r^{2j}(1-z^2)^j
 =\frac{r}{\sqrt{1-r^2+r^2 z^2}}
 =\frac{\lambda}{\sqrt{1+\lambda^2z^2}} .
$$
Oddness implies $V_r(0)=0$. Hence $V_r(z)=\operatorname{arsinh}(\lambda z)$ and $Z_r=\int e^{V_r}d\sigma=1/b$. This is a bounded kernel for every fixed imperfect contrast, even near one.

Equation (1) of 44L now gives for **any** response table $q$,
$$
 I(X;M)\ge S_{K_r}(q)-\ln Z_r
 = I_\gamma+\iint K_r(x\cdot y)[q(x,y)-q_\gamma(x,y)]d\sigma(x)d\sigma(y).
$$
Indeed at the target the construction above has exactly the cap and the normalized exponential posterior required for equality in both steps of the lower bound. This proves the claim. Uniform absolute error $\delta$ in the response therefore costs at most $2\delta\operatorname{artanh}r$ nats because $E|K_r(z)|=2 V_r(1)$. This lower guarantee works even for anisotropic errors. Nonzero error cannot be inserted into the singular limit $r=1$ without separate analysis.

## Checks on interpretation

Each contrast strictly between zero and one has an affine supporting line of positive slope in $\gamma$, namely $E[z K_r(z)]/2$. Thus the curve strictly increases from zero, since the zero-information model cannot produce a nonconstant conditional distribution almost everywhere. More explicitly the small positive contrasts have $E f\ln f=a^2/(2d)+O(a^4)$ by expansion and symmetry. The minimum is convex as a supremum of affine lower bounds, including the limiting value by continuity.

One can instead mix the ideal cosine distribution with a uniform record to get $f_{\rm mix}=1-\gamma+\gamma c z_+$. This gives exactly the same binary table. Its excess information is $D(f_{\rm mix}\Vert f)$ because it uses the same hemispheres, has the same score and has uniform marginal. That excess is positive for $0<\gamma<1$. A controlled visibility does not by itself specify how the record is made. A one-bit mutual information threshold is a necessary condition for a one-bit message with independent shared randomness, not a sufficient simulation protocol.
