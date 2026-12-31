# 27B · Composition, free outputs and local motion

[Reader explanation](cuts.md) · [Earlier quadratic result](join-proof.md) · [Literature and protocol](cuts-protocol.md)

## Complete states at every cut

Consider a connected smooth manifold $M$ without boundary. On each subinterval $[s,t]$ use the restriction of one integral $\int_s^t L(u,x,\dot x)\,du$ with $L$ twice continuously differentiable. Assume a positive definite velocity Hessian and a smooth velocity minimizer $b(u,x)$ at each point, for example by fiberwise superlinearity. End times are fixed. Prescribe the initial state, allow any final state, and add no other terminal or corner costs. Curves may be concatenated. Assume a minimum exists for every start and interval, each minimizing curve is smooth through its one-sided endpoints, and its free output is unique. Denote the output by $F_{st}(x)$.

**Theorem.** Suppose every $F_{ut}$ is injective and the observed maps compose for every $s<u<t$,

$$
 F_{st}=F_{ut}\circ F_{su}.
$$

Then every minimizing path obeys $\dot x=b(u,x)$, and $L(u,x,b(u,x))=c(u)$ is independent of $x$. Conversely if that last property holds and the smooth drift has solutions for the whole time range, its trajectories are the unique minima and their maps compose and are injective.

**Proof.** Take a minimizer $\gamma$ from $x$ to $F_{st}(x)$. An improvement on any suffix would improve the whole path. Thus $F_{ut}(\gamma(u))=F_{st}(x)$. Injectivity and composition imply $\gamma(u)=F_{su}(x)$. The prefix minimizes for that endpoint by the same replacement argument. Since its endpoint is a free optimum, it is also a free-end minimizer. This deduces consistency of the histories from output data.

