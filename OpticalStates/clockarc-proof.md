# One-sided harmonics and the full energy versus error curve

[Reader](clockarc.md) · [Checks](clockarc-check.md) · [Literature and protocol](clockarc-protocol.md)

Use [51O](clockrate-proof.md). On the Hardy subspace of nonnegative harmonics let $N$ be the order, $W$ multiplication on the full circle by $1_{|\theta|>\pi/m}$, $T_W=P_+WP_+$ compressed to that subspace. Define for $t>0$
$$
H_t=N+tT_W,\qquad \lambda(t)=\min\operatorname{spec}H_t,\qquad
e_*(B)=\sup_{t>0}\frac{\lambda(t)-B}{t}. \tag{1}
$$
Here $t$ is a penalty, unrelated to elapsed time. The last equality is the claim.

**Why one arc.** Each saved record has a normalized posterior density $p$ under the uniform input, and a correct set of measure $1/m$. Replace $p$ by its symmetric decreasing rearrangement $p^*$ about zero. Sorting gives at least as much mass to the central arc as the previous correct set. Also $\mathcal C[p^*]\le\mathcal C[p]$ in [51N](edgeclock-proof.md). To see this first clip values to $[1/L,L]$ and cap the kernel by a constant. In the expanded product the same-point terms depend only on the distribution of values. The cross term is a negative multiple of the convolution integral with factors $p$ and $\log p+\log L$, which increases under simultaneous rearrangement by the [circle Riesz inequality](clockarc-protocol.md). Clipping commutes with rearrangement. Remove both cutoffs by monotone convergence on the original nonnegative difference product.

For finite cost use the outer wave with modulus squared $p^*$. Its mean plus $t$ times its wrong mass is at least $\lambda(t)$. Integrate this scalar inequality over all records and apply 51N. This proves the lower bound in (1) without assuming a particular prior readout. Conversely use a ground vector as the input coefficients and measure canonical phase followed by nearest-candidate decoding. Its mean plus penalized error equals $\lambda(t)$, with identical risk at every true angle. This construction needs a phase reference.

**Why every finite mean occurs.** The positive-order diagonal has compact resolvent and the perturbation is bounded. With unilateral shift $S$, $S^*H_tS=H_t+1$. The range has codimension one so eigenvalue interlacing gives successive gaps at least one. The simple isolated ground value varies analytically. Differentiation gives $e(t)=\lambda'(t)$, $B(t)=\lambda(t)-t\lambda'(t)$. The second derivative is strictly negative. It equals minus twice the quadratic form of the reduced inverse of $H_t-\lambda$ on the component of $T_W f$ orthogonal to a normalized ground state $f$. If this component vanished, $f$ would also diagonalize $N$. A single harmonic cannot diagonalize $T_W$, whose adjacent entries are $-\sin(\pi/m)/\pi$.

Thus $B(t)$ grows strictly from zero. The [51O construction](clockrate-proof.md) makes error arbitrarily small at finite mean, implying $\lambda(t)/t\to0$ by comparison with each fixed competitor. Hence $e(t)\to0$. Its mean must diverge by the finite converse in 51O. This covers all $B>0$ without any mixtures. At zero, the constant gives error $1-1/m$, also the small-$t$ limit of $\lambda(t)/t$.

The matrix elements of $T_W$ are $\delta_{jk}-\mathrm{sinc}((j-k)/m)/m$ with normalized sinc. Perturbing the constant at zero gives
$$
\lambda(t)=(1-1/m)t-A_m t^2+O(t^3),\quad
A_m=\sum_{j\ge1}\frac{\sin^2(\pi j/m)}{\pi^2 j^3}.
$$
For two candidates $A_2=7\zeta(3)/(8\pi^2)$, half the two-sided coefficient. If the correct arc is repeated under $\theta\mapsto k\theta$ with $k=m+1$, it still selects one point per list. Splitting by harmonic residue modulo $k$ gives lowest value $k\lambda(t/k)$, strictly worse by concavity. This tests a valid disconnected rule.
