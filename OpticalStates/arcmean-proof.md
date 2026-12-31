# 44C · An averaged small-turn theorem with finite error

[Reader](arcmean.md) · [Screen](arcmean-protocol.md) · [Verification](arcmean-check.md)

Let $d:S^2\times S^2\to[0,\pi]$ be a Borel symmetric distance with zero diagonal, satisfying the triangle inequality, with coincident images allowed. It defines the measured mismatch $q(d)=\sin^2(d/2)$ as in [44B](localangle-proof.md). Write $d_s$ for the random measured angle for a Haar-rotated ordered pair at true separation $s$. Put $Q(s)=\mathbb E q(d_s)$. Initially $d(n,-n)=\pi$ for all settings. Neither an underlying Hilbert embedding nor covariance of $d$ is assumed.

## One finite step

Set $h=\pi/N$, $N\ge4$. For $y\in[0,\pi]$,

$$
 q(y)\ge q(h)+q'(h)(y-h)+c_h(y-h)^2,\qquad
 c_h=\frac{(1+\cos h)/2-(\pi-h)\sin h/2}{(\pi-h)^2}>0 . \tag{1}
$$

Taylor's integral remainder divided by $(y-h)^2$ is $\int_0^1(1-t)\cos(h+t(y-h))dt/2$. It decreases with $y$ and has its minimum at $\pi$. The numerator defining $c_h$ decreases on $[0,\pi/4]$ with positive value at $\pi/4$. In particular $c_h\to1/\pi^2$ at fine resolution.

Rotate an entire great semicircle partitioned into $N$ equal steps. Its measured increments $d_i$ satisfy $\sum d_i\ge\pi$. Each has the distribution of $d_h$ regardless of dependence. By summing (1),

$$
 \Delta=Q(h)-q(h)\ge c_h\,\mathbb E(d_h-h)^2 . \tag{2}
$$

Thus $Q(h)\ge q(h)$. Equality requires equal measured steps almost surely, and at every orientation for continuous $d$. For even $N$ the number agrees with the [known chained quantum bound](arcmean-protocol.md) after converting contrasts to miss rates. The argument uses the triangle constraint, without a bipartite quantum model.

For $N=3$ the tangent estimate fails, but the minimum is still $1/4$. Reduce excess lengths to sum $\pi$. Replacing two unequal lengths with their average strictly reduces the cost if their sum is less than $\pi$, by $q(a)+q(b)=1-\cos((a+b)/2)\cos((a-b)/2)$. A minimizer either has such a pair, is equal, or is a permutation of $(\pi,0,0)$. The last costs more. For $N=2$ every pair summing to $\pi$ ties. If the antipodal angle is only bounded below by $\pi-a$, add $a q'(h)/N$ to $\Delta$ on the right budget for $\mathbb E(d_h-h)^2$ in (2), meaning $c_h\mathbb E(d_h-h)^2\le\Delta+a q'(h)/N$.

## Control between grid points

Define $m(s)=\lceil s/h\rceil$ except $m(0)=0$ and $m(s)=2$ for $0<s<h$. Connect any two points separated by $s$ with $m(s)$ steps of length exactly $h$. On-grid use the obvious arc. Otherwise walk $m-2$ steps on that arc and span the remaining separation $\le2h$ by an isosceles spherical triangle. A vertex above the midpoint exists since $\cos h/\cos(s_{\rm rem}/2)\le1$.

Let $k=m(s)$, $j=m(\pi-s)$ and $b=\max(kh-s,jh-(\pi-s))$. Use fixed such paths from either end of a diameter to the intermediate point, and rotate the configuration together. The positive part of $d_s-s-b$ is bounded by the sum of $k$ positive parts $(d_i-h)_+$. The positive part of $s-d_s-b$ is bounded by the analogous sum over the other $j$ links, by the triangle inequality through the intermediate point. For a direct safe bound using only (2),

$$
 \|d_s-s\|_2 \le b+\sqrt{k^2+j^2}\sqrt{\Delta/c_h} .
$$

Indeed the positive and negative excesses have disjoint support, and each sum of positive increments has norm bounded by its link count times $\sqrt{\Delta/c_h}$. Both excesses can depend on positive increments, so using just the larger link count is not justified by this argument. The probability error is at most half the angular error by the derivative bound on $q$. With imperfect opposite calibration add $a$ to $b$ and adjust (2) as above.

As $h\to0$, $b\le2h$ and $k,j=O(1/h)$. Therefore $\liminf_{N\to\infty}4Q(\pi/N)/(\pi/N)^2\le1$ forces exact angular equality in mean square at every prescribed separation, by taking the same subsequence in (2). Continuity upgrades this to all pairs. Without continuity a single setting and its opposite can be reassigned to any opposite pair while leaving every such mean unchanged. For fixed antipodal slack, the term $a q'(h)/N$ is of order $ah^2$. Refining the partition alone cannot remove that uncertainty.

## A finite list never establishes the whole law

Take $0<w\le\pi/2$. Put $u(s)=\min(s,w-s)$ on $[0,w]$ and zero on $[w,\pi/2]$. For $s\le\pi/2$ put $D(s)=s+\lambda u(s)$ with $0<\lambda<1$, and set $D(\pi-s)=\pi-D(s)$. This increasing transformation of ordinary spherical distance fixes both ends. It is subadditive for $a+b\le\pi$. If $a+b\le w$, this follows from concavity of the tent and its zero endpoint at zero. In the middle interval both corrections on the right are nonnegative and the left has zero correction. If $a+b>\pi-w$ the left correction is negative. Only when one summand $a=\pi-v$ also lies there is there anything to check, and $u(v)\le u(v-b)+u(b)$ gives it. For $a+b\ge\pi$, monotonicity and the antipodal identity give $D(a)+D(b)\ge\pi$. Hence all triangles hold. The perimeter condition for a three-vector Gram realization follows by flipping one vertex to its antipode in the triangle inequality. Take $w$ below the smallest positive distance of any inspected spacing from either endpoint. Every test in the list agrees exactly while some other settings change.

## The singular example cannot evade averaging

Use the [Cantor longitude map](localangle-proof.md). For small $h$ restrict the initial point to a fixed equatorial strip and the bearing to a fixed cone around east. With uniform longitude, these restrictions have fixed positive probability and the unwrapped longitude advance lies between $c h$ and $C h$ for positive constants by smoothness of the input rotation. Pick a Cantor level with interval length $\ell=\pi 3^{-r}$ between $ch/6$ and $ch/2$. For each of its $2^r$ intervals in a longitude half-period, initial longitudes in the interval of length $\ell$ just before it cross the entire interval. These start intervals are disjoint up to endpoints. The output longitude increases by at least $\pi 2^{-r}/2$, and by uniform continuity is less than $\pi$ at sufficiently small $h$. The squared chord of the outputs is bounded below by a constant times that longitude change squared, since both stay in the strip or a fixed enlargement. Consequently $Q(h)/h^2$ is bounded below by a positive constant times $2^r\ell\,4^{-r}/h^2$, of order $(3/2)^r$. This diverges. Averaging after taking a pointwise derivative loses the singular contribution.
