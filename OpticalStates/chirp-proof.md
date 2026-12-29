# 39B · Sharp coverage with a single linear sweep

[Reader](chirp.md) · [Frozen question and prior results](chirp-protocol.md) · [Checks](chirp-check.md) · [Upper bound](band-proof.md)

## Result and scope

Use the one-photon model of 39A on $q\in[-W/2,W/2]$, $0<W\le1/2$. Let $F>0$ be fixed and dimensionless. Use amplitude $g$, duration $T=F/g^2$, $v(t)=g e^{-i\phi(t)}$ with $\dot\phi/2=r(t)$ linear and increasing from $-B/2$ to $B/2$. Write $p_g(q)$ for the chance of zero final photons and momentum $q+1$. Define

$$
P(B)=1-e^{-\pi F/B},\qquad H(B)=\tfrac12(1-e^{-\pi F/(2B)}).
$$

* If $B=W$, the uniform mean and each fixed interior probability tend to $P(W)$ as $g\downarrow0$. At both endpoints the limit is $H(W)$.
* If $B=W+2h$, $h\to0$ and $h/g\to\infty$, convergence to $P(W)$ is uniform on the **closed** band. One choice is $h=\sqrt{g/8}$.
* Consequently the supremum over common finite pulses of fluence $F$ is $P(W)$ for both mean and worst starting offset. Neither supremum is a maximum. No positive lower bound on peak strength is needed. The durations in this construction diverge.
* Translating the matched sweep upward by $W/4$ gives limiting mean $3P(W)/4$. A constant pitch at zero gives limiting mean zero, even at these long times, by the all-time off-resonance bound in [38Z](unwrapped-proof.md).

These statements concern the probability of the specified event. A phase varying with $q$ is allowed. All time and energy conventions and the photon premise are those of 39A.

## Why strict at finite time?

