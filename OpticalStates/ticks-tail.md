# 38J · Exponentially short memory still leaves a long correlation

[Reader](ticks.md) · [Clock construction](ticks-proof.md) · [Analytic precedents](ticks-protocol.md) · [Compact version](windows-proof.md)

## A positive-energy lemma

Let $F(t)=\int_{[0,\infty)} e^{i\omega t}d\mu(\omega)$ for a nonzero finite positive measure with finite first moment. Suppose $g(t)=\operatorname{Im} F(t)$ satisfies $|g(t)|\le C e^{-\beta|t|}$ for some $\beta>0$. Then the real part cannot vanish at an unbounded sequence of delays. More precisely, either $F$ is a positive constant or there is a first nonzero odd moment $M_j=\int s^j g(s)\,ds$, and
$$
\operatorname{Re} F(t)=\mu(\{0\})-\frac{M_j}{\pi t^{j+1}}+O(t^{-j-2}),\qquad t\to+\infty. \tag{1}
$$

**Proof.** If $g=0$, Fourier uniqueness makes the measure symmetric, hence supported at zero. Otherwise its sine transform $g$ is odd, integrable, and Lipschitz by the first moment. Its Fourier transform is analytic in a strip by the exponential bound. Some moment must be nonzero, or all derivatives at the origin would vanish. Even moments vanish by parity.

The Hilbert transform $\mathcal H$ has multiplier $-i\,\mathrm{sgn}\,\omega$. Thus
$$
\operatorname{Re}F(t)-\mu(\{0\})=-\mathcal H g(t)
=-\frac1\pi\operatorname{pv}\int_{\mathbb R}\frac{g(s)}{t-s}\,ds.
$$
For justification, the Fourier transform of $g$ is the difference of the measure and its reflection up to constant factors. Since $g$ is integrable this difference has a continuous density. Away from zero the positive part of the spectrum is therefore absolutely continuous and multiplication by the sign recovers the symmetric sum without the atom. Alternatively apply the multiplier to $\sin(\omega t)$ for $\omega>0$, obtaining $-\cos(\omega t)$. The principal value is continuous by the Lipschitz and tail bounds, giving pointwise equality.

On $|s|\le t/2$ expand the kernel through $s^j/t^{j+1}$. The integrated remainder is bounded by $2t^{-j-2}\int |s|^{j+1}|g(s)|ds$. The missing moment tails are exponentially small with polynomial factors. Outside that region and at least one unit from $t$, absolute integration costs $O(e^{-\beta t/2})$. In the last unit use the principal value to pair $g(t-h)-g(t+h)$. This is bounded by the smaller of $2h\int\omega d\mu$ and $2Ce^{-\beta(t-1)}$. After division by $h$ and integration from zero to one the result is $O((1+t)e^{-\beta t})$. This proves (1). The constant or the leading inverse power fixes the eventual sign.

## Two consequences for memory

1. **A raw quadrature.** For [the weight in the clock construction](ticks-proof.md) take $F=K$, whose measure has finite first moment. If its unit label can be approximated by local weights on $[-L,0]$ with error $O(e^{-\gamma L})$ in the action norm, then $\operatorname{Im} K(d)$ decays exponentially. Indeed take $L=|d|/2$. The compact approximant and its translate commute, and the difference of the skew inner products is at most the norm error times the sum of the two label norms. The lemma rules out clock orthogonality. A sufficient condition for the excluded approximation is an exponentially decreasing $H^1$ norm of the raw weight on $(-\infty,-L)$. A smooth cutoff over one unit then has exponentially small $H^1$ error, hence exponentially small form error. More directly $\operatorname{Im}K(d)=\int\eta(t)\eta'(t-d)dt$ decays exponentially under this raw bound. The ideal independent train must fail these short-memory conditions.
2. **A bounded event.** Let $B$ be a fixed past effect and use the centered vector $\psi=(B-\langle B\rangle I)\Omega$ as in [38I](windows-proof.md). Assume finite mean translation energy $\|H^{1/2}\psi\|^2<\infty$ and a separating vacuum for the past. Suppose bounded local self-adjoint effects $B_L$ in $[-L,0]$ satisfy $\|(B-B_L)\Omega\|\le C e^{-\gamma L}$. Centering costs at most twice this error. For $L=|d|/2$ the approximants commute at separation $d$, so their corresponding $F_L(d)$ is real. A two-term norm estimate on the centered vectors gives the required exponential bound on $\operatorname{Im} F(d)$. The lemma now excludes independent vacuum bits at an unbounded sequence of delays if their joint probabilities are given by the products of the translated effects. The zero-vector exception is a scalar effect by separation. In the present field the density argument in 38I also applies to the whole past. Finite energy of a bounded effect's centered vector is an extra regularity premise. Boundedness alone does not give it.

The lemma uses no exact compact support for the true event and no conformal rotation. Its premise concerns the imaginary part, the expectation of the commutator divided by $2i$ for self-adjoint observables. Merely observing an exponentially small **real** covariance at several sample times does not imply the premise. The result is asymptotic with no uniform minimum detectable signal. It does not ban approximate independence, a nonstationary design or a joint reporting rule using memory.
