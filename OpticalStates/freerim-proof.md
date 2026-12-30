# 44S · Minimum trace energy with two calibrated arcs

[First picture](freerim.md) · [Originality screen](freerim-protocol.md) · [Checks](freerim-check.md)

## What changes when the data are probabilities?

For a continuous real contrast $C(t)=2P(t)-1$ on a dial of period $2\pi$, let $C_n$ be its Fourier coefficients with normalized angular measure. Use
$$
 E(C)=\sum_{n\in\mathbb Z}|n||C_n|^2
 =\min_{U|_{\partial D}=C}\frac1{2\pi}\int_D|\nabla U|^2\,dA .
$$
This is the harmonic trace identity of [36H](clock-proof.md) on the unit disk $D$. Everything in it here is dimensionless. [33G](../ActionScale/boundary-proof.md) gives the analogous integral in action units for the primitive of a power-normalized wave. **Minimizing over unknown parts of a probability table** adds a physical hypothesis.

Assume $C$ even, $C(t+\pi)=-C(t)$, $|C|\le1$ and $C(t)=\cos t$ within distance $\delta$ of $0$ and $\pi$ modulo $2\pi$. Put $a=\cos\delta$, first taking $0<\delta<\pi/2$. The cosine has $E=1/2$. We solve the minimum even without imposing the two symmetries or range.

## Result

Set $x=\cos t$ and
$$
 c=\frac{\int_0^a u^2\,du/\sqrt{(a^2-u^2)(1-u^2)}}
          {\int_0^a du/\sqrt{(a^2-u^2)(1-u^2)}} .
$$
Then $0<c<a^2$. The unique minimum is $C_*(t)=B(x)$ with
$$
 B(x)=
 \begin{cases}
 x, & |x|\ge a,\\[2mm]
 x+\displaystyle\int_0^x \frac{u^2-c}{\sqrt{(a^2-u^2)(1-u^2)}}\,du,& |x|<a .
 \end{cases}
 \qquad E_*=\frac{1+a^2}{2}-c .
$$
The integral correction is zero at $a$, strictly negative for $0<x<a$ and odd. Its integrand changes sign just once on the positive interval. In fact $B$ is strictly increasing there. For $w=x^2<c$, $(a^2-w)(1-w)-(c-w)^2$ is affine in $w$ and positive at both ends of $[0,c]$, so $B'>0$. For $w\ge c$ this is immediate. The answer is a valid monotone fringe satisfying both symmetries. It predicts strictly less than the qubit yes probability at every $\delta<t<\pi/2$.

## A mixed boundary problem

Use the lower half of the disk. The diameter can be insulated because the desired solution is even in $t$. The conformal coordinate $\zeta=(z+z^{-1})/2$ maps the open lower half disk one-to-one onto the upper half-plane. Indeed the two inverse roots are reciprocal, and the inside root for positive imaginary $\zeta$ has negative imaginary part. The circular rim becomes $x\in[-1,1]$ and the diameter becomes its exterior. Dirichlet energy is conformally invariant in two dimensions.

On the upper half-plane define
$$
 R(\zeta)=\sqrt{\zeta^2-a^2}\sqrt{\zeta^2-1},\qquad
 F'(\zeta)=1-\frac{\zeta^2-c}{R(\zeta)} .
$$
Each square root is analytic there and behaves as $\zeta$ at infinity. Choose the primitive with $\Re F(0)=0$ at the boundary. For $U=\Re F$, tangential derivative is $\Re F'$ and outward normal derivative is $\Im F'$.

* For $|x|<a$ the two roots are positive imaginary, so $R$ is negative real. The normal derivative vanishes and integrating the tangential derivative gives $B(x)$ above.
* For $a<x<1$, $R=i\sqrt{(x^2-a^2)(1-x^2)}$. On the negative fixed interval the sign reverses. The tangential derivative on both intervals is one. Our choice of $c$ gives $B(\pm a)=\pm a$, fixing both integration constants. Thus these arcs have exactly the required nonconstant data.
* For $|x|>1$ the derivative is real, so the diameter is insulated. At infinity $F'=O(|\zeta|^{-2})$, with a removable limit for the primitive in the original coordinate. At each of the four junctions the derivative is at worst inverse square root in distance, giving locally finite energy and continuous values.

