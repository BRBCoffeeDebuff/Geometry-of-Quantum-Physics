# 33V · Spectral law of one saturated pulse

[Reader explanation](spectrum.md) · [Literature and design](spectrum-protocol.md) · [Precise hypotheses and domain proof](height-proof.md)

## 1. Conclusion

Use [33U](height-proof.md) with equality of the single boundary mean. Write $m_x$ for the frequency measure of the real label, folding its two frequency signs onto the positive axis,
$$
m_x(d\omega)=2|\hat x(\omega)|^2\,\frac{d\omega}{2\pi},\quad\omega>0 .
$$
It has total mass $Q(0)$, first moment $C(0)$ and second moment $v(0)^2$. For multiple components sum their squared magnitudes. Let $Y$ be a spectral measurement of $H$ in the boundary state with the reference energy subtracted, in inverse time. For every $s\ge0$,
$$
\mathbb E e^{-sY}
=\exp\left[\int_0^\infty(e^{-s\omega}-1)\,m_x(d\omega)\right].
\tag{1}
$$
Thus the law equals that of the sum of a Poisson number of independent positive frequencies, mean count $Q(0)$ and individual law $m_x/Q(0)$ for a nonzero pulse. A zero pulse has $Y=0$ almost surely. This is the standard **compound Poisson** law. The formula follows without assuming a photon number observable or a preparation made of independent parts.

## 2. Derivation

