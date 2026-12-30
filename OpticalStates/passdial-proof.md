# 44T · From a local contrast to a full passive transfer

[Explanation](passdial.md) · [Prior inequalities](passdial-protocol.md) · [Reproduction](passdial-check.md)

## The readout is part of the claim

Let $z=e^{it}$. An arm has scalar transfer $F$ analytic in the disk, $|F|\le1$, and $F(0)=0$. A finite passive circuit with fixed couplers and forward visits to a phase factor has this form if there is no bypass. Indeed let one step obey
$$
 (y,u)=U(x,z u),\qquad U=\begin{pmatrix}a&B\\C&D\end{pmatrix}
$$
with a contractive block operator, input $x$ and returning amplitudes $u$. Then $F=a+zB(I-zD)^{-1}C$ and $|y|^2+(1-|z|^2)\|u\|^2\le|x|^2$. Zero direct amplitude means $a=0$. This is a [standard realization](passdial-protocol.md). When $t=\omega\tau$, each visit can be a delay $\tau$ in a calibrated stationary system. Causality in laboratory time alone imposes no such condition on a reprogrammed scan.

Pair the arm with a unit reference in a balanced interferometer. In normalized incident units the two powers are $|1\pm F|^2/4$ and the residual is $(1-|F|^2)/2$. Their difference is $\Re F$. Assign residual outcomes by an independent fair coin, keeping their flags. The resulting unconditional yes rate is
$$
 P(t)=(1+\Re F(e^{it}))/2.
$$
This follows for the usual single-excitation probability law, or for a calibrated classical power readout with this sampling rule. It assumes the intensity conversion. Using only events in the two selected ports would change the contrast.

## A local bound on the real channel

Assume, for the almost-everywhere boundary values, that
$$
 \mathop{\rm ess\,limsup}_{t\to0} 4[1-P(t)]/t^2\le L^2,\qquad L\ge0 .
$$
For continuous readouts this includes a perfect match at zero. Take $m=1$ generally, or any positive integer $m$ for which $F(z)=zH(z^m)$. In particular odd $F$ permits $m=2$. Antipodal reversal of the measured contrast suffices for oddness by Fourier uniqueness and the zero constant. The Schwarz lemma gives $|H|\le1$.

**Result.** $L\ge1$. At $L=1$, $F(z)=z$. For $L=1+\eta$ and $P_0=(1+\cos t)/2$ the sharp bound is
$$
 \boxed{\quad\left\langle(P-P_0)^2\right\rangle
    \le\frac{\eta}{2(m+\eta)}\quad}
$$
where brackets average uniformly around the circle. Exact equality for the lower-calibration case determines the entire analytic transfer. The corresponding probabilities are fixed almost everywhere, or everywhere under continuity.

### Why a real observation bounds the missing derivative

Write $v(t)=\Im F(e^{it})$. From contractivity, $v^2\le 2(1-\Re F)$. Hence $|v(t)|\le(L+\epsilon)|t|$ almost everywhere sufficiently close to zero, for every $\epsilon>0$. The real part tends to one there, so Poisson integration gives $F(r)\to1$ as real $r\uparrow1$. For the Poisson kernel $K_r(t)=(1-r^2)/(1-2r\cos t+r^2)$, angular differentiation at zero gives
$$
 r\Re F'(r)=\langle -K'_r(t)v(t)\rangle .
$$
The derivative of the kernel tends uniformly to zero away from zero. On $(-\pi,\pi)$ the sign of $-K'_r(t)$ agrees with $t$. Integration by parts gives $\langle |t K'_r(t)|\rangle=1-K_r(\pi)$. Therefore $\limsup_{r\uparrow1}\Re F'(r)\le L$. Integrating this upper bound on the radial derivative up to the boundary gives
$$
 \limsup_{r\uparrow1}\frac{1-\Re F(r)}{1-r}\le L.
$$
Schwarz gives $\Re F(r)\le r$, proving $L\ge1$. This derivation needs no differentiable boundary value of the imaginary component.

### Coefficient bound and sharpness

Put $b=H(0)=F'(0)$. Then
$$
 \limsup_{s\uparrow1}\frac{1-\Re H(s)}{1-s}\le\eta/m
