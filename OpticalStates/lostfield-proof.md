# The minimum cost of simulating an entire waveform at a boundary

[Guide](lostfield.md) · [Search and test plan](lostfield-protocol.md) · [Checks](lostfield-check.md)

## 1 · Model and statement

A displacement by $m\alpha$ acts on an input bosonic Fock space over a separable complex one-particle space. Here $\alpha$ is square integrable, in coherent amplitude units. Unknown labels are two neighbors with equal priors, or every integer in an additive ladder with difference group $\mathbb Z$. We use the coefficient of a **known** difference waveform as the label. Absolute offsets are immaterial. Compare normal input states, an arbitrary protected partner initially independent of the label, and arbitrary measurements of that partner and the collected output. The one passive channel has amplitude contraction $C$ from the incident space to the collected one. All other input modes are vacuum. No earlier readout or repeated channel use.

Set $y=C\alpha$, $B=(1-CC^*)^{1/2}$ and $L=(1-C^*C)^{1/2}$. Define

$$
R=\inf_{B\beta=y}\|\beta\|^2
=\sup_{u\ne0}\frac{|\langle u,y\rangle|^2}{\|Bu\|^2}
$$

with zero over zero contributing zero and an empty infimum infinite. If the supremum is finite, the functional $Bu\mapsto\langle y,u\rangle$ is well defined and bounded on the range of $B$. Riesz representation on its closure supplies the unique minimum norm solution, proving both expressions agree. Here $R$ is a channel cost, unrelated to the selector variable in [PhaseRouting](../PhaseRouting/README.md).

**Result.** With no fixed preparation cap the infimal binary error is

$$
p(R)=\tfrac12(1-\sqrt{1-e^{-R}}).
$$

The infimal worst-case error on the ladder is $1-A_{\sqrt{2R}}^2$ with the [47U circle integral](lostdial-proof.md). At $R=0$ these errors are $1/2$ and 1. At infinity both vanish. A normal preparation attains **zero** error exactly when the projection of $\alpha$ on $\ker L$ is nonzero. Thus an infinite simulation cost does not always mean perfect discrimination is possible.

## 2 · Upper bound on success and one-mode construction

The passive dilation from incident and auxiliary modes to collected and discarded modes is

$$
\begin{pmatrix}C&B\\L&-C^*\end{pmatrix}.
$$

It is unitary by $CL=BC$, first for polynomials of the squared defects and then by continuous functional calculus. For finite $R$, replace the displacement by a coherent field $m\beta$ on the auxiliary input. The collected mean change is identical, and displacement covariance makes the entire collected joint state with any partner identical. Thus success is at most that for the coherent ensemble, which lives in a single mode $\beta/\|\beta\|$ if $\beta\ne0$. Apply [47U](lostdial-proof.md), with position spacing $\sqrt{2R}$. At $R=0$ the record is independent of the label. For infinite cost use the trivial lower bound zero on error.

For achievability choose a unit output mode $u$. Its incident mode is $C^*u/\|C^*u\|$ if nonzero, and its power transmission is $t=\|C^*u\|^2$. Orthogonal signal modes do not affect this one. Entangle that incident mode with one retained mode in a two-mode squeezed vacuum of mean excitation $n$ per mode. The [47U decoder](lostdial-proof.md) produces a coherent output with squared separation

$$
R_n(u)=\frac{(n+1)|\langle u,y\rangle|^2}{1+n\|Bu\|^2}.
$$

For $y\ne0$ its maximum in this family is

$$
R_n=(n+1)\langle y,(1+nB^2)^{-1}y\rangle,
\qquad u\propto(1+nB^2)^{-1}y .
$$

Use Cauchy–Schwarz in the indicated positive metric. Each fixed-mode quotient increases to its unregularized value, so the suprema tend to $R$, including when it diverges. The coherent binary and ladder risks are continuous at finite positive distances. At infinite distance even rounding position has vanishing worst-case error. This proves the lower limits are sharp. This is **not** a finite-budget optimality assertion. Mode conversion, reading, timing and control work are free in the comparison. A mean photon count is not an energy in joules without its frequency weight. On unbounded spectra approximate these mode choices by finite bands for each fixed finite target accuracy, using continuity of the finite-$n$ construction.

## 3 · When is exact identification possible?

If $P_{\ker L}\alpha\ne0$, one normalized direction in the lossless subspace receives the shift at full strength. Its image under $C$ is isometric, with no contamination from orthogonal inputs. Use the finite-excitation [47T ruler](foldedruler-proof.md) on that mode. Physical mean energy additionally requires a finite frequency moment of the chosen mode.

Conversely, purify the seed and include its purifier in the receiver. Orthogonal supports of the two collected states force every discarded-port operator to have zero cross matrix element between the pure global alternatives, by commuting with a perfectly identifying effect. For a discarded Weyl displacement $W(f)$ the magnitude of that cross element is

$$
e^{-\|Cf\|^2/2}\ |\operatorname{Tr}\rho_{\rm in} W(\alpha+Lf)| .
$$

This follows by pulling the Weyl operator back through the dilation, multiplying the incident displacements and taking the auxiliary vacuum expectation. If $\alpha\perp\ker L$, then $-\alpha$ is in the closure of $\operatorname{ran} L$. Take $f$ making $\alpha+Lf$ sufficiently small. Strong continuity and normality make the second factor close to one and the first is positive for **each** finite $f$. This contradicts perfect identification. No spectral gap or finite dimension was used.

## 4 · A boundary construction and its failure as a fixed metric

For a frequency-diagonal collector with power transmission $\eta(\omega)$,

$$
R=\int \frac{\eta}{1-\eta}\,d\|\alpha\|^2,\qquad
R_n=\int \frac{(n+1)\eta}{1+n(1-\eta)}\,d\|\alpha\|^2 .
$$

With [the time-history normalization](warmstrip-proof.md), $d\|\alpha\|^2=|\hat v(\omega)|^2 d\omega/(\pi\hbar\omega)$ for the real difference field $v$ at positive frequency. Use the boundary primitive of the **filtered** waveform whose Fourier amplitude is $\sqrt{\eta/(1-\eta)}\,\hat v$ with conjugate reflection. The least integral of squared gradient in a half-plane for this trace, divided by $\hbar$, is $R$. Indeed each Fourier mode falls as $e^{-|\omega|s}$ into the half-plane, with cost $|\omega|$ times the squared boundary primitive. This holds in the homogeneous energy space, or by frequency cutoffs followed by monotone convergence. It is a mathematical construction. The positive square-root multiplier need not be causal or stable. The apparatus determines the filter.

As a sharp example, take dimensionless offset $0<x<1$ within a finite frequency band, $1-\eta=x^2$. For a uniform unit-norm displacement amplitude, $R=\infty$ and

$$
R_n=(n+1)[(1+1/n)\arctan(\sqrt n)/\sqrt n-1/n]\sim(\pi/2)\sqrt n .
$$

For amplitude $\sqrt3\,x$, $R=2$ by direct integration. In neither case is there a lossless mode since a single point has measure zero. In contrast, an exactly transparent band with signal weight permits a perfect normal ruler. Perfect transmission of one spectral value has different meanings for a discrete tone and for a continuum.
