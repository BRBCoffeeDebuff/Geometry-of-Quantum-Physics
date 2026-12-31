# A strict loss from imposing one trajectory on a full radiation field

[Reader](onesky.md) · [References](onesky-protocol.md) · [Checks](onesky-check.md)

## Exact model and units

One prescribed point charge $Q\ne0$ moves in flat space for laboratory duration $T$. Use $t=t_{\rm lab}/T$ and dimensionless position $X(t)=x_{\rm lab}/(cT)$ in $\mathbb R^3$. Assume $X\in H^2(0,1)$, with $X$ and $\beta=X'$ zero at both ends, continued by zero, and $\max|\beta|<1$. The comparison branch stays at rest. We include all radiative directions at null infinity, with no other sources or radiators. No radiation reaction dynamics or energy supply for the drive is inferred.

For a unit viewing direction $n$ set $P_n=I-nn^\top$, $u=t-n\cdot X(t)$, $Y_n(u)=P_n X(t(u))$ and $g_n=Y_n''(u)$. Since $u'=1-n\cdot\beta>0$, every retarded interval is exactly $[0,1]$. Up to an overall sign the Liénard–Wiechert radiation field at large radius $r$ is $Q g_n/(4\pi\epsilon_0 c r T)$. Indeed $Y_n'=P_n\beta/(1-n\cdot\beta)$. Both the zeroth and first moments of $g_n$ vanish by the endpoint conditions. See the [trajectory transform](onesky-protocol.md) and [line calculation](../Receivers/memory-proof.md).

Use $\langle h\rangle_\Omega=(3/8\pi)\int_{S^2}h(n)\,d\Omega$, chosen so $\langle|P_n e|^2\rangle_\Omega=1$ for a unit vector $e$. With $K_Q=Q^2/(6\pi\epsilon_0 c)$ of dimension action, standard angular flux and Liénard power give
$$
 B=\frac{T E_{\rm rad}}{K_Q}=\langle\|g_n\|_2^2\rangle_\Omega
 =\int_0^1 \gamma^6(|\beta'|^2-|\beta\times\beta'|^2)\,dt,\qquad
 \gamma=(1-|\beta|^2)^{-1/2}.
$$
Define $J=\langle(g_n,A_2 g_n)\rangle_\Omega$ by the [unit interval operator](softrecord-proof.md) componentwise. Then $\mathcal A_{\rm rad}=K_Q J$. Our efficiency $J/B=\mathcal A_{\rm rad}/(TE_{\rm rad})$ is defined for $B>0$. Smaller coherent visibility at fixed budget means larger $J/B$ only with the separate assumption $V=\exp(-K_Q J/(2b))$.

## Strict inequality in any spatial direction of motion

**For fixed $0<B<\infty$ the supremum of $J/B$ over these trajectories is strictly less than $C_2$.** There is no claim of a sharp trajectory-specific maximum.

Let $\phi$ be the unit even maximizing scalar mode from 47B and $F(u)=\int_0^u(u-s)\phi(s)\,ds$. Let $a(n)=\int g_n\phi\,du$. By the strict second eigenvalue bound $C_3<C_2$,
$$
 C_2 B-J\ge(C_2-C_3)\langle\|g_n-a(n)\phi\|_2^2\rangle_\Omega. \tag{1}
$$
Suppose a sequence approaches equality with fixed $B$. Put $p=\gamma\beta$. Splitting acceleration along and perpendicular to motion shows $|p'|^2=\gamma^6|\beta'_\parallel|^2+\gamma^2|\beta'_\perp|^2$ whereas the power integrand has $\gamma^4$ in the perpendicular term. Thus $\|p'\|_2^2\le B$ and $\|p\|_\infty\le\sqrt B$ by the starting rest condition. This gives a common strict speed limit below one. A subsequence of $p$ converges uniformly by the $1/2$-Hölder bound. The trajectories then converge in $C^1$, and all inverse retarded times converge uniformly in $(u,n)$ by the speed limit.