$$
by $s=r^m$. For nonconstant $H$, Schwarz–Pick evaluated at $0,s$ gives
$$
 \frac{|1-\bar b H(s)|^2}{1-|b|^2}
 \le\frac{1-|H(s)|^2}{1-s^2}.
$$
Passing to the limit on the left and using $1-|H|^2\le2(1-\Re H)$ on the right yields $|1-b|^2\le(\eta/m)(1-|b|^2)$. Hence $\Re b\ge(m-\eta)/(m+\eta)$. Constant $H$ must equal one. At zero slack the nonconstant case is impossible. This is the familiar [boundary Schwarz estimate](passdial-protocol.md) used on the reduced transfer.

Analyticity and zero constant imply $\langle(\Re(F-z))^2\rangle=\langle |F-z|^2\rangle/2$. Expanding the square gives $\langle(P-P_0)^2\rangle\le(1-\Re b)/4$ as claimed. For every positive $\eta$ put
$$
 c=(m-\eta)/(m+\eta),\qquad
 F(z)=z\,\frac{c+z^m}{1+c z^m}.
$$
This is unit modulus on the circle with $F(1)=1$ and phase derivative $1+m(1-c)/(1+c)=L$ there. It attains the bound. At $t=\pi/m$ it is $-z$ for every $\eta>0$. With $m=6$ the absolute error in yes probability at 30° stays $\sqrt3/2$ even as the mean squared error tends to zero. Thus no uniform control follows with unbounded storage. For an angular density $w$ relative to the uniform prior, the mean probability bias is at most $\|w\|_2\sqrt{\eta/[2(m+\eta)]}$.

## Finite data and assumptions removed

* An interior value is a weighted mean of the measured fringe. For $0<r<1$ let $d=\Re F(r)/r$ and $s=r^m$. Using Schwarz–Pick between $s$ and zero, the allowed values for $b$ form the pseudohyperbolic disk of radius $s$ about $H(s)$. Its Euclidean center is $(1-s^2)H(s)/(1-s^2|H(s)|^2)$ and radius $s(1-|H(s)|^2)/(1-s^2|H(s)|^2)$. The leftmost real coordinate increases with $|H(s)|^2$ at fixed $d$ since $1+sd>0$. Therefore $\Re b\ge(d-s)/(1-sd)$. Any measured lower confidence bound on $d$ in $[-1,1]$ can be used. This gives an integrated error bound without estimating a derivative. By contrast, a fixed additive measurement tolerance divided by $t^2$ cannot control the local hypothesis as $t\to0$.
* Allowing a bypass admits $F=(1+z)/2$, which meets the local upper cap and gives a different contrast. It also fails reversal. A scanned unit arrow $\exp(i[t+\epsilon\sin^3(2t)])$ has perfect matching, reversal and unit phase slope at zero. It need not be the boundary of an analytic contraction. The [44S](freerim-proof.md) scalar optimum likewise admits no such completion with zero constant because it agrees at the match and differs at 60°.
* Even if both output **amplitudes** are analytic passive transfers, their intensity difference may fail the premise. Put $x=\cos t$ and $C=x[1-.8(1-x^2)^2]$. This is bounded, odd in $x$, has the same quadratic calibration and gives $P=.6375$ at 60°. Write
$$
 P(t)=\left|\frac{1+z}{2}\right|^2 [1-.8 x(1-x)^2(1+x)].
$$
The bracket is positive on $[-1,1]$. For $x<0$ it is at least one, and for $x\ge0$ use $x(1-x)\le1/4$ and $1-x^2\le1$. Fejér–Riesz factorization gives a polynomial of degree at most four whose squared modulus is the bracket. Multiply by $(1+z)/2$ to obtain $p(z)$. The two-component column $(p(z),p(-z))$ has norm one on the circle and gives the desired intensities. One may multiply both outputs by $z$ to remove every direct term without changing their powers.
* This column admits a finite passive implementation. In a unit polynomial column $h$ of positive degree the highest coefficient is orthogonal to the constant term by the last Fourier coefficient of $\|h\|^2$. Project onto the highest vector with $Q$. Then $(I-Q+z^{-1}Q)h$ is polynomial of lower degree and remains unit on the circle. Iterate down to a fixed vector and reverse using lossless factors $I-Q+zQ$. The [independent synthesis](passdial-check.md) explicitly constructs five such delays. This falsifies the interpretation that ordinary passivity of the apparatus alone forces the response.
