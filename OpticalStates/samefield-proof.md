# 42X · Three tests of consistency for the same field

[Reader's guide](samefield.md) · [Literature and frozen comparison](samefield-protocol.md) · [Numerical checks](samefield-check.md)

## 1. Common starting point

Use the [42W measure](ripple-proof.md) $m$ on positive angular frequencies with $m(bE)=b^2m(E)$, $b>1$. Work in the Gaussian reconstruction with Hermitian current $j$, vacuum $\Omega$, one-particle test $f_h(\lambda)=\widehat h(-\lambda)$ in $L^2(m)$ and positive generator $P=d\Gamma(\lambda)$. With $\widehat h(\lambda)=\int e^{-i\lambda t}h(t)\,dt$, put
$$
 W(g,h)=\int_0^\infty\widehat g(\lambda)\widehat h(-\lambda)\,m(d\lambda)
$$
for real tests. Then $[j(g),j(h)]=2i\,\operatorname{Im}W(g,h) I$. The coherent state $e^{ij(g)}\Omega$ has mean reading $2\,\operatorname{Im} W(g,h)$ and unchanged vacuum variance $W(h,h)$. The sign follows by conjugating $j(h)$ with $e^{-ij(g)}$ on the left. These are conventional oscillator identities. We ask what each of three extra physical requirements gives on its own.

## 2. Disjoint supports

Require zero response for every disjoint drive and test in the same line coordinate. This means the commutator kernel $W(t)-W(-t)$ has support at the origin. For necessity, approximate a delta drive at zero and test off zero. This distribution scales with degree two under $b$ and is odd. A point-supported distribution is a finite sum of delta derivatives. Only the first derivative has the required scaling. Fourier transformation and restriction to strictly positive frequencies give
$$
 m(d\lambda)=\gamma\lambda\,d\lambda/\pi,\qquad\gamma\ge0 .
$$
No zero atom is allowed by scaling. Conversely for this measure $\operatorname{Im}W(g,h)=\gamma\int g h'$ by Parseval. This is chiral locality, a condition on an ideal directed field. Spacetime causality alone allows later response at a material port. A resonator or colored reservoir changes this premise.

## 3. Equality of the two variances

Instead suppose that for **every** real test, the original auxiliary variance equals the real-time symmetrized vacuum variance. Polarization and Fourier localization require
$$
 m(d\lambda)=P_m(\lambda)\,d\lambda/\pi
$$
on positive frequencies with $P_m$ from [42W Eq. (4)](ripple-proof.md). This excludes singular measures. In the logarithmic variable of that proof, $M(dy)=R(y)\,dy/\pi$. Hence $R$ is fixed under convolution with $\operatorname{sech}(x)/\pi$. Its $n$th periodic Fourier coefficient is multiplied by $\operatorname{sech}(\pi^2 n/\log b)$, strictly less than one for $n\ne0$. All nonconstant modes vanish. Conversely the smooth law in §2 is fixed. Allowing an unknown proportionality factor still gives factor one for a nonzero field upon averaging over a period in the stated conventions.

Thus either §2 or §3 suffices for the ordinary cost $\gamma A$. The one-particle space, commutator and minimum are then the ones in [42M](reflection-proof.md). Neither physical interpretation follows just from positive reflected lengths.

## 4. Equality of energy to integrated mean power

Give $j$ power-amplitude units. The drive $g$ carries reciprocal units to make the exponent dimensionless. Let $H=aP$ above vacuum, $a>0$ in units of action. Write $\int v_g h=2\,\operatorname{Im}W(g,h)$ and require for every real Schwartz drive
$$
 \int |v_g|^2\,dt = a\int_0^\infty\lambda|\widehat g(\lambda)|^2\,m(d\lambda).
 \tag{1}
$$
The right side is the exact excess energy of the coherent state. The left is a calibration hypothesis about the field that carries it. Both have units of energy.

On positive frequencies the distributional transform of $v_g$ equals $-2\pi i\widehat g(\lambda)m(d\lambda)$, as can be checked by adding the conjugate negative-frequency term against a real test. The left side of (1) requires a square-integrable transform. Take a drive whose transform is nowhere zero to infer absolute continuity of $m$, say $p(\lambda)d\lambda$. Parseval gives $4\pi\int_0^\infty |\widehat g|^2 p^2\,d\lambda$ on the left. Testing on every bounded positive band gives
$$
 4\pi p^2=a\lambda p\quad\text{a.e.},\qquad
 p(\lambda)=\frac{a\lambda}{4\pi}\mathbf1_E(\lambda).
$$
The measurable set $E$ repeats under $\lambda\mapsto b\lambda$ modulo null sets. Every such mask works in (1). Keep only the lower half of every logarithmic octave. This field passes the entire energy comparison. A drive in a gap creates no excitation and no mean wave. Its zero cost on both sides illustrates the failed inference from equality to completeness.

Add nonzero response almost everywhere, or require the mean waveforms to be dense in the real finite-energy signal space. Then the mask is full and $a=4\gamma$. A weaker restriction to support meeting every open interval would permit a positive-measure gap with empty interior. Neither the calibration nor the choice of units was derived from geometry. Equation (1) concerns the complete mean wave in a prepared coherent state. A force measured during its own application may require a time-ordered response in place of this global comparison.

## 5. A blind family of tests

Take $b=2$ and normalize $\bar R=1$, so $M$ in [42W](ripple-proof.md) has mass $L/\pi$ per log period $L=\log2$. For a real-time tent $g_r(t)=(1-|t|/r)_+$, $\widehat g_r(\lambda)=2(1-\cos(r\lambda))/(r\lambda^2)$. Its variance is the integral against $M$ of $4(1-\cos x)^2/x^2$ with $x=r\lambda$. For every starting $x>0$,
$$
 \sum_{k\in\mathbb Z}\frac{(1-\cos(2^k x))^2}{(2^k x)^2}=1 .
$$
Each summand is $2[F(2^k x)-F(2^{k+1}x)]$ with $F(x)=(1-\cos x)/x^2$, tending to $1/2$ at zero and zero at infinity. Sum first along the dyadic orbit and integrate one period. We obtain $W(g_r,g_r)=4L/\pi$ for **every** width, even for the atomic example. The same argument applies to the auxiliary spectrum with normalized periodic weight. This calculation is an instance of the [known Allan variance ambiguity](samefield-protocol.md). Since the fields are Gaussian, each single tent histogram agrees. Sums of tents are outside this restricted family and can have different variances.

## 6. A delayed drive resolves the example

Set $r=1$, $A_0=4\log 2/\pi$, $g=g_1/\sqrt{A_0}$, $h(t)=g(t-d)$, $d>2$. These tests have finite variance and excitation energy for the following densities and can be obtained by smoothing. Take
$$
 m(d\lambda)=\frac{\lambda}{\pi}[1+\alpha\cos(q\log\lambda)]\,d\lambda,\qquad
 q=2\pi/\log 2,\quad |\alpha|\le1 .
$$
Rates are in inverse half-widths with fixed reference rate. The positive drive gives
$$
 \mu(d)=\frac{2}{\log2}\int_0^\infty \frac{(1-\cos\lambda)^2}{\lambda^3}
 [1+\alpha\cos(q\log\lambda)]\sin(d\lambda)\,d\lambda .
$$
The constant term vanishes by §2. For $s=-2+iq$ the remainder equals
$$
 \frac{2\alpha}{\log2}\operatorname{Re}\left[
 \Gamma(s)\sin(\pi s/2)\left(\frac32d^{-s}-
 \sum_{\pm}(d\pm1)^{-s}+\frac14\sum_{\pm}(d\pm2)^{-s}\right)\right].
$$
Expand the squared cosine deficit and use the Mellin sine integral for $0<\operatorname{Re}s<1$. The combination continues through the required point since the joint integral is analytic for $-5<\operatorname{Re}s<1$ by cancellation at zero and uniform oscillatory tail estimates locally in the strip. This avoids splitting divergent terms at the target exponent. A third check integrates the smooth off-diagonal time kernel obtained by Abel damping, proportional to $\operatorname{Re}[\Gamma(2+iq)\sin(\pi(2+iq)/2)(d+u-t)^{-2-iq}]$ on the two supports.

At $\alpha=.8$ the auxiliary relative spectrum modulates by only $1.0478\times10^{-6}$. The physical shift is $-.127162$ at $d=3$. With unit variance the sine mean is $e^{-1/2}\sin\mu$. This alternative meets positivity and clustering but fails §§2, 3 and 4 individually. A conventional bath of oscillators with these weights gives the same shift. The response after the drive does not enable signaling to the past.