Equality in the band bound for the mean requires that the full-line integral of $-\log(1-p)$ outside the band vanish. Thus $p=0$ almost everywhere on an open interval. The transition amplitude $U_{01}(q)$ is entire for a bounded finite pulse. To check this in the infinite ladder use the ordered path estimate in [39A, Step 4](band-proof.md#step-4-remove-the-cutoff). At order $j$ the extra factor for complex $q$ is at most $\exp(2|\operatorname{Im}q|(1+j)T)$ from the total dwell time and maximum photon number. The factorial estimate still converges locally uniformly. The identity theorem would make the amplitude zero everywhere, incompatible with the required positive mean. The infimum over offsets cannot exceed the mean.

## Why only one crossing matters

In the frame following $\phi$ the generator on photon numbers $n\ge0$ is
$$
K_g(\lambda)=D(\lambda)-g(a+a^\dagger),\qquad
D_n=n(n-1)+2\lambda n,\qquad
\lambda=r(t)-q,\qquad \dot\lambda=Bg^2/F .
$$
The incoming bare state is $|1\rangle$ and the tested outgoing state is $|0\rangle$. Dropping levels on the basis of a small instantaneous population can be misleading over a time of order $g^{-2}$. We use projections to control **probabilities** on each part. Work first at a number cutoff $M\ge2$. The bounds below are independent of $M$, so [39A](band-proof.md) permits passage to the full evolution at each fixed $g$.

For any differentiable spectral projection $P(\lambda)$, unitarity and $[K_g,P]=0$ give
$$
\|U(t,s)^\dagger P(\lambda(t))U(t,s)-P(\lambda(s))\|
\le\int_{\lambda(s)}^{\lambda(t)}\|P'(\lambda)\|\,d\lambda .
$$
The same norm bounds the failure of $U$ to carry the initial range into the final one. This estimate does not charge time for a constant projection.

### Outer parts

All the sweeps here have $|\lambda|\le5/8$ for small $g$. For $\lambda<0$ the lowest bare state is $j=1$, for $\lambda>0$ it is $j=0$. For $u=|\lambda|$ the gap is at least $u$. In particular $D_2-D_1=2+2\lambda\ge3/4$ on the incoming side. Near a possible crossing between two **excited** levels only the ground projection is used.

For $u\ge Lg$ with $L$ large, the rank-one perturbed ground projection satisfies
$$
\|P_g-|j\rangle\langle j|\|\le Cg/u,\qquad \|P_g'\|\le Cg/u^2 .
$$
Here and below $C$ may depend on fixed $W,F$. For detail, at a given $\lambda$ take a contour of radius $u/3$ around $D_j$. On it the bare resolvent $R_0=(z-D)^{-1}$ and the products $(a+a^\dagger)R_0$, $nR_0$ have norms at most $C/u$ uniformly in cutoff. This follows by bounding the finitely many low denominators and using quadratic growth at large $n$. The Neumann expansion in $g(a+a^\dagger)R_0$ gives $\|R_g-R_0\|+\|n(R_g-R_0)\|\le Cg/u^2$. The derivative of the resolvent with respect to $\lambda$ is $R_g(2n)R_g$. Subtract the bare derivative before integrating on the contour, held fixed for this local derivative. The bare projection is constant, so multiplying the derivative difference $O(g/u^3)$ by the contour length proves the second bound. The rank stays one by continuity along the perturbation.

The accumulated variation over either outer part $u\ge Lg$ is at most $C/L$. Including the endpoint projection errors, an incoming $|1\rangle$ arrives at $-Lg$ within $O(1/L)$ of that same bare state up to phase. The corresponding statement propagated **backward** holds for the final test $|0\rangle$ at $+Lg$. Hence cutting off both tails costs $O(1/L)$ in probability regardless of their dynamical phases. If the sweep never approaches zero on the positive side, transporting the final test back to the initial time also shows that transfer vanishes.

### Central part

On $|\lambda|\le Lg$ with $Lg$ small the pair $\{0,1\}$ has a fixed gap from all other levels. Use a fixed contour around the pair, for example $|z|=1/2$ once $Lg\le1/8$. The same estimates give $\|\Pi_g-\Pi_0\|+\|\Pi_g'\|\le Cg$, where $\Pi_0$ projects onto the bare pair. Starting from the bare incoming state at the cut, the complement norm remains $O(g)$ by the projection variation estimate, uniformly throughout this central interval. Initial errors from the outer part have already been bounded by unitarity.

Only the $1\leftrightarrow2$ link couples the pair out, with norm $\sqrt2g$. Variation of constants inside the pair therefore costs $O(g^2)$ times at most $2FL/(Bg)$ in duration, or $O(gL)$ in norm. This estimate is local to the crossing. It would not vanish if extended over the entire pulse.

### Exact two-state comparison

Set $s=g(t-t_*)$ with $\lambda(t_*)=0$. Subtract a scalar in the pair. The equation is
$$
i\partial_s b=
\begin{pmatrix}
-Bs/F&-1\\
-1&Bs/F
\end{pmatrix}b .
$$
After rescaling by $\sqrt{B/F}$ this has squared coupling $F/B$ in [Vitanov's conventions, Eqs. (3), (8), (10a)](https://arxiv.org/pdf/quant-ph/9811066#page=3). The infinite passage gives $P(B)$, the passage ending at the crossing gives $H(B)$. A passage starting there gives the same probability by reversing the order of the real symmetric propagator factors, interchanging the two states and using transposition. A coupling sign is removable by a basis sign. Replacing either infinite tail by a cut at $|\lambda|=Lg$ costs $O(1/L)$ by the two-level mixing angle, whose derivative in $u/g$ is $O((u/g)^{-2})$ on those tails.

Combining the three comparisons, provided the sweep extends at least $Lg$ past the crossing on both sides,
$$
|p_g(q)-P(B)|\le C(1/L+gL).
$$
There is the same estimate against $H(B)$ at an exact endpoint, with one outer part absent. For the matched sweep choose $L=g^{-1/2}$. Away from strips of width $\sqrt g$ this gives uniform error $O(\sqrt g)$. The strips themselves cost at most $2\sqrt g/W$ in the mean. For a widened sweep take $L=\min(g^{-1/2},h/g)$, which diverges. Now every offset qualifies, and $P(B)\to P(W)$. With the stated square-root extension the uniform error is $O(\sqrt g)$. The constants are asymptotic and the finite tables do not estimate them.

Finally, for the shifted control, three quarters of the preparation band crosses in its interior and the remaining quarter stays on the positive side except at one boundary. Pointwise convergence and domination by one prove the claimed mean. This argument would need to be reconsidered for a much wider band crossing more than one ground-state resonance, for offset-dependent pulses, loss, a different number input or a phase-sensitive target.
