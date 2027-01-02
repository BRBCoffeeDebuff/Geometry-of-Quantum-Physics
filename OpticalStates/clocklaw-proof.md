# A common reference law from the lower half-plane

[Reader](clocklaw.md) · [Checks](clocklaw-check.md) · [Literature and protocol](clocklaw-protocol.md)

Let $G=(H-E_{\min}I)/\hbar\ge0$ be self-adjoint. Use one unit vector $\psi$ and a fixed POVM $M$ on a standard Borel space. For mixed states purify and tensor $G,M$ with the appropriate identity. Write $P_t$ for the measured law of $e^{-itG}\psi$ and $g=\langle G\rangle$ in the extended sense. No extra timestamp, quantum storage for later measurements or change of the measurement with the unknown duration.

For $s$ real and $\tau>0$ measure, mathematically, $e^{-isG-\tau G}\psi/\sqrt{Z}$ with $Z=\langle e^{-2\tau G}\rangle>0$ and call the result $Q$. In nats,
$$
\int_{\mathbb R}\frac{\tau\,D(Q\Vert P_t)}{\pi[(t-s)^2+\tau^2]}\,dt
\le -\log Z \le 2\tau g. \tag{1}
$$

**Derivation.** Partition the records into finitely many bins with effects $M_j$, probabilities $q_j,p_j(t)$. The bounded analytic vector $M_j^{1/2}e^{-izG}\psi$ in the lower half-plane has squared norm $Zq_j$ at $s-i\tau$. When this is positive project onto the unit vector in that direction. Map the disk to the half-plane sending zero to $s-i\tau$. The scalar log modulus at zero is bounded by its circular means. Pass to boundary values by Fatou on the negative log modulus, nonnegative since the projection has modulus at most one. Strong continuity to finite real boundary points follows by spectral dominated convergence. Uniform boundary angle gives the Cauchy weight in (1). Thus $\log(Zq_j)$ is bounded above by the weighted integral of $\log p_j(t)$. Multiply by $q_j$ and sum, omitting zero terms. Jensen gives the last inequality.

Take increasing finite generating partitions. Their divergences increase to full divergence. Indeed the variational formula $\sup_f\{\int f\,dQ-\log\int e^f\,dP_t\}$ over bounded measurable functions can be approximated by uniformly bounded bin functions using conditional expectations under $(Q+P_t)/2$. Monotone convergence proves (1), including measurability. The first bound is finite even for infinite mean.

**Decisions.** Fix one $s,\tau$. Then $Q\ll P_t$ off a single null set of times. For each fixed delay $d$ both $P_t$ and $P_{t+d}$ dominate that same probability for almost every $t$. They cannot be mutually singular. With fair choices the optimal conditional error $(1-\mathrm{TV}(P_t,P_{t+d}))/2$ is positive almost everywhere, hence also on average under any absolutely continuous prior on $t$. This does not supply a uniform number yet. Hegerfeldt's one-effect theorem by itself leaves a different exceptional set for every choice of event.

**At the edge.** As $\tau\downarrow0$, $Q\to P_s$ in variation. Divide (1) by $2\tau$, use lower semicontinuity and Fatou. For every $s$,
$$
\frac1{2\pi}\int_{\mathbb R}\frac{D(P_s\Vert P_t)}{(t-s)^2}\,dt\le g. \tag{2}
$$
Both sides have units of inverse time. For finite $g$, $P_s\ll P_t$ for almost every $t$ at each fixed $s$, and equivalence holds for almost every pair by Fubini. Interchanging $s,t$ **inside** the integral can fail. Adding a constant frequency with the lower bound held fixed weakens the inequality. An energy eigenstate gives zero on the left.

## Saturation and failures

* Equal superposition of frequencies 0 and 1 with a sum/difference readout gives $p_+(t)=\cos^2(t/2)$, $q_+=(1+\cos s/\cosh\tau)/2$, $Z=(1+e^{-2\tau})/2$. The two amplitudes are $(1\pm e^{-iz})/2$. Their logarithms of modulus are Poisson extensions of the boundary logs (expand $\log(1\pm r e^{-it})$ and take the integrable boundary limit). Hence the first bound in (1) is exact. At $s=0$, periodizing the kernel in (2) gives $\frac{1}{4\pi}\int_0^\pi[-\log\cos^2(t/2)]/\sin^2(t/2)\,dt=1/2$ by parts. Reversed divergence is infinite almost everywhere. For $d=\pi$ errors average $1/2-1/\pi$ over a uniform half-cycle. Orthogonal states allow perfect early discrimination. A single isolated late pair at base time zero also works.
* On $L^2(\mathbb R_+,d\omega)$ take $G=\omega$ and $\psi=\sqrt{2a}\exp(-a\omega)$, $a>0$. Extend by zero and use inverse Fourier transformation and position readout, a normalized POVM. $P_t$ has density $a/(\pi[a^2+(y-t)^2])$, $Q$ the same with center $s$ and width $b=a+\tau$, $Z=a/b$. Integrating a logarithm of squared distance to a pole against a Cauchy density adds the width to the distance of the pole from the real line (Poisson formula, or differentiate in the pole height and use Cauchy convolution, fixing the constant at infinity). Thus $D=\log(((a+b)^2+(s-t)^2)/(4ab))$. One more Cauchy average gives $\log(b/a)$. Integration by parts in (2) gives $1/(2a)=g$. Midpoint decisions at delay $d>0$ give error $\arctan(2a/d)/\pi$. The pure-state squared overlap is $4a^2/(4a^2+d^2)$.
* A [two-sided angle translation](halfwave-proof.md) allows disjoint half-circles. A known start and independent stop clock would disclose the duration. Neither comparison satisfies the hypotheses.

The input dynamics, measurement rule and energy conversion remain premises. The same analytic argument applies to normalized intensities of classical positive-frequency waves with quadratic readout.
