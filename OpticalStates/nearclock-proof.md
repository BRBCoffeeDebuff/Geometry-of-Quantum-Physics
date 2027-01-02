# Finite information about the spectrum and a continuous counterexample

[Reader](nearclock.md) · [Checks](nearclock-check.md) · [Literature and protocol](nearclock-protocol.md)

Let $B$ be an upper bound on the true mean, $E$ the occupied frequency in units of the question frequency and $e$ an upper bound on the continuous-prior error for $K$ hidden cycles. Any experimental advantage from a grid or leakage must first be added to the upper error estimate. For any $t>0$ and certified $\ell\le\lambda(t)$ put $s=B+te-\ell$. By [51Q, Eq. 1](foldclock-proof.md) and [51P](clockarc-proof.md),
$$
\mathbb E\{E+V\}\le s+\eta/2+t/(2K\eta)
$$
where braces mean fractional part and the smoothing variable has support $[0,\eta]$ and mean $\eta/2$. This holds even for an apparatus chosen for the window.

**Distance.** The distance $d(E)$ to the nearest integer is 1-Lipschitz. Hence $d(E)\le V+\{E+V\}$. Taking $\eta=\sqrt{t/(2K)}$ yields
$$
\mathbb E d(E)\le s+\sqrt{2t/K}=D.
$$
For a pure clock the modulus of its one-period overlap is at least $(1-2\pi D)_+$ by the triangle inequality on $1-e^{-2\pi i E}$. The same bound applies to the overlap of the specified purification. For a band test with $0<\delta<1/2$, take $\eta=\sqrt{t/K}<\delta$. On $d(E)>\delta$ one has $\{E+V\}>\delta$. Therefore
$$
\Pr(d(E)>\delta)\le\frac{s+\sqrt{t/K}}{\delta}.
$$
These bounds only become strong for scores sufficiently close to optimal. Means, errors and all distances here are dimensionless.

**Two identical records.** Use the prepared ladder wave with coefficients $c_n$ from [51R](clockcertificate.py), mean 0.499994195 to the precision shown. Let $b=10^{-5}$. Compare two additional independent pure factors, each evolving by its own nonnegative frequency.

1. An integer generator with probabilities $1-b/2$ at zero and $b/2$ at one.
2. Multiplication by $v$ on $L^2([0,b],dv)$ with constant normalized amplitude $1/\sqrt b$.

Add the generators on the two factors. Both total means are identical and below 0.5. The second has an entirely absolutely continuous spectral law on disjoint bands. It can equivalently be written as a single scalar wave on the union of the intervals $[n,n+b]$. Measure the same canonical phase on the ladder factor and identity on the second factor. At every time, integration over the common offset gives the same original likelihood. Every decoder receives the same data. The error is below 0.1045 for both. By taking a near-optimal wave at $B-\epsilon$ and $b=2\epsilon<1$, the same example approaches the actual optimum at any fixed positive $B$, by continuity. The mean can be exactly $B$ by using the 51P optimizer at $B-\epsilon$.

After $k$ integer periods the squared overlap of the first clock with its preparation is one. For the second it is $\mathrm{sinc}^2(kb)$ with normalized sinc. Thus the second has zero overlap at $k=100000$. The equality of dial records is exact, independent of the resolution or number of trials. An extra independent factor with probability $(b/2)/(j+1/4)$ at $j+1/4$ and the rest at zero also preserves the mean and reading while making the second moment unbounded as $j$ grows. A finite maximum occupied frequency cannot be inferred either.

This counterexample uses a specified readout blind to a degree of freedom. It would fail with complete access to that motion. The observed energy budget alone does not supply that access.