Choose a horizontal lift on the depth interval, joining the local lifts by constant phases. By the equality case of [33U Eq. 4](height-proof.md#3-proof-including-regularity) the vector
$$
b(u)=e^{-\int_0^u C(r)\,dr}\psi_u
$$
has derivative $-Hb(u)$ almost everywhere. It is locally absolutely continuous. For each bounded spectral interval $[-M,M]$, let $P_M$ be its projection. The bounded-generator initial value problem implies
$$
P_M b(u)=e^{-uH}P_M\psi_0.
$$
Here $\psi_0$ means the unsmoothed pulse, with $\Omega$ reserved for the vacuum. Taking squared norms and increasing $M$ yields by monotone convergence
$$
\int_{\mathbb R}e^{-2u\lambda}\,\mu_{\psi_0}(d\lambda)
=e^{-2\int_0^u C(r)\,dr}
=e^{Q(u)-Q(0)}.
$$
This route avoids applying an unbounded exponential without a domain check. The right side stays at most one for arbitrarily large $u$. Any positive mass on $(-\infty,-\delta]$ would diverge for $\delta>0$. Thus even an arbitrary self-adjoint clock has no negative spectral mass **on this state**. Substitute $s=2u$ and $Q(u)=\int e^{-2u\omega}m_x(d\omega)$ for (1).

For finite mass, expand the exponential to obtain the distribution
$$
e^{-Q(0)}\sum_{n=0}^\infty\frac{m_x^{*n}}{n!},\qquad m_x^{*0}=\delta_0.
$$
Indeed this probability has the stated transform. Uniqueness also follows by mapping $Y$ to $e^{-s_*Y}\in[0,1]$ for fixed $s_*>0$. Values at integer multiples of $s_*$ give its moments, and polynomials are dense in continuous functions on that compact interval. No moment series expansion in $H$ is required.

The atom at energy zero has weight $e^{-Q(0)}$. By 33U it is all along the reference ray even if the ground subspace is larger. Mean and variance are $\int\omega\,dm_x$ and $\int\omega^2\,dm_x$ as required. Higher moments need extra integrability. Positive energies of a nonzero open-line pulse have an absolutely continuous distribution because $m_x$ does. For a single discrete mode of frequency $\omega_0$ with the corresponding smoothing law, the same argument with $m=Q(0)\delta_{\omega_0}$ gives multiples of $\omega_0$. This special case uses a rotating plane with no stationary part. Physical energies require multiplication by the chosen action unit.

## 3. What follows at finite precision

Assume here $H\ge0$. Let $\epsilon=C(0)-E(0)$, preserving both exact speed bounds. Replace $C$ in $b(u)$ by $E$ to form $\tilde b$. Then
$$
\tilde b'+H\tilde b=e^{-\int_0^u E(r)\,dr}r_u,\qquad
r_u=\dot\psi_u+(H-E)\psi_u,\qquad
\int_0^\infty\|r_u\|^2du\le\epsilon .
$$
Apply variation of constants on each bounded spectral interval and use contraction, then let the intervals increase. The norm distance of $\tilde b(u)$ from $e^{-uH}\psi_0$ is at most $\sqrt{u\epsilon}$. Both norms are at most one. Their squared norms differ by at most twice this bound. The difference between $e^{-2\int E}$ and $e^{-2\int C}$ at that depth is at most $2u\epsilon$. Thus the absolute prediction error for (1) is at most
$$
\sqrt{2s\epsilon}+s\epsilon .
$$
For $s=1$ and $\epsilon=10^{-6}$ in the chosen units this is .001416 or less. This does not bound errors for arbitrary sharp energy bins. The energy and speed calibration errors must be budgeted separately.

## 4. Checks and a competing preparation

For the [33U packet](height-checks.md), $m=e^{-\omega}d\omega$. Formula (1) gives $e^{-s/(1+s)}$. The zero atom is $e^{-1}$ and the density for $y>0$ is
$$
e^{-1-y}\sum_{n\ge1}\frac{y^{n-1}}{n!(n-1)!}
=e^{-1-y}\frac{I_1(2\sqrt y)}{\sqrt y}.
$$
This follows by convolving exponential densities. A [cutoff scan](spectrum-score.csv) controls the discarded tail by $\Pr(\mathrm{Poisson}(1)>n)$. Direct scaled Bessel quadrature agrees with both the transforms and gamma-mixture [bin probabilities](spectrum-data.csv) to $10^{-10}$ by $n=24$.

The [simulation](spectrum.py) generates exponential waiting times on a unit interval and independent exponential marks at every arrival. Its [nested samples](spectrum-mc.csv) test the distributional representation. They do not independently establish the geometrical premise. At 1,048,576 trials the score is .606551, estimated standard error .0003725, prediction .606531. Held-out parameters .5 and 2 differ from the predictions by .000066 and −.000021. No fit.

For a contrasting pure state take three eigenvalues $0,1,b$ with probabilities
$$
p_0=1/e,\quad p_b=1/[e(b-1)],\quad p_1=1-p_0-p_b .
$$
These ensure mean one. The second moment is $1+b/e$, so variance two requires $b=2e$. The preliminary choice $2e-1$ failed the moment assertion and was discarded. Use real amplitudes $\sqrt{p_j}$, advance them by $e^{-itY_j}$ and at depth $u$ multiply them by $e^{-uY_j}$ and renormalize. This gives a consistent family on the translated smoothing orbit, converging to its unique ground. The boundary speed squared in both directions is exactly 2. At $u=.75$ the squared speeds are .188734 against the allowed .128. [Finite differences](spectrum-control.csv) confirm both tangent calculations within $10^{-8}$. The boundary mean and variance, both initial speeds and the zero-energy atom do not fix the distribution on their own.

## 5. Why the histogram cannot identify microscopic events

The same spectral data have a realization on $L^2(\mu_{\psi_0})$ with clock multiplication by $Y$, initial vector 1 and normalized depth factors $e^{-uY}$. It reproduces the whole saturated translated smoothing orbit. Its energy has multiplicity one. For the broadband example the one-mark and two-mark densities overlap at **every** positive energy. A count cannot be a deterministic function of this measured energy. Extra degrees of freedom or a specified further measurement would be needed to resolve such a count. For example a level $2\omega$ of a two-mode oscillator can contain one excitation at $2\omega$ or two at $\omega$. An energy-only apparatus does not distinguish them. Nothing here specifies which port stores a record.
