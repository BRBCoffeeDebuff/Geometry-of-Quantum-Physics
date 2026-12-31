# 42U · From a single lossless phase response to a Gaussian field

[Reader's guide](onefilter.md) · [Literature](onefilter-protocol.md) · [Checks](onefilter-check.md)

## 1. Precise claim

Let $Y$ be a real centered linear random field on real smooth compactly supported tests on the line, with finite variance
$$
 V(h)=\gamma A(h)=\gamma\int_0^\infty \omega|\widehat h(\omega)|^2\,d\omega/\pi,
 \qquad \gamma>0,\qquad \Phi(h)=\mathbb E e^{iY(h)} .
$$
Use the mean square extension to the real Hilbert completion, represented by the complex functions on positive frequencies and their conjugate reflections on negative frequencies. Smooth compact tests are dense there, for example by smooth approximation away from zero in frequency followed by cutting off the Schwartz inverse transforms in time. The variance and $\Phi$ are continuous, with $|\Phi(h)-\Phi(g)|\le\sqrt{V(h-g)}$. Write $T_bh(t)=h(t-b)$, $D_rh(t)=h(t/r)$ and
$$
 \widehat{R_ch}(\omega)=\frac{c-i\omega}{c+i\omega}\widehat h(\omega),\qquad c>0.
$$
These preserve $V$. Assume

* $\Phi(D_rh)=\Phi(h)$ for all $r>0$,
* $\Phi(R_ch)=\Phi(h)$ for one fixed $c$ and all $h$,
* $\Phi(h+T_b g)\to\Phi(h)\Phi(g)$ as $b\to+\infty$ for every fixed pair.

It suffices to assume these on the original tests. The continuity estimate is uniform in the isometries applied to each test. **Then $\Phi(h)=\exp[-V(h)/2]$ for every $h$.** Applying this to all real linear combinations gives joint Gaussianity. Conversely the Gaussian law has both invariances and clusters by the Riemann–Lebesgue lemma on the integrable cross spectrum. No fourth moments, probability densities, a priori independence of frequencies or infinite divisibility are required.

## 2. Generate independent phase changes

All these operators act on the tests. The inverse of a bijective statistical symmetry is also a symmetry. This allows formal quotients of two filters without building an acausal inverse. Conjugation by $D_r$ changes $c$ to $c/r$ or $rc$ depending on the order. Thus every $R_d$ for $d>0$ preserves $\Phi$.

Work on a compact positive interval $K=[u,v]$ away from zero. A continuous branch of the phase is $\theta_d(\omega)=-2\arctan(\omega/d)$. For fixed real $t$, the phase of $(R_{d+t/N} R_d^{-1})^N$ has a lift tending uniformly on $K$ to
$$
 t\,\partial_d\theta_d(\omega)=2t\omega/(d^2+\omega^2).
$$
For large $N$ the rates are positive. Hence exponentials of real linear combinations of these limiting profiles act as symmetries on tests supported in $K$ and its reflection.

Their span is dense in the continuous real phases on $K$. In the variable $x=\omega^2$, the closed linear span of $1/(x+p)$, $p>0$, contains constants by multiplying by $p$ and taking $p\to\infty$. It is an algebra by partial fractions, including coincident factors by a limit, and separates points. Stone–Weierstrass and multiplication by the nonvanishing $\omega$ give the claim. Piecewise continuous phases with finitely many jumps follow by bounded convergence on each test. The rotation on negative frequencies is always conjugate so the resulting time test stays real. Symmetry for all tests in the completion follows for the needed multipliers by exhaustion in $K$.

## 3. Independent frequency bands and a logarithm

For $h,g$ supported in disjoint positive intervals and their reflections, apply the identity phase on the first band and a delay on the second. Endpoints are null. Then
$$
 \Phi(h+g)=\Phi(h+T_b g)\longrightarrow\Phi(h)\Phi(g).
$$
This extends to arbitrary finite partitions by induction. Scaling each term independently proves independence. The constant phase $\pi$ gives reality of $\Phi$. In each interval $I$ write $h_I$ for the restriction. By $1-\cos x\le x^2/2$,
$$
 \Phi(h_I)\ge 1-V(h_I)/2 .
$$
Partition sufficiently finely in variance. Multiplying these lower bounds and sending the largest variance to zero gives $1\ge\Phi(h)\ge e^{-V(h)/2}>0$. The spectral measure of a fixed test is absolutely continuous, so such partitions exist. Extension from compact bands follows by continuity. Thus $L(h)=-\log\Phi(h)$ is continuous, between zero and $V(h)/2$, and additive across disjoint frequency intervals.

## 4. A circle mean avoids any assumption about higher moments

For a fixed band-limited $h$ write $F(z)=L(zh)$, where a complex number multiplies positive frequencies and its conjugate multiplies the reflected ones. This is a continuous radial function on the plane. For $z\in\mathbb C$, $s\ge0$, average
$$
 I(b)=\frac1{2\pi}\int_0^{2\pi} L(zh+s e^{i\alpha} T_b h)\,d\alpha .
$$
For each **fixed** $b$, approximate the delay by a constant phase in each of many narrow frequency intervals. Additivity of $L$ turns the average into a sum. In each summand the new phase translates the angular variable, so the average equals the corresponding integral at $b=0$. Taking the mesh to zero proves $I(b)=I(0)$ by continuity and the variance bound. No uniform approximation in unbounded $b$ is needed.

Now pass to $b\to\infty$. Clustering gives the limit pointwise in $\alpha$ and the integrand is bounded by $(|z|+s)^2 V(h)/2$. Consequently
$$
 \frac1{2\pi}\int_0^{2\pi}F(z+s e^{i\alpha})\,d\alpha=F(z)+F(s).
 \tag{1}
$$
Convolve with a smooth radial compactly supported probability density in the plane. By (1) the convolution equals $F$ plus a constant, so $F$ is smooth. The circle average is $F(z)+s^2\Delta F(z)/4+o(s^2)$. At the origin the finite second moment gives $F(s)=s^2 V(h)/2+o(s^2)$. Hence $\Delta F=2V(h)$. Subtract $V(h)|z|^2/2$. The difference is harmonic, radial on the whole plane and zero at zero. The mean value property makes it identically zero. Set $z=1$ and pass to general tests by density. This proves the claim.

## 5. Limits of the inference

* **No filter symmetry.** The [42P process](chords-proof.md) at $\gamma=1$ has the same variance, scale symmetry and clustering but a strictly positive fourth cumulant. The theorem forces a failure of filter invariance at each positive rate for some test. [Explicit calculation](onefilter-check.md).
* **No clustering.** Multiply the Gaussian field by an independent nonconstant positive random amplitude $B$ with $\mathbb E B^2=1$. All filters and dilations preserve the law, yet the characteristic of two widely separated copies of a nonzero test tends to $\mathbb E e^{-B^2 V(h)}>(\mathbb E e^{-B^2 V(h)/2})^2$. Two-point covariance decay alone would miss this example.
* **No scale symmetry.** All powers of a single fixed filter still preserve variance. The differentiation in §2 then lacks its neighboring rates. This argument does not settle sufficiency of a lone rate with only translation clustering. A pure delay always leaves the stationary paired process unchanged. With invariance separately given for an open interval of filter rates, the same proof works since an annihilating signed measure's Stieltjes transform vanishes there and hence on all positive rates by analyticity.
* **Independent copies.** If a balanced sum of two independent identical blanks has the original law, $\Phi(h)=\Phi(2^{-n/2}h)^{2^n}$. The second moment limit yields the Gaussian immediately. See the [related midpoint calculation](../ActionScale/divide-proof.md). That argument uses an independently available second copy and a mixing rule. Here the relative delay is within one process.
* **Quantum interpretation.** Random variables on the auxiliary boundary are classical. Their Gaussian characteristic agrees with the ordinary free vacuum for the matching commutator normalization. The [reflection construction](reflection-proof.md) and identification of physical energy still need their own premises. An ordinary free-field vacuum stays unchanged through passive scattering because annihilators mix linearly with annihilators. Neither proof derives a classical joint meter for incompatible quadratures.
