# Inference from imperfect extrema without measuring derivatives

[Short version](fewteeth.md) · [Sources and scope](fewteeth-protocol.md) · [Test](fewteeth-check.md)

## Result

Retain [44Y's passive column and units](teeth-proof.md) with $B_0\le B<2\pi$ an **upper bound** on span. In bounding a shorter device one can increase the upper bound to $B_0$. Let $p$ be any one collected power, $P$ its ideal Fourier curve for the prescribed cyclic assignment, and $f=p-P$. Require $|f(n)|\le e\le1/2$ only for $1-m\le n\le m$, $m\ge1$ an integer. A total bad-power bound at each selected tone suffices simultaneously for all ports. Set $x=1/2$, $\beta=(2\pi-B)/4$, $r=n-x$ and

$$
 w(r)=\left(\frac{\sin\beta r}{\beta r}\right)^4,\qquad
 a(r)=\frac{w(r)-r w'(r)}{\pi^2r^2},\qquad
 b(r)=-\frac{w(r)}{\pi^2r}.
$$

Then the error in the halfway power is at most
$$
 e\sum_{n=1-m}^m |a(r)|
 +B\sqrt{e(1-e)}\sum_{n=1-m}^m |b(r)|
 +\frac{2}{\pi^2\beta^4}\left(\frac1{m^5}+\frac{4\beta+B/2}{4m^4}\right).
$$
Clip to one. For three outputs, port zero, $m=12$, $e=10^{-5}$ and $B=3\pi/2$, the terms are .000010001, .008402257 and .000437672 rounded upward. Their sum is below .00885, on each side of $4/9$. This is a deterministic bound, not a fitted confidence interval.

## Proof

By [44X](lastwave-proof.md), $|p'(t)|\le B\sqrt{p(t)(1-p(t))}$. At every integer $P'=0$. Therefore $|f'(n)|\le B\sqrt{e(1-e)}$ at inspected marks, and at most $B/2$ at others. This step uses passivity and a binary target at the sampled frequencies. Normalizing by the power remaining after losses need not preserve spectral support.

For completeness derive the localized Hermite identity rather than assuming decay of periodic signals. The power difference is a finite-measure transform supported in $[-B,B]$. On a large square with vertical and horizontal sides at $\pm(L+1/2)$ integrate
$$
 \frac{f(z) w(z-x)}{(z-x)\sin^2\pi z}
$$
counterclockwise. The numerator on the contour is bounded by a constant times $e^{(B+4\beta)|\Im z|}|z-x|^{-4}$, while $|\sin\pi z|^2$ is bounded below by a constant times $e^{2\pi|\Im z|}$. The exponents cancel. The integral tends to zero. At $x$ the residue is $f(x)$. At each integer the negative residue equals $a(r)f(n)+b(r)f'(n)$, by differentiating the numerator divided by $z-x$ and using the double pole. This proves the sum formula over the entire lattice.

On uninspected integers $|f|\le1$, $|w|\le(\beta|r|)^{-4}$ and $|w'|\le4(\beta+1/|r|)(\beta|r|)^{-4}$. The absolute contribution is at most
$$
\frac{5|r|^{-6}+(4\beta+B/2)|r|^{-5}}{\pi^2\beta^4}.
$$
Both sides of the tail begin at $|r|=m+1/2$. Bound the sums by integrals from $m$ using convexity on each unit interval. This proves the displayed error and convergence, without a square-integrability assumption on the original signal or measured slopes.

## Which dependence is unavoidable?

Apply the same small frequency offset $\delta$ to all three Fourier responses. This is a passive change of arm phases with unchanged span. Each assigned power at its marks is $P_0(\delta)=[(1+2\cos(2\pi\delta/3))/3]^2$. Thus
$$
 e=\frac{8\pi^2}{27}\delta^2+O(\delta^4),\qquad
 P_0(1/2+\delta)-4/9=-\frac{8\pi\sqrt3}{27}\delta+O(\delta^2).
$$
Even infinitely many such near-perfect power checks permit halfway error asymptotic to $(2\sqrt2/3)\sqrt e$. Uniform linear dependence on $e$ alone fails. The two opposite offsets give exactly the same assigned peak powers. Complex transmission measurements could break the ambiguity. We have not optimized the constant or the dependence on $m$.

The margin below $2\pi$ is essential. At equality the [lossless counterexample](teeth-proof.md) has $f(n)=f'(n)=0$ for every integer and $f(1/2)=-1/9$. There is then no frequency room for the window. This is the missing boundary contribution in a residue argument without decay.
