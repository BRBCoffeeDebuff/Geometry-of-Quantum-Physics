# How much of the boundary must we see?

[Reader](windowclock.md) · [Prior art](windowclock-protocol.md) · [Checks](windowclock-check.md)

## A bounded positive interval

Keep the [46W model and notation](randomstrength-proof.md). Only the derivation of its (2) changes. Each residual $f=f_{rj}$ is bounded by 2 throughout the closed upper half-plane and analytic inside. On $I=[a,b]$ sample from $p=P_s/\theta$, where
$$
 \theta=\int_I P_s(x)\,dx=\frac{\arctan(b/s)-\arctan(a/s)}{\pi}>0.
$$
Let $\eta=2\sqrt{2d}(\sqrt{e_0}+\sqrt{e_r})$ use the actual setting-averaged probability. Then the $L^2(p)$ norm of $f$ is at most $\eta$. **Replace each $\eta$ in the energy estimate by**
$$
 \boxed{\eta_* = 2\min(1,\eta/2)^\theta.} \tag{1}
$$
To see this, map the upper half-plane to the disk with $is$ at its center. Apply the submean property to $\log(|f|+\epsilon)$ on concentric circles and let their radii tend to one. The boundary average uses $P_s$. Off $I$ use $|f|\le2$. On $I$ use Jensen and Cauchy–Schwarz with the normalized restriction. Let $\epsilon$ tend to zero. This proves (1), including zero failure, and applies unchanged to ordered evolution. Uniform sampling on $[a,b]$ instead multiplies $\eta$ inside the minimum by at most $\sqrt{(b-a)\sup_I P_s/\theta}$. More generally use the square root of a density ratio bound.

The angle in (1) is the [classical harmonic measure](windowclock-protocol.md). For the broad class of bounded analytic functions choose
$$
 f(z)=2\exp\left(\frac{\log(\eta/2)}{i\pi}
                  [\log(z-b)-\log(z-a)]\right),\quad 0<\eta<2,
$$
using upper half-plane branches. Its modulus is $\eta$ on the open interval and 2 outside, apart from endpoints. At $is$ it attains (1). This rules out a uniform linear estimate in that class for a proper interval. Physical residuals in addition obey $f(0)=0$, continuity and energy constraints. The example need not be a physical response. Optimality within the device model remains open.

## Symmetry and quantized settings

For time-independent generators $z(-x)=\overline{z(x)}$, also true if the generators commute at different times. Then $|f|$ is even, so sampling $[0,M]$ with normalized $P_s$ bounds its norm on $[-M,M]$ with the same error. The measured probability itself need not be even because the readout can be complex. For motion use first $P=|0\rangle\langle0|$, then $Q=|+\rangle\langle+|$ for equal half periods on $(1,i)/\sqrt2$, $\lambda=1$. The difference $|z(x)-\overline{z(-x)}|$ is $2\sin^2(x/4)$ by expanding the two exponentials. Taking the adjoint changes their order. This fits two complementary fractions in each segment.

A finite grid can achieve any prescribed **positive accuracy in the bound** in the limit of adequate calibration, sampling and small enough failure. Draw $x$ then command $g(x)$ with $|g(x)-x|\le h$, using the matching target. By Duhamel, $|z_j(x)-z_j(g)|\le\mathbb E_j\lambda\,h$ even for moving storage. For $j\ne k$ use the uniform mean to sum the two sector means, and add at most $h$ for the ideal phase. Thus replace $\eta$ by
$$
 \eta+[d(1+\delta)+1]h
$$
before applying (1), for the conditional Poisson sampling law. The zero-label residual vanishes. This is an approximation theorem. A fixed finite grid with zero observed failure need not give zero from this inequality. Independently, any nonzero mean uncertainty contributes $s\delta$ to the final budget.

## An alternative with finite mean square strength

On the entire real line, for $A>0$ set
$$
 p_A(x)=\frac{A(A+s)}{x^2+A^2}P_s(x).
$$
Partial fractions (or continuity at $A=s$) give mass one and second moment $sA$. Apply Poisson and Cauchy–Schwarz to $f(z)/(z+iA)$ to obtain
$$
 |f(is)|\le\sqrt{1+s/A}\,\|f\|_{L^2(p_A)} .
$$
In the class of bounded analytic functions, this linear factor is best among all sampling laws of the same second moment. Indeed test $(z+iA)/(1-iz/R)$ and let $R\to\infty$. Its real modulus is dominated by $|x+iA|$, so the ratio tends to $(s+A)/\sqrt{sA+A^2}$ for every such law. Normalizing these bounded functions to supremum 2 leaves the ratios unchanged. This alternative needs both signs and unbounded support, but has finite root mean square. Again no physical extremality follows. The angular geometry comes from positive generators in a fixed representation. It does not derive that representation.
