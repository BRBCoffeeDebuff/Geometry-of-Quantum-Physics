# A sharp inverse result for a translated pattern

[Reader](edgeclock.md) · [Checks](edgeclock-check.md) · [Literature and protocol](edgeclock-protocol.md)

Use $\theta=-\omega t$, $d\mu=d\theta/(2\pi)$, and excited frequencies $n\omega$ for $n\ge0$ integral, with any degeneracies. The dimensionless budget is $B=\langle N\rangle$, energy above the chosen floor divided by $\hbar\omega$. A phase reference and arbitrary fixed measurement are available. Let $P_\theta$ denote its probability law. Define $K(u)=\csc^2(u/2)$ off the diagonal.

**All records.** Periodize [51L, Eq. 2](clocklaw-proof.md) using $\sum_k (u+2\pi k)^{-2}=K(u)/4$ and average the anchor. This gives
$$
B\ \ge\ \tfrac14\iint K(s-t)D(P_s\Vert P_t)\,d\mu(s)d\mu(t)
 =\int \mathcal C[p_y]\,d\nu(y), \tag{1}
$$
where $\nu=\int P_s d\mu(s)$ and $p_y(s)$ is the posterior phase density under a uniform prior. Explicitly,
$$
\mathcal C[p]=\tfrac18\iint K(s-t)[p(s)-p(t)][\log p(s)-\log p(t)]\,d\mu(s)d\mu(t).
$$
Use zero for both values zero, infinity when just one is zero. Every $P_s\ll\nu$ since the probability of a fixed event is continuous in $s$. A joint density exists on standard Borel spaces by Radon–Nikodym on the product, sufficient up to null sets. Symmetrize divergence before exchanging the nonnegative integrals. For finite $B$ almost every posterior has unit mass and finite $\mathcal C$.

**Sharp for any shift pattern.** Suppose $P_\theta(d\phi)=p(\theta-\phi)d\mu(\phi)$ for a prescribed normalized nonnegative profile $p$. The right side of (1) is exactly $\mathcal C[p]$. If finite, $p>0$ almost everywhere and $\log p\in L^1$. Indeed $K\ge1$ and one can fix a point of finite inner integral where $p$ is finite and positive. This controls the negative log where $p$ is below half that value. The positive log is dominated by $p$.

Form the analytic outer function
$$
F(z)=\exp\left\{\tfrac12\int\frac{e^{it}+z}{e^{it}-z}\log p(t)\,d\mu(t)\right\}
=\sum_{n\ge0}c_n z^n .
$$
Poisson extension and Jensen give its Hardy norm one and squared boundary modulus $p$ almost everywhere. By [Carleson's formula](edgeclock-protocol.md) and Parseval,
$$
\mathcal C[p]=\frac1\pi\int_{|z|<1}|F'(z)|^2\,d^2z=\sum_{n\ge0} n |c_n|^2.
$$
Equivalently divide the Dirichlet integral for the two real components by $2\pi$. Prepare the amplitudes $c_n$. Map the number basis isometrically to $e^{-in\phi}$ and read $\phi$ on the full circle. This canonical phase POVM has the required distribution at every angle and attains the lower bound. Infinite cost excludes finite mean. A zero arc is impossible, a single zero can be harmless as with $(1+z)/\sqrt2$.

**An average histogram.** If only the distribution of the difference $\theta-\phi$ is specified under a uniform input, average the full law over simultaneous rotations of both arguments. This produces the sliding pattern with that histogram. Joint convexity of divergence makes (1) no larger under this averaging. Thus the same minimum holds for this weaker constraint, though an actual fixed apparatus need not be covariant. For an arbitrary list of conditional laws we have only established a lower bound. The outer phases for different records need not describe a single free evolution.

**Control.** For $0\le a<1$ compare $(1+az)$ and $(a+z)$ divided by $\sqrt{1+a^2}$. They have the same modulus on the circle. The first is outer with energy $a^2/(1+a^2)$. The second carries an additional inner factor of modulus one, giving total $1/(1+a^2)$. Multiplication by $z^k$ hides another $k$ units. The phase reference, Born rule, generator and level spacing remain inputs.
