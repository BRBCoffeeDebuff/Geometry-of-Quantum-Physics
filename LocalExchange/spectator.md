# 72E · What a distant pair leaves behind

[Index](README.md) · [Prior work and test design](spectator-protocol.md) · [Program](spectator.py) · [Data](spectator-data.csv) · [Trials](spectator-trials.csv) · [Recovery](spectator-recovery.csv) · [Replay](README.md#replay)

If a pair of wave packets is prepared far from a meter, we might expect to leave the pair alone and describe everything the meter does by changing only the nearby state. There are two questions. Can we predict every overlap with a test state containing that same distant pair? Do those overlaps account for the entire output?

The first has an exact answer. The second requires an additional test. A residual can escape all fixed comparisons. Equating weak convergence with convergence of lengths would lose precisely that possibility.

![A distant pair changes the distribution of gains sampled. A recovery calculation with too few polynomial directions can report a spurious residual.](spectator.png)

## A limit using products and ordinary locality

Keep [72C](largerscale.md). Let X be a real compact smear with variance one at unit scale. For integer $n\ge1$ define the Hermitian polynomial
$$
D_a=\frac{:X_a^{2n}:}{\sqrt{(2n)!}},
$$
using V in the Wick subtraction at spatial translate a. Express V by a bracket localized in that same region. For instance $D_a=(X_a^2-V)/\sqrt2$ for a pair. Take fixed polynomial vectors $\phi,\psi\in\mathcal D$ and any bounded local apparatus product B. Then

$$
\lim_{|a|\to\infty}\langle D_a\phi,B D_a\psi\rangle
=\langle V^n\phi,B V^n\psi\rangle .
$$

**Proof.** Product form locality for $D_a$ gives the left inner product as $\langle D_a^2\phi,B\psi\rangle$ for sufficiently large separation. On a fixed polynomial vector, $D_a^2\phi$ converges weakly to $V^{2n}\phi$. Indeed, test first against another polynomial vector. All contractions joining a translated field to a fixed one decay with the spatial separation. The only surviving contractions pair the two translated Wick words completely, in $(2n)!$ ways, giving exactly the indicated power of V. The norms are uniformly bounded by applying the same finite pairing estimates to the squared norm. Density extends the weak limit to testing against the possibly nonpolynomial vector $B\psi$. Finally move $V^n$ across B as a form by putting its defining brackets in a remote region. This proves the formula. No strong limit of the packet itself was used.

## The exact residual

Let $\mathcal L_n=\overline{V^n\mathcal D}$ and let $P_n$ be its orthogonal projection. Ask whether a single fixed polynomial vector $\phi$ can fit the output of B with the packet still attached. Allow the choice of $\phi$ to depend on the desired precision, but **not on the separation**. The squared residual is

$$
\begin{aligned}
R_n(B,\psi)
&=\inf_{\phi\in\mathcal D}\lim_{|a|\to\infty}
\|BD_a\psi-D_a\phi\|^2\\
&=\inf_{\phi\in\mathcal D}\|B V^n\psi-V^n\phi\|^2\\
&=\|(I-P_n)B V^n\psi\|^2 .
\end{aligned}
$$

Expand the first square and apply the overlap result to $B^\dagger B$, B and identity. The final equality is orthogonal projection. This proves the claim even for a nonunitary B. It says nothing about the order of limits with increasingly elaborate fits tuned to each a. In particular no proof here assigns a nonzero residual specifically to high particle number.

Recovery at arbitrary accuracy on all inputs for B and its adjoint means precisely that $\mathcal L_n$ reduces B. Equivalently compressing to this space preserves the products $B^\dagger B$ and $B B^\dagger$, the [standard multiplicative-domain criterion](spectator-protocol.md). The excess of the compressed square over the square of the compression is a positive operator. At $n=1$ the discarded space is $\ker S^*$ for minimal scale S. It can be larger than $\ker S$. In a single fixed positive scale, $\mathcal L_n$ is everything and the residual is zero. The same holds on the positive part of a fully resolved direct integral with dense weighted polynomials and a meter preserving the separate zero sector.

This is a **conditional test**, not an assertion of perfect recovery from spacelike commutation. A nonzero residual is orthogonal to the fitted family in the limit. The operator B acts only where it is localized throughout.

## What happens to the observed mean?

Consider the normalized vector $D_a\Omega/\|D_a\Omega\|$. Its limiting local statistics are those of $V^n\Omega/\sqrt{m_{2n}}$, with $m_j=\langle V^j\rangle$. If the gain can be resolved, the preparation weights the original scale distribution by $v^{2n}/m_{2n}$. This is a change of prepared ensemble. Applying a field polynomial and normalizing is neither a deterministic operation nor a method to signal across space.

In a Gaussian realization let the unscaled remote and local quadratures have real correlation r. Use the cosine of the scaled local reading, in phase units. With fixed $v$ the expectation between normalized packets is
$$
e^{-v/2}L_{2n}(vr^2),
$$
where L is a Laguerre polynomial. Decompose the measured quadrature into a component along the packet and an independent one. The ordinary number-state characteristic function on the first and the vacuum Gaussian on the second give the formula. The program checks it against finite oscillator exponentials with cutoffs 9 and 32, and against two-variable integration at orders 8 and 30 with squared normalized Hermite weights. At the refined settings both agree within $10^{-9}$.

With equal probabilities at .5 and 1.5, the unchanged mean is .62558. At zero overlap the pair gives .50301 and four excitations give .47610. With independently synthesized weighted inputs the two-packet sample at 20,000 launches gave .49594 with standard error .00382. Both sizes pass with seed 72005. In the registered pair comparison reject the unchanged model below .56430 (use the exact midpoint in calculation). Under absolute mean bias .01 the two Hoeffding bounds are below $3.78\times10^{-12}$ for a bounded score in $[-1,1]$. Calibrate gain mixture and packet normalization independently, check residual overlap, phase, acceptance and dark outcomes. Include missed launches in the score or bias budget. A classical Gaussian mixture reproduces the limiting cosine data.

The [second calculation](spectator-recovery.csv) fits a phase multiplication on five distinct positive scales. For a pair the degree-zero squared residual exceeds .70. By degree four all values can be interpolated and the residual drops below $10^{-20}$. This deliberately incomplete fit shows why a finite cutoff cannot prove irrecoverable loss.

**Next question.** How much follows if just a pair and four excitations are recoverable, even only on the scale-weighted vacuum inputs? That would be a physical restriction on how a distant packet behaves, distinct from the original operator-domain requirement.
