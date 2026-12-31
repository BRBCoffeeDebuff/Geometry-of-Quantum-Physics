# 40V · An inclusive spectrum gives an event bound

[Reader](visible.md) · [Sources and frozen design](visible-protocol.md) · [Checks](visible-check.md)

## 1. Geometry of the measured spectrum

Use the neutral chiral current and one particle-hole wave of [40U](octaves-proof.md), with angular frequencies in reference units and an assumed common conversion from frequency to energy. Normalize the outgoing fermionic wave in $dp\,dq$ as
$$
\psi(p,q)=f(E)H_E(r)/\sqrt E,\qquad E=p+q,\quad r=p/E,
\quad |H_E|=1,\quad \int |f(E)|^2dE=1 .
$$
Here $f$ includes the incident spectral phase. A current excitation of frequency $k>0$ is a bosonic mode. The particle and hole are internal coordinates. Their numbers are not the detector count.

Use continuum normalization $[a(k),a^\dagger(k')]=\delta(k-k')$. The current annihilator is the fermion density lowering momentum by $k$, divided by $\sqrt k$. On a single particle-hole vector its two nonzero components, in a fixed phase convention, are
$$
\begin{aligned}
(a(k)\psi)_0 &= k^{-1/2}\int_0^k \psi(p,k-p)dp=f(k)A(k),\\
(a(k)\psi)_{1,1}(p,q)&=k^{-1/2}[\psi(p+k,q)-\psi(p,q+k)],\\
A(E)&=\int_0^1 H_E(r)\,dr .
\end{aligned}
$$
To see this, apply the normal-ordered bilinear $\int c^\dagger(l-k)c(l)dl$ with the negative half-line filled. The particle can drop by $k$, a lower hole can be filled by an electron from above it, or the particle can fall exactly into the hole. The two commutators have opposite signs by the canonical anticommutation relations, as in [Lemma 3.3](visible-protocol.md). Filling the hole gives the vacuum term and fixes normalization by the length $k$ of available momenta. The identities are understood after smearing. One can start with smooth compact pair waves, integrate the squared norms weighted by $k$ and use the energy identity below to pass by continuity to finite-energy packets. On a frequency band bounded away from zero this also controls the unweighted number norm.

The squared norm of that vector is the inclusive mean number per $dk$, summing over every possible companion. The components are orthogonal. In the second use $E=p+q+k$, $r=p/E$, $z=k/E$. At fixed $k$ the Jacobian for $dp\,dq$ is $E$. After converting $dk$ to $E\,dz$, each incident total contributes
$$
d\overline N_E(z)=|A(E)|^2\delta_1(dz)+G_E(z)\frac{dz}{z},\qquad
G_E(z)=\int_0^{1-z}|H_E(r+z)-H_E(r)|^2dr,\quad 0<z<1.
$$
Average over $|f(E)|^2dE$ for the pulse. The disintegration follows from total conservation and frequency-diagonal number measurements. It requires no sharp-frequency input vector and no simultaneous measurement of $E$ on each trial. This is a chord formula for an **inclusive** density. [Earlier work](visible-protocol.md) already gives the energy sum rule and related shifted-phase spectra. It would be incorrect to integrate the number density and call it a probability of conversion.

Indeed the integral of $G_E$ is the squared chord over the ordered half of a unit square. Hence
$$
\int_0^1 G_E(z)dz=1-|A(E)|^2,\qquad
0\le G_E(z)\le4(1-z).
$$
The first identity is both a sign check and the normalized total energy budget. Constant phases and delays give zero converted energy. The density at large $z$ has a shrinking domain even for an arbitrarily complicated phase.

## 2. A uniform bound on invisible energy

Fix total $E$, omit its subscript and call the energy fractions in an outgoing number record $z_i$, so $\sum_i z_i=1$. At threshold $t$ let $S=\sum_{z_i<t}z_i$. Then $\mathbb E S=\int_0^t G(z)dz$. The pointwise bound gives $4t-2t^2$. A better uniform estimate follows by extending $H$ by zero off $(0,1)$. The squared norm of its translated difference on the full line is $G(z)+2z$ for $0<z<1$. The extra pieces have unit modulus on two strips. Plancherel with unitary Fourier transform gives
$$
\mathbb E S+t^2=2t\int_{\mathbb R} |\widehat H(\xi)|^2
[1-\operatorname{sinc}(\xi t)]d\xi\le \tfrac52 t .
$$
Here $\operatorname{sinc}(x)=\sin(x)/x$ is at least $-1/4$. For $0\le x\le\pi$ it is nonnegative, up to 4 use $\sin x\ge-(x-\pi)$, and beyond 4 use $|\sin x|\le1$. This estimate does not assume a smooth phase. It bounds lost energy even if a count of low-frequency quanta is hard to control.

## 3. Convert an energy budget to a statement about launches

Choose $0<a<1/2$, $t<1-a$. Let $F$ denote a record with multiple excitations but fewer than two at or above $t$. The following inequality holds separately for every record
$$
{\bf1}_F\ \le\ \frac Sa+
\sum_{1-a<z_i<1}\frac{z_i-(1-a)}{a}.
$$
If all are below threshold then $S=1$. If only one is visible, of size $z<1$, the missing energy is $1-z$. When that is below $a$, the second term supplies exactly the shortfall. For a single unconverted excitation, the strict endpoint excludes it from the sum. All other cases have nonnegative right hand side.

Taking expectations using the inclusive density gives
$$
\Pr(F)\le \frac{(5/2)t-t^2}{a}+
\frac4a\left[a-\frac{a^2}{2}+(1-a)\log(1-a)\right].
$$
The second term integrates $(z-1+a)4(1-z)/(az)$ only over the high tail. We chose $a=0.30$ as a convenient analytical split, not a measured parameter. No maximization over experimental outcomes was used.

Take $0.999\le E\le1.001$. The physical band $[0.02,1.01]$ covers all above its lower cutoff. Using $t=20/999$ throughout can only undercount. The first term costs less than 0.165498, the second less than 0.071034. Subtract both from [40U's certified multiple-excitation lower bound](octaves-bound.csv) of 0.904310. We obtain $\Pr(N_{\rm visible}\ge2)\ge0.667778$. The [calculation](visible.py) uses rational arithmetic and a lower partial sum of $-\log(1-a)$ to bound the subtraction conservatively. The aperture remains fixed in the lab. For the held-out band at $\sqrt2$ the comparisons in the tables use an upper filter edge scaled to include its full total, or the corresponding scaled apparatus. The same fixed upper edge 1.01 cannot be silently applied there.

This conclusion relies on a single incoming excitation, total conservation and the particular one-pair wave after the current transformation. A generic energy-conserving state could consist entirely of two excitations, one with $z<t$ and one with $z>1-t$. The total alone supplies no positive probability of two visible events. The shrinking high-frequency tail is essential.

## 4. Detectors

With only one illuminated input of a lossless frequency-independent balanced splitter, each creation operator is mapped to a normalized equal sum over output ports. Conditional on $n$ accepted quanta, the number in either port is binomial even for an entangled spectral wave. The spatial factors are identical and the unused input is vacuum. For independent efficiency $\eta$ in each arm, threshold detection gives
$$
P_0=(1-\eta)^n,\quad P_{\rm single}=2[(1-\eta/2)^n-(1-\eta)^n],
\quad P_{\rm both}=1-2(1-\eta/2)^n+(1-\eta)^n .
$$
Both-click probability is nondecreasing in $n$ and in efficiency by coupling the same splitter labels and loss draws. A frequency-dependent efficiency bounded below works under independent thinning. Thus the bound from two alone is $\eta^2/2$. At 0.8 the product gives at least 0.213689 per launch. This is a statement about complete collection in the chosen spectral band. Arbitrary dead times across launches, uncalibrated mode rejection and early gate closure are outside this guarantee.
