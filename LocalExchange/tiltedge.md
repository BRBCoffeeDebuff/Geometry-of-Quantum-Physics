# 79K · The cost of matching every angle

[Index](README.md) · [Prior work and test design](tiltedge-protocol.md) · [Program](tiltedge.py) · [Data](tiltedge-data.csv) · [Moments](tiltedge-moments.csv) · [Curve](tiltedge-curve.csv) · [Phases](tiltedge-phases.csv) · [Samples](tiltedge-trials.csv) · [Replay](README.md#replay)

**The sharp edge in the [two working examples](oneknob.md) was doing real work.** Imagine turning the analyzer very slightly away from perfect alignment. For a plus answer to turn into a minus, the wave must be close to its largest allowed tilt, and the detector threshold must be close to its highest possible value. With independent noise, these two small probabilities multiply.

This explains why the chance of a miss can grow like the **square** of the turn. It does not yet explain the whole curve. A stronger test at all angles pins the common edge to $45^\circ$ on the two-mode state sphere and forces one of the two densities to become unbounded there, under the regularity conditions below. The probability in a thin strip still tends to zero. There is no infinite power or divergent physical field.

![Small turns test both tails. A bounded example matches the small-angle coefficient and the overall linear term yet gives a measurable residual.](tiltedge.png)

A bounded example matches the small-angle coefficient and the global linear part exactly. Its largest error on the displayed grid is only about **0.32 percentage points**. A good-looking plot can hide a wrong mechanism.

## Precise restriction

Use the independent source and scalar meter of [79J](oneknob.md). Let $U=r_3$ for a random unit Stokes vector $r$. Independently draw a threshold $T$ with symmetric density. Answer plus for $n\cdot r>T$. Require the plus probability $(1+n_3)/2$ for every unit $n$. No assumed azimuthal symmetry is needed for a necessary condition. Average over analyzer azimuth to make the relative azimuth uniform.

Perfect certainty at north and independence imply $\operatorname{ess\,inf}U\ge\operatorname{ess\,sup}T$. A strict gap would give an entire cone of certainty, contrary to the target. Thus the endpoints coincide. Take this common value $h$ in $(0,1)$, and put $\alpha=\arccos h$ and $s=\sin\alpha$.

Assume densities on $[h,1]$ and $[-h,h]$, smooth except at the edges $U=h$, $T=\pm h$. Near the positive meeting point assume
$$
 p_U(h+x)=x^{a-1}C_U(x),\qquad p_T(h-y)=y^{b-1}C_T(y)
$$
for $a,b>0$, with $C_U,C_T$ smooth up to zero and $C_U(0)=c_U>0$, $C_T(0)=c_T>0$. Here smooth means arbitrarily differentiable, including at $U=1$ from inside. Then necessarily
$$
 \boxed{h=1/\sqrt2,\qquad (a,b)=(1/4,7/4)\quad\text{or}\quad(5/4,3/4).}
$$
These are powers for integrated edge probabilities. Density exponents are one less. The two pairs in 79J attain these cases. In its edge construction the product with the fixed midpoint gives powers $1/4$ for the source or $3/4$ for the meter directly from the beta variables. Folding adds one to the respective power because the folding variable has smooth nonzero density at $1/2$. Equivalently integrating the conditional beta density over $L$ from the squared coordinate to $1/2$ introduces an interval of vanishing length. The smooth changes of variable and acceptance weights are nonzero there.

## First check, an almost perfect setting

For a small angle $\theta$ from north and a uniform relative azimuth $\phi$, the imbalance equals
$$
 (h+x)\cos\theta+\sqrt{1-(h+x)^2}\sin\theta\cos\phi .
$$
A miss requires $x+y\le\theta$ since changing the analyzer moves any projection by at most its chord length. Divide $x,y$ by $\theta$. In this bounded triangle the limiting condition is that their scaled sum lies below $s(-\cos\phi)_+$. The equality surface has zero measure. The product of the two power weights is integrable and dominates the rescaled integrands up to a constant. By dominated convergence, with $m=a+b$,
$$
 P(-\mid\theta)\sim c_Uc_T\,s^m\frac{\mathrm B(a,b)}{m}
 E[(-\cos\phi)_+^m]\,\theta^m .
$$
The target is $\sin^2(\theta/2)$. Hence $a+b=2$ and $c_U c_T s^2\mathrm B(a,b)=2$. In particular the local order alone does allow two ordinary densities that both end in a jump.

## Second check, the entire angular response

By the Legendre projection calculation in 79J, for each odd $l\ge3$,
$$
 0=F_l G_l,\qquad F_l=E P_l(U),\qquad G_l=E[P_{l-1}(T)-P_{l+1}(T)].
$$
Write $k=l+1/2$, $\psi=k\alpha-\pi/4$ and $D=(2/(\pi k s))^{1/2}$. At high odd degrees one has
$$
 \frac{F_l}{D c_U\Gamma(a)(s/k)^a}=\cos(\psi-\pi a/2)+o(1),
 \qquad
 \frac{G_l}{4sD c_T\Gamma(b)(s/k)^b}=\sin(\psi+\pi b/2)+o(1).
$$

For detail, isolate the edges with smooth cutoffs. The rest extends to smooth functions on $[-1,1]$. Its Legendre integrals decay faster than any fixed inverse power by repeated integration by parts with $-[(1-t^2)f']'$. The endpoint factor kills the boundary terms. In an edge neighborhood away from the poles, use the uniform expansion [DLMF 18.15.12–13](https://dlmf.nist.gov/18.15.E12) through at least four terms. Its leading oscillation is $\sqrt{2/(\pi k\sin\vartheta)}\cos(k\vartheta-\pi/4)$ at $t=\cos\vartheta$. The difference at adjacent degrees introduces $2\sin\vartheta$ times the sine of this phase. The two meter edges contribute equally by parity.

For the source set $\vartheta=\alpha-v$ and for the upper meter edge $\vartheta=\alpha+v$. The distances in the densities become $s v+O(v^2)$. The local Fourier integral of $v^{p-1}$ times a smooth cutoff and amplitude has leading factor $\Gamma(p)e^{\pm i\pi p/2} k^{-p}$ times its amplitude at zero, by [DLMF 2.3.20](https://dlmf.nist.gov/2.3.E20). This yields the stated formulas including the opposite phase shifts. The subsequent oscillatory terms get the same extra edge decay and an additional inverse power of $k$. The uniform remainder is negligible after division because $a,b<2$.

Since $b=2-a$, the two leading factors are $\cos w$ and $-\sin w$ for $w=\psi-\pi a/2$. Thus $\sin(2w)\to0$ along **all** successive odd degrees. Its argument advances by $4\alpha$. The sine addition formula forces $\sin(4\alpha)=0$ since the absolute cosine tends to one. The only interior solution is $\alpha=\pi/4$. At $l=2j+1$ this gives $w=j\pi/2+\pi/8-\pi a/2$, so $a=1/4$ modulo one. The two positive possibilities with $a<2$ give exactly the claimed pairs.

More is true. In the first case $G_l$ cannot vanish at large degrees $l=3,7,11,\ldots$, so $F_l$ must vanish exactly there. At $5,9,13,\ldots$ the roles reverse. The second case interchanges the two sides. Only the sufficiently large degrees are covered.

## A failed attempt to make the shapes ordinary

Use uniform $T$ on $[-h,h]$ and, for $x=(U-h)/(1-h)$, density $1+d(1-2x)$ on $[0,1]$. Set
$$
 h=(\sqrt{13}-2)/3,\qquad d=(3h-1)/(1+h).
$$
The density is positive. Substitution gives the required small-turn coefficient $1/4$ and $E U\,(3-h^2)/2=1$ for the linear harmonic. But the signed third harmonic is about .003900 and the fifth about $-.008053$. Both must vanish. This failure is exact. Integrating $P_2-P_4$ and $P_3$ against the two densities gives $G_3=-7(1-h^2)^2/8$ and $F_3=h(7h^2-2h-1)/4=(95\sqrt{13}-343)/54$. Neither is zero.

## What this does and does not test

Run `python3 -B LocalExchange/tiltedge.py` with [pinned versions](README.md#replay). [Small-angle integration](tiltedge-data.csv) restricts both coordinates to the possible miss region before quadrature. Its ratios to the analytic asymptotes at $10^{-5}$ radians came within .000009 of one. [High harmonics](tiltedge-phases.csv) at degrees 701 through 903 sampled here matched their predicted normalized phases within .0043. The pure power controls labeled quarter and five quarters verify the asymptotic phases only. Matching the exponents is insufficient for exact probabilities. [Low moments](tiltedge-moments.csv), a separate [adaptive angular integral](tiltedge-curve.csv) and [360,000 direct draws](tiltedge-trials.csv) per case at seed 79011 give independent checks. The largest resolved rate discrepancy from the integral was below .000315.

The result excludes bounded profiles in the stated class. It does not cover atoms, multiple internal singularities, arbitrary rough laws, correlated randomness, or the endpoint mechanisms with a fixed source or zero threshold. No finite-resolution experiment can establish an unbounded density from this theorem. Truncating an integrable spike and renormalizing can approximate the original distribution in total variation, hence uniformly approximate every event probability. The quantum projection law itself needs none of this tuning.
