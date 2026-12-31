# Optimal auxiliary displacement for one binary law

[Reader](writtenpower.md) · [Checks](writtenpower-check.md) · [Literature and protocol](writtenpower-protocol.md)

## Setup

Keep the Gaussian sheet experiment of [56R](extralight-proof.md). Write $u=A/a=\|s\|^2>0$. The observed edge in whitened coordinates is $Z\sim N(2s,I)$. An additional deterministic mean shift of zero trace is seen in independent standard Gaussian coordinates $W$ with mean vector $b(s)$. Indeed projecting the Gaussian driving noise against any orthonormal finite-energy profiles produces these coordinates. In a separable infinite-dimensional space this means a sequence of independent normals, with shifts in $\ell^2$, not a normal vector of finite norm. Along any single shift the likelihood ratio uses only its scalar projection. Relative to blank take $b(0)=0$ and require $\|b(s)\|\le t$ at this power. The total two-sided ratio is bounded by

$$
 1+\frac{t^2}{4u},
$$

since the extra cost is $a\|b(s)\|^2/2$ and the two harmonic halves cost $2au$. Require a single click probability function of the observations with blank rate at most $\delta\in(0,1)$. The target pulse rate is $p(u)=1-(1-\delta)e^{-\eta u}$.

## Why one added coordinate suffices at a fixed radius

At fixed $z$ let $\beta(z)$ be the conditional click probability with unshifted $W$. Gaussian likelihood ordering gives the sharp conditional upper bound

$$
 G_t(\beta(z))=\Phi(\Phi^{-1}(\beta(z))+t).
$$

This is the [standard normal testing tradeoff](writtenpower-protocol.md), extended continuously at zero and one. It follows by taking the upper tail of the projection on $b(s)$ and allowing the full norm $t$. The same upper bound is attained **simultaneously in every direction** by writing $t$ along one fixed coordinate and comparing it with $\Phi^{-1}(1-\beta(z))$. This allows arbitrary private randomness in the original rule. No alignment advantage remains for a more complicated hidden shape.

For a uniform sphere of directions in $\mathbb R^d$, average the power. The remaining likelihood ratio for the edge is

$$
 L_d(z)=e^{-2u}E_{\theta}\exp(2\sqrt u\,\theta^\top z)
       =e^{-2u}{}_0F_1(d/2;u\|z\|^2).
$$

The equality follows by expanding the exponential and using the even moments $(1/2)_j/(d/2)_j$ of one sphere coordinate. The optimal level-$\delta$ rule thresholds $\log L_d(Z)+tW_1$ with the constant absorbed into the cutoff. It is rotationally invariant, so its average power equals its worst-direction power. This proves the minimax result for one power. It does not assert that these finite-dimensional optimal readers coincide across different powers.

## One law simultaneously at all powers in unbounded dimension

Use $J$ orthonormal real directions with a hidden fair sign. Under blank the edge likelihood of this mixture is the average of $e^{-2u}\cosh(2\sqrt u Z_j)$ for $1\le j\le J$. The terms are independent of mean one and variance $\cosh(4u)-1$. Thus its total variation distance from blank is at most

$$
 \epsilon_J=\frac12\sqrt{\frac{\cosh(4u)-1}{J}}.
$$

Apply this to the bounded function $G_t(\beta(z))$. It is concave in its probability argument, since the derivative at $x$ is $\exp(-t\Phi^{-1}(x)-t^2/2)$. Jensen's inequality gives

$$
  p_{\rm worst}\le p_{\rm average}\le G_t(\delta)+\epsilon_J.
$$

This finite bound requires only the average over the stated randomly selected directions. In an unlimited family, demand the target for **all** directions and send $J$ to infinity. Necessarily

$$
 t\ge t_*(u)=\Phi^{-1}(p(u))-\Phi^{-1}(\delta).
$$

Equality holds for all $u$ at once. Use the same coordinate with mean $t_*(u)$ and the same threshold $\Phi^{-1}(1-\delta)$, ignoring $Z$. It follows that $1+t_*^2/(4u)$ is the sharp direction-uniform cost ratio at every power in this model. This limit presupposes access to arbitrarily many independent calibrated input shapes. It is not a claim about an apparatus of specified finite bandwidth.

At weak power $t_*(u)\sim(1-\delta)\eta u/\phi(\Phi^{-1}\delta)$, giving a ratio tending to one. At high power the Gaussian log-tail asymptotic gives $t_*(u)/\sqrt{2\eta u}\to1$, hence ratio $1+\eta/2$. For $\delta=0$ finite shifts are still absolutely continuous and no positive response is possible. A perfectly informative source label violates the observation model. All of these claims concern deterministic changes of the mean with fixed noise.