The corresponding $Y_n$ converge uniformly. Integrating the residual in (1) twice from zero shows that $Y_n-a(n)F$ tends to zero in the joint $L^2$ norm. Since $\|F\|_2>0$, the vector coefficients converge in angular $L^2$ to a limit $a_*$ with $\langle |a_*|^2\rangle_\Omega=B$. The limiting trajectory therefore satisfies
$$
 P_n X(t)=a_*(n)F(t-n\cdot X(t))\quad\text{for all }n,t .
$$
Here take the continuous representative obtained by projecting the limiting apparent displacement onto $F$. This step prevents loss of the whole trajectory in a weak limit of highly oscillatory accelerations.

For any pair of times their two positions project to collinear vectors in every view. Otherwise choose $n$ perpendicular to their span. The trajectory is consequently confined to a line through the origin. Write $X=e x$. For $\mu=n\cdot e\in(-1,1)$, cancel $P_n e\ne0$ to obtain $x(t)=h(\mu)F(t-\mu x(t))$. Since each retiming is onto, $|h(\mu)|=\|x\|_\infty/\|F\|_\infty>0$. Continuity fixes its sign. Differentiation in $\mu$ at zero now gives $x(t)x'(t)=0$. Thus $x^2$ is constant and zero, contradicting $B>0$. This proves the strict supremum statement.

## An explicit bound on a line

Remove the angular factor and put $g_\mu=d^2 x(t(u))/du^2$. Then $g_\mu=x''(t)/(1-\mu x')^3$. Use normalized angular weight $3(1-\mu^2)d\mu/4$. Write $S=\int x^2 dt$. Integrate by parts twice and change variables back to $t$:
$$
 \int(u-\tfrac12)^2g_\mu\,du=2\int x\,dt,\qquad
 \int(u-\tfrac12)^3g_\mu\,du=6\int(t-\tfrac12)x\,dt-3\mu S.
$$
The mixed term uses $\int(t-1/2)xx'\,dt=-S/2$ and $\int x^2x'\,dt=0$. The coefficient against $\sqrt7 P_3(2u-1)$ is 20 times the second displayed moment times $\sqrt7$, because all lower odd terms have zero integral. Its mean square over angles is at least $5040 S^2$ since the angular mean of $\mu^2$ is $1/5$. It is orthogonal to $\phi$. Thus if $r^2$ denotes the mean residual squared in (1) divided by $B$,
$$
 r^2\ge5040 S^2/B,\quad J/B\le C_2-(C_2-C_3)r^2 .
$$

For a bound in terms of $B$ alone put $w=\sqrt5 P_2(2u-1)$ and $\rho=|(\phi,w)|$. By the [certified constants](softrecord-check.md),
$$
 \rho^2\ge\frac{5/(12\pi)-C_3}{C_2-C_3} > .83^2.
$$
The coefficient of $w$ in $g_\mu$ is $12\sqrt5\int x\,dt$ for all directions. By the angular norm triangle inequality and Cauchy–Schwarz applied to the complement of $\phi$,
$$
 \sqrt{720S/B}\ge\rho\sqrt{1-r^2}-\sqrt{1-\rho^2}\,r.
$$
If $r<.25$ the right side exceeds .66. Substitution in the cubic-moment bound gives
$$
 \boxed{\quad J/B\le C_2-(C_2-C_3)\min\{1/16,\ .0018 B\}.\quad} \tag{2}
$$
The coefficients here are deliberately conservative. This calculation also identifies an observable odd mode, even for time-symmetric $x$.

## Limits

Take $x=\epsilon F$ along one axis. The endpoint conditions hold. As $\epsilon\downarrow0$, $g_\mu/\epsilon\to\phi$ in $L^2$ uniformly in direction by continuity of $\phi$, uniform convergence of the retiming and the speed bound. Thus $B/\epsilon^2\to1$ and $J/B\to C_2$. At fixed charge and duration the radiated energy goes to zero. Keeping the same energy in this construction requires changing the charge or duration. Abstractly allowing a separate waveform $P_n e\,\phi$ for every angle also attains $C_2$, with no single-trajectory requirement. With zero motion there is no radiation and the ratio is undefined. Without a position return even the first moment need not vanish and the two-moment bound is inapplicable. Dropping velocity return can introduce the infrared divergence. Both cases are illustrated in [32N](../Receivers/memory.md).