Write $p=\partial_v L$. Integration by parts in a coordinate chart leaves the boundary term $p(u)\,\delta x(u)$ for each free prefix. Hence $p(u)=0$ for every interior $u$. Strict velocity convexity gives $\dot\gamma=b(u,\gamma)$. The Euler–Lagrange equation now gives $\partial_x L=\dot p=0$ there. Along the minimizing velocity the differential in $x$ of $L(u,x,b(u,x))$ is just $\partial_x L$, since the term with $\partial_v L$ vanishes. These identities hold at an arbitrary initial state by one-sided continuity applied to paths starting there. Connectedness gives the common $c(u)$. Conversely $L-c$ is nonnegative and vanishes only on the specified drift. The drift attains the lower bound, and uniqueness of solutions both forwards and backwards gives the claimed maps. No global minimization is needed once $b$ is given. This argument uses standard [free-end transversality and dynamic programming](cuts-protocol.md#prior-work).

For instance, for **any** smooth complete vector field $b$ one can take $L=\tfrac12\|v-b\|_x^2$ with an arbitrary Riemannian metric. This is the classical Mañé construction. A quartic addition $\lambda\|v-b\|_x^4$ with $\lambda>0$ changes transverse costs without changing any optimal paths. If the cost is even in velocity, strict convexity forces $b=0$. No moving reversible wave follows under these assumptions. A connection or other preference for a direction changes that premise. A length homogeneous of degree one in velocity does not satisfy the Hessian assumption. The theorem does not cover that case, path sums or prescribed future outcomes.

## One cut and finite precision

The following separate bound needs a compact connected Riemannian state space without boundary. Let $F$ be the first section's isolated output homeomorphism, $G$ the second's isolated output homeomorphism, and $H$ the continuous joined output map. Let $C(x,y)$ be the first section's minimum with fixed endpoints, smooth in $y$ near its free end $F(x)$. Let $V(y)$ be the second's free value, continuously differentiable. These are additional regularity assumptions on endpoint values. They can fail even for smooth integrands.

Suppose $\operatorname{dist}(G^{-1}H(x),F(x))\le\delta$ for every input, with $\delta$ strictly below the injectivity radius. It suffices to know a uniform output error $\epsilon$ and a Lipschitz constant $B$ for $G^{-1}$, taking $\delta=B\epsilon$. Suppose $\|\nabla^2_y C(x,y)\|\le K$ throughout the corresponding closed balls. Then

$$
 \sup_y\|\nabla V(y)\|\le K\delta,\qquad
 \max V-\min V\le K\delta\,\operatorname{diam} M .
$$

Indeed the joined intermediate point is $m(z)=G^{-1}HF^{-1}(z)$ where $z=F(x)$. It minimizes $C(x,y)+V(y)$. The continuous map $m$ is homotopic to the identity via short geodesics, so it has mod-two degree one and is onto. Equivalently, a missing point would make the top-dimensional mod-two fundamental class map to zero. At each $m(z)$, the gradient of $V$ cancels that of $C$. The latter starts at zero at $z$ and grows by at most $K\delta$ by integrating its covariant derivative with parallel transport. Surjectivity gives the first inequality everywhere. Integrating along minimizing geodesics gives the second.

An exact single join thus forces a constant downstream value under these hypotheses. It does not force that section's internal velocity law. The gradient coefficient is attained in the example below. Cost units are arbitrary. Without an independent bound on $K$, multiplying the full cost by a constant leaves the motions untouched while magnifying all gradients. Finite samples alone do not supply a uniform $\epsilon$.

**Why require an invertible second map?** In a one-interface value model take first cost $\tfrac12(y-x)^2$ and second cost $\tfrac12 y^2+\tfrac12 z^2$ on real variables. The second always ends at $z=0$. Every complete output agrees with composition, yet the joined intermediate point is $x/2$ and the isolated one $x$. This is a counterexample at the level of endpoint costs with a reset. A regular reversible section cannot implement such a reset on the complete state. In fact, when the Euler–Lagrange equation gives a unique backward flow, coinciding free terminal states and momenta already imply the same initial state.

## A periodic counterexample to sparse checks

Use a phase circle of circumference $2\pi$, dimensionless intervals of length one and the shortest wrapped angular displacement. For the first interval take $L_1=\dot x^2/2$, giving $C(x,y)=d(x,y)^2/2$. For $0\le s\le1$ in the second set

$$
 U(y)=\frac{a}{k^2}(1-\cos ky),\qquad
 L_2=1+\tfrac12\dot y^2+U(y)-(1-s)U'(y)\dot y,\quad a=0.35.
$$

Here $k$ is a positive integer. Completing the square gives $L_2\ge 1-a^2/(2k^2)>0$ with unit velocity Hessian. The last two terms are $-d[(1-s)U(y)]/ds$. Integrated over the complete section they add only $U(y_{\rm entry})$. The free second cost is $V(y)=1+U(y)$ with constant optimal path. There is no separate interface term in the integrand prescription, but the construction **is equivalent** to a charge at the join. That is intentional. It illustrates the ambiguity in boundary terms of a free-output problem. If one insists on a spatially homogeneous guide this particular example is excluded.

Both isolated full maps are the identity. The joined shift $t=y-x$ minimizes $t^2/2+U(x+t)$ for $-\pi\le t\le\pi$. Its unique solution satisfies

$$
 t=-(a/k)\sin(k(x+t)).
$$

The derivative of the stationarity equation, with all terms moved left, is at least $1-a>0$. Thus $|t|\le a/k$ with equality at $x=\pi/(2k)+a/k$. Here $K=1$ and $\sup|V'|=a/k$. For $k=4,8$ the four quarter-turn probes all give exactly zero. For $k=1$ they detect a shift. For $a=0$ the whole effect vanishes. These curves are possible under the stated minimum. They would violate exact composition for all inputs. They represent a diagnostic model of an error, without evidence of such a cost in a physical waveguide.

## A phase the analyzer cannot see

If the state is a bundle with a free common circle action and the cost is invariant under the lifted action, minimize over vertical velocity at each point for a prescribed base velocity. Assume existence, smooth strict convexity, unrestricted terminal phase and a regular quotient. In a local trivialization the optimal vertical velocity is independent of the fiber angle and solves $\partial_{\dot\phi}L=0$. It integrates along any base path from the chosen initial phase, with coordinate changes patched at overlaps. Its value gives the reduced integrand on the quotient. The velocity Hessian there is the positive Schur complement of the vertical block. Thus the reduced problem has precisely the same base minima and the theorem applies under its remaining assumptions. This is zero-momentum [Routh reduction](cuts-protocol.md#prior-work).

Remove symmetry while keeping the same readout. On a torus of relative angle $x$ and common angle $\phi$, assign $L=\dot x^2/2+L_{\rm trial}(\phi,\dot\phi)$ using the two successive costs above for the hidden coordinate. Every relative map on every subinterval is the identity for every initial lift. The hidden history still shifts at the chosen join. This explicitly breaks common-phase invariance through $U(\phi)$, requiring a preferred phase reference if taken physically. It cannot be inferred from any relative reading alone.

## What could be measured?

Use two equal amplitudes with prepared relative phase $x$ and a fixed relative quadrature offset at the analyzer, whose reference tracks the known preparation. The positive fraction is
$|1+\exp[i(t-\pi/2)]|^2/4=(1+\sin t)/2$.
Ordinary transport with calibrated phase delay removed gives $1/2$ in both classical power and the ideal single-excitation readout. For $k=4$ and $x=\pi/16$, the stationary shift is $-0.0487194$ rad and the fraction is 0.475650. At this input a relative quadrature error of 0.002 rad alone can spend the entire 0.001 bias allowance since the slope is at most $1/2$. Independent phase, visibility, incident power, loss and meter calibrations must share that allowance. A common local apparatus has no remote setting. Record all launches and times. A detector that drops weak outputs would invalidate the comparison.

For one predeclared comparison with the ideal reference, use $b=0.001+\sqrt{\log(200)/(2N)}$ and reject a specified probability $p$ only for $|\hat p-p|>b$. In the [synthetic test](cuts-test.csv) using independent Bernoulli readings at the trial probability and seed 270100, $N=20000$ gives $b=0.012509$. The interval excludes $1/2$ and includes the trial value. A real unchanged result could instead reject this fixed periodic perturbation. It would not establish exact composition. At least 21,214 readings suffice for $2b$ below the predicted separation. Distinguishability of these two prescriptions gives no way to identify a real discrepancy uniquely with temporal geometry.

[Independent bounded minimization and root solving](cuts.py) agree within $3\times10^{-8}$ rad. A nonconstant trial path also checks the integrated boundary term by quadrature to $10^{-10}$. The [32, 128 and 512 point scans](cuts-grid.csv) approach the analytic peak 0.0875 rad at $k=4$ while the sparse check stays zero. [Phase table](cuts-phase.csv) · [Plot](cuts_plot.py) · [Reproduction](README.md#reproduction).
