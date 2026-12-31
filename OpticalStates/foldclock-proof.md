# Folding a freely evolving clock into whole turns

[Reader](foldclock.md) · [Checks](foldclock-check.md) · [Literature and protocol](foldclock-protocol.md)

Use angular time $u=\omega t$, $G=(H-E_{\min})/(\hbar\omega)\ge0$ and mean $B$. Allow arbitrary spectral type. Purify if needed. The state at $u$ is $\psi_u=e^{-iuG}\psi$. Choose $u$ uniformly in $[0,2\pi K]$ with $K$ a positive integer. The receiver obtains one classical measurement by a fixed POVM and then learns $u\bmod(2\pi/m)$, and must identify $u\bmod 2\pi$ among the candidates. The cycle index is hidden. Denote its actual mean error by $e_K$ and the ladder optimum in [51P](clockarc-proof.md) by $e_*(B)$.

### Finite comparison

For any $\eta>0$ introduce an independent nonnegative auxiliary frequency $V$ with density $|\widehat w(v)|^2$,
$$
\widehat w(v)=\sqrt{2/\eta}\sin(\pi v/\eta)\,1_{[0,\eta]}(v),\qquad
w(z)=\frac1{\sqrt{2\pi}}\int e^{-ivz}\widehat w(v)\,dv.
$$
Let $E$ have the spectral law of $G$ in $\psi$. Then
$$
e_K\ \ge\ e_*(B_\eta)-\frac1{2K\eta},\qquad
B_\eta=\mathbb E\lfloor E+V\rfloor\le B+\eta/2. \tag{1}
$$
In particular for every penalty $t>0$,
$$
e_K\ge\frac{\lambda(t)-B}{t}-\frac1{\sqrt{Kt}}, \tag{2}
$$
by setting $\eta=\sqrt{t/K}$. These are bounds for all readouts, even if chosen separately for each $K$.

**Smooth the ends.** Let $r$ be uniform on the original interval. Replace the true input time by $r+Z$ with independent density $|w(z)|^2$ for $Z$. Its reduction modulo $2\pi$ is still uniform. The total variation change in the full time distribution is at most $\mathbb E|Z|/(2\pi K)\le1/(2K\eta)$ by translating the interval, then using $\mathbb E Z^2=\|\widehat w'\|^2=\pi^2/\eta^2$. The negative-time part is solely a comparison using the same unitary group. Every bounded decision loss in $[0,1]$ changes by at most this amount.

**Keep the complete record.** In the Hilbert space of the original state form $F_r(u)=w(u-r)\psi_u$. Its unitary Fourier coefficient on the line is
$$
\widehat F_r(\xi)=e^{ir(\xi-G)}\widehat w(\xi-G)\psi,
$$
using spectral calculus and Plancherel. It vanishes at negative frequencies. Split $\xi=n+x$ with $n\ge0$ integral and $0\le x<1$. Define vectors $c_n(r,x)=\widehat F_r(n+x)$ in the enlarged space with normalized $r$ measure and Lebesgue $x$ measure. Their inner products for distinct orders vanish because averaging $e^{ir(n-j)}$ gives zero. Their squared norms are precisely $\Pr(\lfloor E+V\rfloor=n)$, by spectral integration. Thus $\sum_n e^{-in\theta}c_n$ is a unit vector orbit of an integer-order clock with mean $B_\eta$. The measurement acts on the original factor alone. Extra labels here are part of the mathematical representation, inaccessible to the original receiver.

For any effect $M$ the probability of this measurement at $\theta$ equals
$$
2\pi\,\mathbb E_r\sum_{j\in\mathbb Z}
\langle F_r(\theta+2\pi j),M F_r(\theta+2\pi j)\rangle
$$
almost everywhere. Indeed $e^{-ix\theta}\sum_n e^{-in\theta}c_n(r,x)$ is $\sqrt{2\pi}$ times the Fourier series in $x$ of the sampled values $F_r(\theta+2\pi j)$, with sign set by the transform. Use Parseval in $x$ after applying $M^{1/2}$. This identity first holds on a dense class of smooth test functions and extends by the two $L^2$ isometries to general vector functions. It gives equality of the joint angle and record measures on rectangles and hence for arbitrary measurable decisions. The right side is exactly the conditional measurement law for the smoothed prior. Apply 51P and undo the smoothing. This proves (1)–(2). The auxiliary frequency pays for the ends of the interval. Setting $\eta=0$ is invalid.

### What this forces

* Taking the infimum at mean at most $B$, (2) gives a large-$K$ lower limit $e_*(B)$ after optimizing $t$. An integer ladder realizes this error for **each** $K$. The optimum therefore converges to $e_*(B)$ even when the apparatus may change with $K$.
* For one fixed input with finite mean, set $\eta=K^{-1/2}$. Couple $V$ to $\eta$ times a fixed random variable in $[0,1]$. By right continuity of the floor and dominated convergence $B_\eta\to B_{\rm int}=\mathbb E\lfloor E\rfloor$. Hence $\liminf e_K\ge e_*(B_{\rm int})$. The strict decrease from 51P shows that attaining the limiting optimum at the full budget requires $B_{\rm int}=B$, i.e. support at integer orders in the prepared state. If the actual measurement law is periodic and the same decoder is used, the mean error is independent of $K$ and this stronger bound applies immediately. The bound need not be attainable on a specified spectrum.
* A fractional common shift of an integer ladder leaves its readings unchanged and consumes some of the budget above a fixed floor. This is consistent with necessity at the optimum. The statement concerns occupied energies relative to that floor, not the entire Hamiltonian or sectors never visited. With an independent timestamp or a known cycle correlated with the answer this reduction need not describe the instrument.

The usual discrete time-translation calculation replaces a known periodic Hamiltonian by a phase rotation. The extra step here is the comparison of arbitrary measured laws on a real time interval, with explicit finite-window error. The integer index of the comparison experiment is not a measured count.
