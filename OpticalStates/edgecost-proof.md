# A finite-resource separation at a transparent spectral edge

[Guide](edgecost.md) · [Prior art](edgecost-protocol.md) · [Numerical audit](edgecost-check.md)

Use [47V](lostfield-proof.md) with $C=\sqrt{1-x^2}$ and $B=L=x$ acting by multiplication on $0<x<1$, a unit flat difference amplitude $\alpha=1$, equally likely shifts $\pm\alpha/2$. Take a finite band above zero physical frequency. Bound the total mean **incident** excitation before the signal by $n$. The partner, readout and time costs are unrestricted. Let $p_*(n)$ be minimum error as an infimum over all normal inputs with arbitrary retained systems and measurements. Let $p_G(n)$ further require a Gaussian incident marginal. A possibly non-Gaussian purification and arbitrary joint measurement are still allowed.

## Statement

With natural logs,

$$
\frac18\le\liminf_{n\to\infty}\frac{-\log p_*(n)}n
\le\limsup_{n\to\infty}\frac{-\log p_*(n)}n\le1 ,
$$

$$
\frac\pi2\le\liminf_{n\to\infty}\frac{-\log p_G(n)}{\sqrt n}
\le\limsup_{n\to\infty}\frac{-\log p_G(n)}{\sqrt n}\le\pi .
$$

The powers differ. The leading constants are bracketed. These are single-use bounds for a specified continuum. They do not compare the engineering costs of generating the probes.

## 1 · A common lower bound on errors

Use the [47V discarded displacement](lostfield-proof.md). For any $f$ and $r=\alpha-Lf$ the squared overlap between appropriate purifications is

$$
\exp(-\|Cf\|^2)|\chi_{\rm in}(r)|^2 .
$$

The purifications differ from physical ones only by an unobserved unitary. Reading the whole purification cannot be worse than reading the available systems. The equal-prior pure binary error is at least one quarter of the squared overlap.

For a normalized mode $r/\|r\|$, the variance of the generator of a unit coherent shift is at most $b_n=(\sqrt{n+1}+\sqrt n)^2$. Indeed $W(r)=\exp(-i\sqrt2\|r\|P)$ in aligned coordinates, $\operatorname{Var}Q+\operatorname{Var}P\le2n+1$ and their product is at least $1/4$. Thus for $\sqrt{b_n}\|r\|\le\pi/2$,

$$
|\chi_{\rm in}(r)|\ge\cos(\sqrt{b_n}\|r\|).
$$

This is the usual quantum speed limit. On a purification the orthogonal speed of a unitary orbit is its generator standard deviation, and integrating it bounds the arccosine of the absolute overlap. For a Gaussian marginal the stronger exact characteristic formula gives $|\chi_{\rm in}(r)|^2\ge e^{-b_n\|r\|^2}$ without the smallness condition.

## 2 · Gaussian price

Minimize $\|Cf\|^2+b_n\|\alpha-Lf\|^2$ pointwise. Its value is

$$
K=\int_0^1 \frac{b_n(1-x^2)}{1+(b_n-1)x^2}\,dx=R_{b_n-1}\sim\pi\sqrt n
$$

in [47V notation](lostfield-proof.md). Hence $p_G\ge e^{-K}/4$. Conversely, read one output mode $u$ in position. Squeeze the corresponding input mode $C u/\|Cu\|$ to variance $1/(2b_n)$ using $n$ excitations. Its output position noise variance for normalized $u$ is $(\|Bu\|^2+\|Cu\|^2/b_n)/2$. Its means are $\pm\langle u,C\alpha\rangle/\sqrt2$ for real $u$. Maximizing squared signal divided by variance over $u$ gives $K$ by Cauchy–Schwarz. Thus $p_G\le\Phi(-\sqrt K)$. The two rates follow by the normal tail asymptotic.

## 3 · A hard residual budget

Define $F(s)=\min\{\|Cf\|^2:\|\alpha-Lf\|\le s\}$ for $0<s<1$. Use the positive multiplier $\lambda$ on the squared residual. Pointwise minimization gives

$$
r_\lambda(x)=\frac{1-x^2}{1-x^2+\lambda x^2},\quad
f_\lambda(x)=\frac{\lambda x}{1-x^2+\lambda x^2},\quad
\|r_\lambda\|=s .
$$

The residual norm decreases continuously from 1 to 0. Equality at this multiplier proves optimality. Rescale $z=\sqrt\lambda x$. Then $\sqrt\lambda s^2\to\pi/4$ and $F(s)/\sqrt\lambda\to\pi/4$. The limiting integrands are $1/(1+z^2)^2$ and $z^2/(1+z^2)^2$ on the positive half-line. For $\lambda\ge2$ replace $z^2$ in each denominator by $z^2/2$ for domination. Thus $F(s)\sim\pi^2/(16s^2)$. Choosing $s=(\pi/2-n^{-1/2})/\sqrt{b_n}$ gives

$$
p_*(n)\ge\tfrac14 e^{-F(s)}\sin^2(n^{-1/2}),
$$

which proves the upper limit on the unrestricted negative log.

## 4 · Use the same geometry to design a wave

Now choose $s=\pi/(2\sqrt n)$, $n\ge4$. Use the unnormalized output direction $u=\lambda C/(1-x^2+\lambda x^2)$, where $C$ here denotes its real multiplier. It satisfies

$$
Cu=\lambda r_\lambda,\quad Bu=Cf_\lambda,\quad
\langle u,C\alpha\rangle-\|Cu\|s=\|Bu\|^2=F(s).
$$

Indeed write $\alpha=r_\lambda+Lf_\lambda$ and substitute. For every other direction $v$, the same decomposition bounds the margin $\operatorname{Re}\langle v,C\alpha\rangle-\|Cv\|s$ by $\|Bv\|\sqrt{F(s)}$. Thus the closest simulation also selects the best measurement direction for a fixed support margin.

Put a cosine wave in the incident mode $Cu/\|Cu\|$ on $|Q|\le s/\sqrt2$, zero outside. Its mean excitation is $\pi^2/(4s^2)-1/2+s^2(1/3-2/\pi^2)/4\le n$. Use vacuum on orthogonal modes. Read position on $u/\|u\|$ and decide by sign. In unnormalized units the smallest distance to the wrong side before vacuum noise is $F(s)/\sqrt2$. The noise standard deviation is $\sqrt{F(s)/2}$. Hence $p_*(n)\le\Phi(-\sqrt{F(s)})$ with $F(s)\sim n/4$, proving the lower limit $1/8$. For this design the exact risk is

$$
\int_{-1}^1\cos^2(\pi z/2)\,
\Phi\left(-\sqrt F-\frac{\lambda s^2(1+z)}{\sqrt F}\right)dz .
$$

Restricting to $-1\le z\le-1+1/n$ costs only polynomial probability and gives the same exponential rate $1/8$. A cosine was sufficient. Its finite-$n$ optimality is not claimed.

**Cost relocated.** The packet width in normalized frequency is of order $1/\sqrt\lambda$, hence $1/n$ for this design. Narrowing requires increasingly long temporal modes. Hard band edges can give infinite temporal second moments. The proof imposes no time limit. Excluding any fixed interval next to zero instead gives a finite [47V](lostfield.md) cost and nonzero error floor for both classes.