Reflect evenly across the diameter. This constructs the solution on the full disk. To verify the minimum, its gradient is orthogonal in the Dirichlet integral to every variation with trace zero on the fixed arcs. For smooth variations this follows by integration by parts, with endpoint semicircle contributions of order at most the square root of their radius. More generally the normal flux on the disk is in $L^p$ for $1<p<2$, supported on the fixed arcs. Hence the identity extends to all $H^1$ variations by smooth approximation and the trace embedding into every finite $L^q$ on the circle. Adding a variation thus adds exactly its energy. A constant variation vanishing on a positive-length arc is zero. This proves uniqueness.

The half-plane energy equals the integral of boundary value times outward flux. Reflection doubles it. Therefore
$$
 E_*=\frac2\pi\int_a^1
 \frac{x(x^2-c)}{\sqrt{(x^2-a^2)(1-x^2)}}\,dx
 =\frac{1+a^2}{2}-c
$$
by $x^2=a^2+(1-a^2)\sin^2 v$. The cosine has nonzero outward flux on the free arcs except at isolated points. It cannot attain this minimum.

## Limits, smoothness and noise

In the complete elliptic integral convention with parameter $m=a^2$,
$$
 1-c=\frac{\mathsf E(m)}{\mathsf K(m)},\qquad
 E_*=\frac{\mathsf E(m)}{\mathsf K(m)}-\frac{1-m}2 .
$$
This follows by $u=a\sin v$ in the definition of $c$. At full calibration $a=0$ the cosine is fixed everywhere. As $\delta\downarrow0$, $\mathsf E\to1$ by domination and $\mathsf K\to\infty$ by monotone convergence to the integral of $\sec v$. So $E_*\to0$. At every fixed intermediate phase $|x|<1$ the integral correction tends to $-x$, hence the yes probability tends to $1/2$. Perfect isolated endpoints, even with $1-P(t)=t^2/4+o(t^2)$ locally, give infimum zero and no continuous minimizer. Every positive band already meets that local condition. Only constants have zero energy.

The square-root corner at a band edge prevents this particular minimizer from being smooth. Smoothness cannot save the cosine. For a nonnegative smooth, even, $\pi$-periodic bump $b$ supported strictly on free arcs, the variation $-\epsilon b(t)\cos t$ has first energy derivative $-2\langle b\cos^2t\rangle<0$ at zero, since $|D|\cos t=\cos t$. The brackets denote normalized angular averaging. Small perturbations preserve the range and even monotonicity on a half-period if support avoids the endpoints. The zero infimum persists for smooth profiles too. Start with slightly wider bands, convolve the trace with a nonnegative even smooth approximate identity, and divide by its first cosine moment. This restores the cosine on the narrower bands. For sufficiently narrow smoothing the maximum remains one because on the central parts of those bands the result is exactly cosine and on the remaining compact region there is a strict gap. The energy tends to its initial value by Fourier domination.

For a different continuous trace prescribed on the calibrated arcs, assume a finite-energy extension exists. Its minimizing filling differs from this one by at most the largest calibration error on those arcs. Indeed truncate the difference above that upper error and test the weak equation with its positive excess, which vanishes on the fixed arcs. Its Dirichlet norm is zero. Repeat for the negative excess. This gives the same sup error in probabilities as in the prescribed probabilities. It does not control errors in arc locations or noisy estimates of energy.

## What a signed lift adds

Suppose the observable is instead one coordinate of $V=(C,S)$, a continuous unit vector reversing after half a turn, with $V(0)=(1,0)$. Minimize the sum of both trace energies. Antipodal reversal kills the constant mode. Parseval gives $E(V)\ge\langle |V|^2\rangle=1$, attained only in modes $\pm1$. Hence $V=A\cos t+B\sin t$ with $A=(1,0)$ and $B=(0,\pm1)$ by unit length. Both orientations give $C=\cos t$. The same bound follows for just $C$ if a separately justified relation $C(t)^2+C(t+\pi/2)^2=1$ fixes its mean square at $1/2$ and $C(0)=1$. This extra relation carries empirical content. Without it the scalar minimizer wins. The result uses ordinary spectral theory and is consistent with the [prior degree results](freerim-protocol.md). It explains neither why a second signal is present nor why detector frequencies are one affine projection of it.
