# 42Y · Exact late-time rigidity and its failure at finite precision

[Guide](echotail.md) · [Sources](echotail-protocol.md) · [Numerical checks](echotail-check.md)

## 1. Unknown but finite instrument memory

Use the [42W](ripple-proof.md) and [42X](samefield-proof.md) free reconstruction. Let $K$ be the real commutator response kernel with sign chosen for positive delays,
$$
 K(t)=2\int_0^\infty \sin(\lambda t)\,m(d\lambda),
 \qquad K(bt)=b^{-2}K(t)
$$
in tempered distributions, $b>1$. It is odd. For drive and readout shapes $g,h$, the delay-dependent mean shift is $S=K*f$ with $f=g*\tilde h$, $\tilde h(t)=h(-t)$. Indeed the time argument inside the sine is delay plus readout time minus drive time. Include any fixed compact linear time-invariant input and output responses in these effective shapes.

**Claim.** If $f$ is compactly supported and nonzero, and $S$ vanishes on $(D,\infty)$ for some finite $D$, then $m(d\lambda)=\gamma\lambda\,d\lambda/\pi$. Conversely this law gives a compactly supported $S$. Neither the value of $D$ nor the equality of $g,h$ is required. The distributional statement includes compact pulse measures and derivatives. For a physical measurement require finite smearing norm and finite excitation energy separately. If both effective compact shapes are nonzero so is $f$, since the product of their entire Fourier transforms cannot vanish identically.

For identical shapes $S$ is odd and hence compact under the hypothesis. Its Fourier transform is entire by [Paley–Wiener–Schwartz](echotail-protocol.md). There is also a direct argument that works for unequal shapes and only a *future* cutoff.

Take $B=b^j\to\infty$, $f_B(x)=B f(Bx)$ in distribution notation. Scaling gives
$$
 B^2 S(Bx)=(K*f_B)(x).
$$
Write $k$ for the first nonzero moment order of $f$, and $M_k=\langle f,t^k\rangle$. Such a finite order exists by analyticity at zero. Against smooth compact tests,
$$
 B^k f_B\longrightarrow (-1)^k M_k\,\delta^{(k)}/k! .
$$
This follows by Taylor expansion on the fixed compact support, including the finitely many derivatives needed to pair with $f$. The same limit holds after convolution with $K$ in distributions, by evaluating the expansion on the smooth convolution of the reflected $K$ with each test near zero. The supports of $f_B$ shrink to zero.

On any fixed compact subset of the positive half-line the rescaled response is zero eventually. Therefore $K^{(k)}=0$ on that half-line. For $k=0$ this gives $K=0$ there. Otherwise $K$ is a polynomial of degree below $k$ there, incompatible with degree $-2$ under the discrete scaling unless zero. Oddness removes the negative half-line. [42X §2](samefield-proof.md) now gives the spectral law. Zero integral merely raises $k$. A zero detector makes $f=0$ and permits anything. A nonzero overall gain cannot hide a true zero tail. A smooth current with an instrument of unlimited memory can produce a nonzero tail, so the converse needs care.

An ideal nonzero **band-limited** response is entire in time and cannot vanish on an interval. Exact time and frequency cutoffs cannot be combined here. A drive and readout with no joint frequency coverage can give zero identically. The proof assumes the reconstructed single-channel response, with no separate additive feedthrough of unlimited duration or hidden channel chosen to cancel it.

## 2. A uniform counterexample with a sharp exponent

Fix $\alpha=.8$ and use the smooth strictly positive measures
$$
 m_n(d\lambda)=\frac{\lambda}{\pi}\big[1+\alpha\cos(q\log(\lambda/\lambda_*))\big]\,d\lambda,
 \qquad q=q_n=2\pi n/\log2,\quad n\ge1 .
$$
They meet the reflection, doubling and clustering assumptions. Their relative densities remain a fixed distance from unity, for instance .8 in supremum norm on every full octave. For each member compare two identical triangular shapes of common half-width $r$, normalized as in [42X §6](samefield-proof.md), with center separation $dr$, $d>2$. The blank laws coincide exactly. The response of the smooth reference is zero. The other is
$$
 \operatorname{Re}\big[e^{-iq\log(r\lambda_*)} Z_q(d)\big],
 \quad Z_q(d)=\frac{2\alpha}{\log2}\Gamma(s)\sin(\pi s/2)\,B_s(d),\quad s=-2+iq ,
$$
$$
 B_s(d)=\tfrac32 d^{-s}-[(d+1)^{-s}+(d-1)^{-s}]
 +\tfrac14[(d+2)^{-s}+(d-2)^{-s}].
$$
This follows from the same convergent integral and Mellin calculation. Varying $r$ through one octave already reaches the maximum absolute shift $|Z_q(d)|$ at each $d$. The narrow assertion is about this family of equal-width tests at fixed drive normalization.

Stirling's formula gives $|\Gamma(s)\sin(\pi s/2)|\sim\sqrt{\pi/2}\,q^{-5/2}$. For $2<d\le q$, direct summation gives $|B_s(d)|\le 4(d+2)^2$. For $d\ge q$ the bracket is one quarter of the central fourth difference of $d^{-s}$. Four applications of the fundamental theorem of calculus bound it by one quarter the maximum fourth derivative in modulus on $[d-2,d+2]$. This is $O(q^4/(d-2)^2)$. Consequently
$$
 \sup_{r>0,\ d>2}|\text{shift}|=O(q^{-1/2}).
$$
No fixed uniform additive tolerance on this entire family of delayed mean shifts can certify a spectrally smooth field against this class. With unit variance the same counterexamples work for the full single-reading laws in total variation, since shifted unit Gaussians have total variation distance at most $|\text{shift}|/\sqrt{2\pi}$ by integrating the derivative of the density. This says nothing about arbitrarily many independent repetitions with vanishing calibration error, amplification without limit or joint observations of other shapes.

## 3. How late to look

For fixed $x>0$ put $d=q/x$. After dividing $B_s$ by $d^{-s}$ the terms at shifts $j$ carry $(1+jx/q)^{2-iq}\to e^{-ijx}$ uniformly for $x$ in compact positive intervals. Therefore
$$
 \sqrt q\,|Z_q(q/x)|\longrightarrow
 \frac{2\alpha}{\log2}\sqrt{\frac\pi2}
 \frac{(1-\cos x)^2}{x^2}.
$$
The bounds of §2 give a uniform $O(x^2)$ tail near zero and $O(x^{-2})$ for large $x$ within $0<x<q/2$. Thus the limit also determines the rescaled supremum. For $x\ge\pi$ the shape is at most $4/\pi^2$. Its unique maximum in $(0,\pi)$ solves $\tan(x/2)=x$ by differentiation and strict convexity of tangent there. This gives $x\simeq2.33112$, a limiting peak coefficient near 1.51902, and optimal delay about $.429q$. The frozen $x=\pi$ gives a smaller, nonzero limiting coefficient 1.17251. Even the best delay has inverse square-root decay. A delay kept fixed has the faster upper bound $O(q^{-5/2})$.

This result uses the standard oscillatory cancellation mechanism in a form specific to the triangular response. Strong physical assumptions have appeared twice. Exact discrete scaling reaches arbitrarily low and high frequencies. Exact disappearance of an entire late tail is much stronger than finite data can certify.
