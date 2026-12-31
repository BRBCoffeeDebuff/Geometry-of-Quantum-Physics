# 37V · An optimal simultaneous rotation

[Plain account](mixer.md) · [Prior work](mixer-protocol.md) · [Data and controls](mixer-check.md)

## 1. What is being optimized?

Use the action space of [37U](cut-proof.md). The field $v=f'$ drives the following two alternatives at every rate $k>0$, starting from rest in the distant past.

$$
(\partial_t+k)P_1=v,\qquad
(\partial_t+k)P_2=kP_1,\qquad
W_n f(t,k)=a_n P_n(t,k),\qquad
a_1=\sqrt{2/\pi},\quad a_2=\sqrt{4/\pi}.
$$

For $n=1,2$, the frequency response to $v$ is $a_n k^{n-1}/(k+i\omega)^n$. With $\omega>0$ its normalized vector in complexified $L^2(dk)$ is

$$
h_{n,\omega}(k)=a_n\sqrt\omega\frac{k^{n-1}}{(k+i\omega)^n}.
$$

The norm is one by integrating $1/(1+r^2)$ or $r^2/(1+r^2)^2$ on $r>0$ after $k=\omega r$. Its negative-frequency counterpart is the conjugate. Thus $\|W_nf\|^2_{L^2(dt\,dk)}=\int|\hat v|^2/|\omega|\,d\omega/(2\pi)=\mathcal A(f)$. Both alternatives are causal isometries with the same action units. The positive-frequency notation is for transfer functions. No complex signal is supplied to the device.

Allow any fixed real skew-adjoint contraction $K$ on $L^2(dk)$ acting at each instant, including completely nonlocal mixing **among rates**. The oriented comparison is $\langle W_nf,KW_ng\rangle$. Taking the antisymmetric part of a more general contraction on rates gives another contraction. At each positive frequency the comparison has multiplier $-i c_K(\omega)$ relative to $B$, where

$$
c_K(\omega)=i\langle h_{n,\omega},K h_{n,\omega}\rangle,\qquad -1\le c_K\le1.
$$

Use conjugate linearity in the first argument. The multiplier for $B(f,Jg)=-\sigma(f,g)$ is $-i$ there. Equivalently the ratio for the pair $(f,-Jf)$ is the action-weighted average of $c_K$. Narrow packets can approach each tone value by continuity. This is **not** a ratio for arbitrary pairs whose reference areas can cancel. A constant $c_K$ does multiply the whole form on every pair. Tones are limiting tests, with no finite-action delta frequency assumed.

## 2. Knowing just one frequency

Write $h=u+iv_0$ with real components (here $v_0$ is a rate vector). Then $c_K=-2\langle u,Kv_0\rangle$. Remove the component of $v_0$ along $u$ and use contractivity. A directed quarter turn on the two-dimensional span attains

$$
\sup_K c_K=2\sqrt{\|u\|^2\|v_0\|^2-\langle u,v_0\rangle^2}
=\sqrt{1-\left|\int h^2\,dk\right|^2}.
$$

In the degenerate case the answer is zero. For the two filters, $\int h^2dk=-i a_n^2/(2n-1)$ by differentiating $(r/(r+i))^{2n-1}$ and integrating. This gives 0.77117784 and 0.90546864. In particular even a tone-specific contraction cannot give unit area. This is the elementary two-vector form of the [known discrimination bound](mixer-protocol.md).

## 3. One design for every frequency

Rescale to fixed rate units, write $x=\log k$, and use the unitary real map $h\mapsto e^{x/2}h(e^x)$. Tone vectors become translations $T_\lambda H_n(x)=H_n(x-\lambda)$ of the frequency-one profile, with $\lambda=\log\omega$. Use the same letters for operators after this change.

**Reduction.** For any $K$ average $T_{-s}KT_s$ over $[-L,L]$ in matrix elements. Every average is a real skew contraction with score at every tone at least $\inf_{\omega>0}c_K(\omega)$. On separable $L^2$ take a subsequential weak operator limit as $L\to\infty$ by diagonal extraction on a countable dense set and the uniform bound. The properties and the inequality pass to that limit. Conjugating by any fixed translation changes an average in norm by at most the relative symmetric difference of the intervals, tending to zero. Thus the limit commutes with all translations. No scale symmetry of the original mixer has been assumed.

With the unitary Fourier transform in $x$, a translation-commuting bounded operator is a multiplier. Indeed it commutes with the spectral projections of multiplication by frequency, hence with all bounded multiplication operators. Applying to indicators of nested finite intervals gives consistent multipliers there, bounded by the operator norm. Skew-adjointness and reality give the form $-i m(\xi)$ with $m$ real odd, $|m|\le1$. The score is now independent of the tone. Writing $\rho_n=|\widehat H_n|^2$,

$$
\sup_K\inf_{\omega>0}c_K(\omega)
=\int_0^\infty|\rho_n(\xi)-\rho_n(-\xi)|\,d\xi. \tag{1}
$$

The upper bound follows by pairing opposite frequencies. The odd sign of the difference attains it.

## 4. Evaluating the densities

Mellin transformation is exactly Fourier transformation after the preceding unitary change. For $z=n-\tfrac12-i\xi$,

$$
\widehat H_n(\xi)=\frac{a_n}{\sqrt{2\pi}}\int_0^\infty\frac{k^{z-1}}{(k+i)^n}dk
=\frac{a_n}{\sqrt{2\pi}}i^{z-n}\frac{\Gamma(z)\Gamma(n-z)}{\Gamma(n)} .
$$

Use the beta identity first for positive real denominator shift, then analyticity in the shift off the negative real axis, or rotate the contour. Use $\log i=i\pi/2$. This evaluates a transfer integral and does not continue measured time data. Gamma reflection and recurrence give

$$
\rho_1(\xi)=\frac{e^{\pi\xi}}{\cosh^2(\pi\xi)},\qquad
\rho_2(\xi)=2(\tfrac14+\xi^2)\rho_1(\xi).
$$

Both favor $\xi>0$. Thus the same optimal mixer in the normalized log coordinates is the Hilbert transform on **log rate**, with multiplier $-i\,\mathrm{sgn}\,\xi$. This is a real orthogonal quarter turn. It acts on simultaneous readings. For the first filter (1) integrates to $2/\pi$ by differentiating the hyperbolic secant. For the second, integration by parts yields

$$
c_2=\frac1\pi+\frac8\pi\int_0^\infty \xi\,\mathrm{sech}(\pi\xi)d\xi
=\frac1\pi+\frac{16\,G}{\pi^3}=0.79097062\ldots,
\qquad G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}.
$$

Expansion into exponentials under the weighted integral is absolutely summable. The first value equals the factor in [37U Eq. 2](cut-proof.md). The signals entering those two constructions are different. Here the causal filter and optimization specify the fraction independently.

**Limits.** This is a minimax statement over all positive frequencies. On a finite band tuning can help. A temporal Hilbert transform would recover the target exactly but generally needs future data. An active gain can rescale the answer by $1/c_n$ and violates contraction. Measuring all rate values with infinite precision could permit other processing. The theorem neither forbids that nor fixes a physical measurement law.
