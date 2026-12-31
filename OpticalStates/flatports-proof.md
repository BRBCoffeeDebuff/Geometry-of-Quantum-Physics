# Testing an invisible real circle with a known norm

[Reader](flatports.md) · [Checks](flatports-check.md) · [Literature and protocol](flatports-protocol.md)

## Model and Fourier reduction

Work in $\mathbb R^{2m}$, $m\ge2$. Identify each independently calibrated coordinate pair with one complex number as notation. This chooses a provisional alignment. A real mask $a$ of length one applies the same coefficients to both quadratures, and the power is $|a^T f|^2$. Total power is one. Consider a great circle $f(t)=x\cos t+y\sin t$ with real-orthonormal $x,y$, whose coordinates we now write in $\mathbb C^m$. Then

$$
p=(x-iy)/2,\quad n=(x+iy)/2,\quad
f(t)=e^{it}p+e^{-it}n,\quad
p^\dagger n=0,\quad \|p\|^2+\|n\|^2=1 .
$$

Conversely the last two conditions give a unit real great circle. For any held-out unit complex combiner $c$, the power is constant plus a second harmonic of amplitude

$$
r_c=2|c^\dagger p|\,|c^\dagger n|
=\tfrac23\left|\sum_{j=0}^2 I_c(t_j)e^{-2it_j}\right|,\qquad t_j=2\pi j/3 .
$$

If neither part vanishes, orthogonality gives $\max_c r_c=\|p\|\|n\|$, attained by an equal mixture of their normalized vectors with any relative phase. This is half the possible peak-to-peak swing. Flatness of all tested ports forces the intended phase plane exactly when it excludes nonzero $p,n$.

## Exact criterion and number of masks

Let $A$ have the real unit masks as rows. A passing circle with two senses exists precisely when the rows can be partitioned into $S,T$ such that $\ker A_S,\ker A_T$ contain a pair of nonzero orthogonal vectors, one in each, with kernels taken over the complex numbers. Indeed a flat row kills one of the two vectors. Conversely normalize such vectors to length $1/\sqrt2$ for a full-swing counterexample. The condition has the same answer over the reals. If both kernels are nonzero and at least one has dimension two or more one linear constraint can always be met. If both are lines their generating real normals decide the question.

This is the [complement argument for phase retrieval](flatports-protocol.md) with the extra orthogonality from the supplied norm. Equivalently, the same masks separate **normalized real** vectors up to sign. A real pair of equal norms with identical squared readings gives orthogonal sum and difference in complementary kernels. The reverse construction uses the same sum and difference after rescaling. This is a reduction to familiar phase retrieval, without a priority claim.

With at most $2m-3$ masks, choose groups of size at most $m-1,m-2$. The two kernels have dimensions at least one and two. With $2m-2$ masks take normalized rows $(1,t,\dots,t^{m-1})$ at distinct positive $t$. Any $m$ span by Vandermonde. A remaining balanced partition has two normal vectors given by polynomial coefficients of the products of $(z-t)$ over the respective groups. Their corresponding coefficients have identical alternating signs and are nonzero, so their inner product is strictly positive. This proves sharpness for unrestricted individual masks with known norm. Orthogonal output banks can read multiple masks at once.

Two complete bases also suffice if any $m$ of their $2m$ rows span. For the identity stacked over an orthogonal matrix this holds if all square minors of the second matrix are nonzero, true for almost every real orthogonal mixer. Each minor is analytic and not identically zero on either component, as seen from signed permutations.

## A finite-precision guarantee

In the two-basis case let $\sigma$ be the smallest singular value over all $m$-row submatrices. With unit $P=p/\|p\|$ and $N=n/\|n\|$ put $h=\max_a |a^T P|\,|a^T N|$. At least $m$ rows have the same factor at most $\sqrt h$, whence $\sigma^2\le mh$. Therefore $\max_c r_c\le m\max_a r_a/(2\sigma^2)$ when $\sigma>0$. A tiny minor can make this estimate useless.

For a better conditioned alternative choose a uniform coordinate with probability $2/(m+2)$ and otherwise a uniform vector of independent signs divided by $\sqrt m$. Overall reversal is immaterial. The fourth moment has the three pairings of Kronecker deltas divided by $m(m+2)$. Indeed odd multiplicities vanish, two distinct squares average $1/[m(m+2)]$ and the fourth power averages three times that. Thus

$$
\frac{m(m+2)}4 E_a r_a^2
=\|p\|^2\|n\|^2+|p^T n|^2+|p^\dagger n|^2
\ \ge\ \max_c r_c^2 .
$$

The final term vanishes. An orthogonal real pair gives equality. A uniform real sphere has the same moments. The displayed finite design has $m+2^{m-1}$ masks, a cost at large $m$.

## Which held-out port fails?

Take $p=(1,1,0,0)/2$ and $n=(0,0,1,-1)/2$. Their supports are disjoint and remain disjoint after the normalized Sylvester Hadamard transform. Every reading in these two bases is $1/4$. The new combiner $c=p+i n$ gives $(1-\sin 2t)/2$. All this agrees with ordinary wave theory. No assumption about which preparation produced these real components or how power becomes an individual record is justified by the calculation.
