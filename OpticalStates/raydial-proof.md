# A projective speed limit without a photon-number hypothesis

[Reader](raydial.md) · [Checks](raydial-check.md) · [Literature and protocol](raydial-protocol.md)

## Assumptions and statement

Let $\psi(t)$ be a normalized absolutely continuous pure-state lift on $[0,2\pi]$ in a separable Hilbert space with derivative in $L^2$. The endpoints agree as rays. Parameter $t$ is a preparation label in radians. No common generator, number spectrum or specific optical mechanism is assumed. Define
$$v^2(t)=\|\psi'(t)\|^2-|\langle\psi(t),\psi'(t)\rangle|^2,\qquad
E=\frac1{2\pi}\int v^2(t)\,dt.$$
This is Fubini–Study speed for distance $\arccos|\langle\psi,\phi\rangle|$. A fixed measurement gives a classical record, then the receiver learns $t\bmod\pi$ and must identify the true endpoint under uniform $t$. Perfect mean correctness implies $E\ge1$, sharply. With disclosure before measuring, the sharp lower bound is $1/4$.

### Contraction and a half-circle constraint

Choose a parallel lift by subtracting the scalar connection along the interval. Its derivative norm is $v$ even if a phase remains at closure. Apply an isometry realizing the measurement as in [51C](halfwave-proof.md). For each outcome take the norm $r_y(t)$ of the vector amplitude, so $r_y^2$ is the outcome density. Fubini for the lift and its square-integrable derivative gives $H^1$ slices for almost all $y$. The norm is Lipschitz, hence
$$\int |\partial_t r_y|^2\,dy\le v^2(t),\qquad \int r_y^2\,dy=1.$$
The scalar traces are periodic since any residual phase disappears. This is the square-root form of the [known Fisher-information contraction](raydial-protocol.md).

Perfect distinction requires $r_y(t)r_y(t+\pi)=0$ almost everywhere, hence for all $t$ on each good continuous slice. Each open component of its positive set has length $\ell\le\pi$, with zero boundary values. The first Dirichlet inequality on each interval gives $\int |r_y'|^2\ge(\pi/\ell)^2\int r_y^2$. Sum over disjoint components and integrate over records to prove $E\ge1$. This part works equally for a family of classical laws whose square roots have the stated regularity.

### Attainment and the required number of records

Equality forces every nonzero slice to be a first sine arch on one interval of length $\pi$. Thus it has the form $a_j[\cos(t-\phi_j)]_+$ with $a_j>0$. For a finite record, merge coinciding centers by adding squared weights. The sum of the squared arches is the constant one. At each endpoint its one-sided second derivatives must agree. Each opening arch contributes a jump $2a_j^2$ and each closing arch the negative of that. Cancellation requires equal total weights at opposite centers. One opposite pair alone gives only a multiple of a squared cosine, so at least two pairs are necessary.

Centers $0,\pi/2,\pi,3\pi/2$ with unit amplitudes give a normalized real state of speed one almost everywhere. Measure in its coordinate basis. Opposite directions share no reachable outcome. This achieves the minimum with four records. For three equally spaced centers, normalize the three positive arches together. They cover the circle with no opposed overlap and are bounded away from simultaneous zero. Thus three suffice for perfection but cannot attain equality. Two continuous outcomes would each have to be deterministic at every angle by disjointness, impossible on a connected circle. These statements count **records**, without minimizing Hilbert dimension.

The four-arch orbit is piecewise smooth with corners at the zeros. Smoothing the rising edge by $x\mapsto x e^{-\epsilon/x}$ for $x>0$, zero otherwise, and renormalizing gives smooth exact schemes converging in $H^1$ by bounded derivative and dominated convergence. A finite real analytic preparation cannot do this with any nonzero finite effect, because the analytic outcome probability would vanish on a set of positive measure. Thus mere smoothness is not interchangeable with a finite harmonic implementation.

### What changes with the timing or generator?

Early perfection requires antipodal orthogonality. Each half-turn of a perfect curve has length at least $\pi/2$ by the distance formula. Cauchy–Schwarz over the two halves gives $E\ge1/4$. The ray of $(\cos(t/2),\sin(t/2))$ attains this with a basis chosen after learning the line. A fixed coordinate measurement on this curve has late error $1/2-1/\pi$.

For a fixed orbit $e^{-itG}$ the speed equals the input standard deviation of $G$. Replacing $G$ by $G+\gamma I$ shifts the mean and leaves this cost invariant. Even the mean absolute order in [51D](halfprice.md) refers to a specified physical generator and zero point. If $t=\omega u$ with physical time $u$ and $H=\hbar\omega G$, the bound is on $\Delta H/(\hbar\omega)$, taking that conversion as given. For programmed labels there is no implied elapsed time at all. No lower bound on a single detector deposit follows.
