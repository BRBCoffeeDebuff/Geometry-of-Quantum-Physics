# 42C · A finite lower bound from two measured second moments

[Picture](spread.md) · [Protocol](spread-protocol.md) · [Checks](spread-check.md)

## Statement

Use the one-channel [42B receiver](randtime-proof.md). The conditional two-photon input has trace one. For a pure input write the normalized symmetric temporal amplitude as $\psi(t,u)$, the unitary Fourier transform with negative exponential of the spectral wave on positive frequencies. An arbitrary mixture can be written as a vector of such amplitudes weighted by square roots of the probabilities, with inner products summing over components. In what follows squared norms include this sum.

For each photon require $\mathbb E[t^2]\le D^2$ and $\mathbb E[(x-\Omega)^2]\le W^2$ where $x$ is angular frequency, $D,W>0$, and $\Omega\ge 8W$. Means are measured relative to the same independently specified references throughout. These are marginal constraints, with no independence of photons assumed. Draw $t$ uniformly on $[-T,T]$, pitch $a$ uniformly on $I=[\Omega-R,\Omega+R]$ independently, and set

$$
 T=6D,\qquad R=8W,\qquad b=1/(4D).
$$

The endpoint $a=0$ if present has zero weight. Let $p$ be the probability of storing both, averaged over settings. Put

$$
 v=e^{-2bD},\qquad s=v-2D^2/T^2-\sqrt{2v}\,W/R,\qquad
 M=2\sqrt{b^2+W^2}+2D/T^2.
$$

Then

$$
 \boxed{p\ \ge\ \frac{2\pi b^2 [s]_+^2}{TR M^2}} .
$$

Here $[s]_+=\max(s,0)$. The right side depends only on $DW$, is positive for this design and decays as $(DW)^{-3}$ for large $DW$. Both $b$ and $M$ have inverse time units. $TR$ is dimensionless. We do not assert optimal constants.

## Change of stored amplitude

With a common irrelevant phase suppressed, write the causal pair amplitude and the incident wave with one leg Fourier transformed as

$$
 A(t,a)=2b\int_{r,u<t}e^{-(b+ia)(2t-r-u)}\psi(r,u)\,dr\,du,\qquad
 V(t,a)=\frac1{\sqrt{2\pi}}\int_{\mathbb R} e^{-ia(t-u)}\psi(t,u)\,du .
$$

Write $Z$ for the same transform as $V$ with the additional factor $1_{u<t}e^{-b(t-u)}$ in the integrand. Both moving boundaries contribute the same term by symmetry. For $L=\partial_t+2b+2ia$,

$$
 LA=4b\sqrt{2\pi}\,Z.
$$

The factor two from the two boundaries is essential. Plancherel on the whole real pitch line gives $\|V\|=1$, $\|tV\|\le D$ and $\|1_{a\notin I} V\|\le W/R$. Negative pitch is an integration variable for this estimate. It is never required in the scan.

## A positive overlap

Set $w(t)=(1-t^2/T^2)_+$ and let $m=\mathbb E[e^{-b|t-u|}]$. Since $\mathbb E|t-u|\le2D$, Jensen gives $m\ge v$. The symmetric density and Plancherel imply

$$
 \|Z\|^2=\tfrac12\mathbb E[e^{-2b|t-u|}]\le m/2,\qquad
 \langle w V,Z\rangle\ge m/2-D^2/T^2.
$$

Indeed the latter integral is over $u<t$ with one exponential weight. Replacing $w$ by 1 there would add at most $\mathbb E[t^2]/T^2$. Discarding pitches outside $I$ loses at most $(W/R)\sqrt{m/2}$ by Cauchy–Schwarz. The function $m-\sqrt{2m}\,W/R$ is increasing for $m\ge e^{-1/2}$ with our $W/R=1/8$. Thus $2\,\mathrm{Re}\langle 1_I wV,Z\rangle\ge s$.

## Moving the derivative onto the known norm bound

Integration by parts gives the adjoint $L^*=-\partial_t+2b-2ia$. Acting on $V$, its joint frequency multiplier in variables $(x,a)$ is $2b+i(x-a)$. Indeed $V$ carries phase $e^{-it(x+a)}$. The triangle inequality in mean square gives $\mathbb E[(x-a)^2]\le4W^2$. Consequently

$$
 \|L^*(1_I w V)\|\le\|L^* V\|+\|w'V\|
 \le 2\sqrt{b^2+W^2}+2D/T^2=M.
$$

The taper vanishes at the time boundaries and $L$ takes no pitch derivative. These operations first hold for smooth waves. Equivalently $LA$ is a weak derivative identity by the causal integral, $V$ has the stated square-integrable derivative on the pitch interval and $w$ is Lipschitz. Smooth approximation in the frequency moment norm and local convergence of the amplitudes justify the pairing for general inputs.

Finally $M\|1_{[-T,T]\times I}A\|\ge 2b\sqrt{2\pi}[s]_+$. Squaring and dividing by area $4TR$ proves the result. The unknown $V$ is a proof device. No experiment needs a reference prepared in that unknown wave.

## What this adds and what can fail

The [standard compactness argument](spread-protocol.md) already implies qualitative positivity. After extension by zero, a finite time second moment bounds the squared frequency derivative. Together with the frequency moment it bounds a confining harmonic oscillator form on the two-frequency space. Finite mean oscillator energy gives trace-norm compactness of the constrained states. The continuous bounded detection effect has no exact dark state by [42B](randtime-proof.md). The explicit argument above supplies a numerical floor.

For any fixed finite settings rectangle remove the time bound and translate both photons arbitrarily late. The storage probability tends to zero by causality. Remove the frequency bound and shift a smooth band pulse to arbitrarily high frequency. The Cauchy denominators then suppress the amplitude uniformly while preserving its temporal intensity. These examples also defeat replacing the two second moments by variances about unknown centers. A fitted carrier or timing offset must be validated independently. The hard spectral edge of the original [42A example](pairblind-proof.md) can give infinite time second moment, so the result does not automatically cover it.
