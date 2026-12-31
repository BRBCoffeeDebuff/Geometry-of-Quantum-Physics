# 30G · A finite optimal support for a rounded spectrum

[Physical example](roll.md) · [Prior work](roll-protocol.md) · [Stationary absorption theorem](bands-proof.md)

## What stays fixed

In energy units B the pure signal has energy $6+y$ and probability density $f(y)$. The alternatives are equal-prior time translates separated by $\tau=2\pi\hbar/B$. The independent clock has initial energy $A+a$ with law R on $[-A,A]$, $2A=W$. The closed instrument respects every free total time translation. All totals admit two orthogonal stationary report directions with a sharp payment of 5, empty signal and the rest in the apparatus. Inconclusive trials can retain signal. Full phase calibration, arbitrary rotations within a total energy and the quantum probability rule are assumptions. This is an optimization over abstract instruments, without a causal implementation or time deadline.

Remove a common phase at each total $6+A+x$. With $u(a)=e^{2\pi i a}$, the [30D overlap calculation](bands-proof.md) gives the least blank probability at zero errors,

$$
J_f(R)=\int |Z_R(x)|\,dx,\qquad
Z_R(x)=\int f(x-a)u(a)\,dR(a).
$$

A pure coherent clock can attain this. Purification supplies an upper bound on success for mixtures with the same energy law. Classical wave mixing gives the conditional amplitudes. Exclusive stochastic outcomes require the additional measurement law.

## The comparison between shapes

Start with $f_0={\bf1}_{[-1/2,1/2]}$. Use $f_r=f_0*k_r$ with
$k_r(v)=\pi\cos(\pi v/r)/(2r)$ on $[-r/2,r/2]$ and zero outside, $0<r\le1$. This gives the raised cosine **energy density**. The incident energy amplitude has modulus $\sqrt{f_r}$. The width is $1+r$, the mean offset zero and the Fourier transform at cycles per energy equal to 1 vanishes because that of the unit box vanishes. In fact the first positive zero stays at 1. The kernel transform at $0\le s<1$ is strictly positive by pairing with the decreasing cosine on $[0,r/2]$ or integrating to get $\cos(\pi r s)/(1-4r^2s^2)$ with its removable value. A uniform kernel on the same interval gives a trapezoid and the same orthogonality. Orthogonal arrival modes follow the [Nyquist criterion](roll-protocol.md).

Convolution gives $Z_{f_r,R}=k_r*Z_{f_0,R}$. The triangle inequality and the integral of the kernel imply

$$
0\le H_{f_r}(R)-H_{f_0}(R)
\le\|f_r-f_0\|_1\le 2\int|v|k_r(v)\,dv
=r(1-2/\pi),\qquad H_f=1-J_f.
$$

For the uniform kernel the last term is $r/2$. The first bound applies to any probability kernel relative to the unsmoothed spectrum when output access is complete. The last inequality integrates the length of the symmetric difference of translated intervals. These bounds pass to suprema over the same clock laws. They do not order arbitrary pairs of roll-offs. Continuity of the score does not prove continuity of the number of levels required. A coherent change in the prepared density is essential. Unobserved random frequency shifts produce a mixed state and can lose coherence.

## Exact result at W = 3/4 and r = 1

Here $A=3/8$ and $f(x)=(1+\cos(\pi x))/2$ for $|x|\le1$, zero elsewhere. Put masses $p,1-2p,p$ at $-A,0,A$, respectively. Write $Z_p$ for the resulting three-term sum, $d_p=Z_p/|Z_p|$ where nonzero, and define the real projection

$$
g_p(a)=\operatorname{Re}\left[\overline{u(a)}
   \int f(x-a)d_p(x)\,dx\right].
$$

At the zero-weight exterior one may extend $d_p$ by the direction of the nearest end phasor. Inside $[-1,1]$ the sum is bounded away from zero for the bracket used below. Outside that core only one endpoint contributes until the weight vanishes. Symmetry makes g even. For every probability law R, projection and Fubini give $J_f(R)\ge\int g_p(a)\,dR(a)$. For the three masses defining d, equality holds. In particular a **sufficient global certificate** is

$$
g_p(0)=g_p(A),\qquad g_p(a)>g_p(0)\quad(0<a<A).
$$

Then the only optimizing law has these three sites and these weights. Strict inequality confines any optimizer to the sites. Equality in projection demands alignment with $d_p$ almost everywhere. On $1-A<x<1$ only the middle and upper terms can contribute and their directions are linearly independent over the reals. Alignment fixes their population ratio, including the possibility that both vanish. The reflected interval fixes the other ratio. Normalization excludes the all-zero case. This proves uniqueness of the energy law, leaving phases free to be compensated by the instrument.

### A check over the entire energy interval

[Standalone checker](roll_cert.py), Python 3.12 with assertions enabled, uses integers and fractions only. The [calculated margins](roll-proof.csv) are printed as floats for readability. All inequalities used as certificates are checked before conversion.

~~~sh
python3 -B Absorption/roll_cert.py
~~~

Let $p_0=.30518$, $I=[.30516,.30520]$. The computed values of $g_p(A)-g_p(0)$ at the two endpoints are approximately −.00029869 and +.00035604, each within .000002. Continuity gives an exact root $p_*\in I$. At the center population $p_0$ the checker verifies the following mesh inequalities with spacing $1/1024$ in a. The last column bounds the error in a single g or derivative value.

| Interval | Mesh result at $p_0$ | Point error |
|---|---|---:|
| 0 through 1/16 | $g''>4$ | .0001 |
| 1/16 through 5/16 | $g(a)-g(0)>.01$ | .000001 each |
| 5/16 through 3/8 | $g'<-.6$ | .00001 |

Here are the bounds extending that finite computation to the continuum.

1. For all p in I, $|Z_p|>.07$ on the core. The checker verifies the minimum at midpoints, subtracting a spatial allowance from $|Z_p'|\le\pi/2<2$, a rounding allowance and $4|I|$ for population changes. Differentiation of a normalized vector costs at most the norm of the derivative divided by its length. Changing p from $p_0$ changes d by at most $\eta=4(.00002)/.07$. On the exterior it does not change d at all.
2. The $L^1$ norms of $f,f',f''$ are $1,2,2\pi$. The total variation of $f''$ including endpoint jumps is $3\pi^2$. Differentiating the convolution and phase factor bounds $|g'|<9$, $|g''|<72$ and the Lipschitz constant of $g''$ by 650. For the last, sum $(2\pi)^3+3(2\pi)^2\,2+3(2\pi)\,2\pi+3\pi^2$. These bounds hold even across changes of formula. Variation in g and its first two derivatives under a change of d is at most $\eta,9\eta,72\eta$, respectively.
3. Subtract $650/1024$ from the left curvature margin and add $72/1024$ to the right derivative margin. Between central mesh points subtract the linear interpolation error $72/(8\cdot1024^2)$ from the central separation. The signs survive these changes, the p variation and all point errors. With $g'(0)=0$, positivity of the curvature on the left and negativity of the slope on the right prove the strict inequalities needed at the root.

### Integration and arithmetic audit

The checker integrates on x cells of length $1/M$, $M=16384$. Every cut of f, its translates and the three terms defining d occurs at a cell boundary. Inside smooth pieces $|Z'_p|\le\pi/2$, $|Z''_p|\le\pi^2/2$, so $|d_p'|<23$ and $|d_p''|<1600$ by $|Z_p''|/.07+3|Z_p'|^2/.07^2$ in the core. Outside, d is constant on each side. To integrate g and its first two derivatives, use the vector convolution $V=\int f(x-a)d(x)\,dx$. The factors for $V,V',V''$ on $|x-a|<1$ are
$(1+\cos(\pi(x-a)))/2$, $\pi\sin(\pi(x-a))/2$ and $-\pi^2\cos(\pi(x-a))/2$. The boundary terms vanish since f and its first derivative vanish at the edges. Prefix sums against $1,\cos(\pi x),\sin(\pi x)$ evaluate these midpoint sums for all mesh points.

The integrands for $g,g',g''$ have second x derivatives bounded on each piece by $2400,23000,210000$ respectively. For instance set $B_j=1600\|f^{(j)}\|_\infty+46\|f^{(j+1)}\|_\infty+\|f^{(j+2)}\|_\infty$ within pieces, using 1 for the order-zero bound and $\pi^k/2$ for orders k above zero. Use $B_0,2\pi B_0+B_1,(2\pi)^2 B_0+4\pi B_1+B_2$. The composite midpoint errors are bounded by twice each stated bound divided by $24M^2$. For $|Z|$ itself use $|Z''|+|Z'|^2/.07<45$ in the core and the single-term bound outside, on total length $11/4$.

Machin's identity and alternating arctangent sums bound $\pi$ in a decimal interval of width $10^{-30}$. A Taylor rotation by $\pi/(2M)$ and integer recurrences at scale $10^{20}$ give maximum phase-vector error below $4\,10^{-15}$ using the [30F rotation estimate](split-proof.md). Each f value therefore has error below $3\,10^{-15}$, each Z below $2\,10^{-14}$, its length below $3\,10^{-14}$ by integer square root, and d below $10^{-12}$ on the core. The exterior uses a single phase directly. Weighted sums and phase differentiation up to order two amplify these errors by less than $10^4$ (integration length 2, factors bounded by $1,2,5$, rotation coefficients $1,2\pi,4\pi^2$). Use $10^{-8}$ in the projection checks and $10^{-12}$ in the scalar integral.

Finally $J(p)$ is convex and $J'(p)=2[g_p(A)-g_p(0)]$. Its tangent at $p_0$ bounds the possible gain over that design within I by $2(.00002)(|g_{p_0}(A)-g_{p_0}(0)|)$ with the stated projection allowances. Thus the checker certifies

$$
.6599871 < H_{\rm opt} < .6599873 .
$$

The separate floating point solution is $p_*\simeq.3051782515$. The flat-pulse splitting proof no longer applies. For a density with an integrable second derivative in the weak sense, splitting a point into equal neighbors at distance h changes its modulated translated profile by $O(h^2)$ in integral norm, by the second-difference formula. The first-order saving at a jumping edge is absent. This observation alone would not prove finite support. The projection certificate does.

## Independent checks and error allowance

The [solver](roll.py) uses adaptive integration for the overlap, separate Gaussian quadrature with the two full reciprocal-vector rotations per total, and exact positions for all spectral edges. [110 settings](roll-data.csv) agree within $4.9\,10^{-11}$ including held-out cases. [Quadrature](roll-check.csv) and [adding a small population at successively finer clock positions](roll-sites.csv) vary different resources. At .25 roll-off the additional level can improve the displayed fixed weights. This does not establish the optimal number for intermediate roll-offs. [Controls](roll-control.csv) include the loss of orthogonality under a .9 spectral rescaling, and the failed first-order split applied at full roll-off. Dephasing the clock or applying independent random phases on signal energy bins narrower than the smallest clock gap produces identical diagonal matrices inside each total. Only that conditional state is simulated. The two delay labels then perform equally, despite unchanged spectral intensities.

For the proposed separate test any clock confined to width .25 obeys $J\ge\cos(\pi/4)$ by projection onto the middle phase. With C correct and L wrong per launch, [30E](span-proof.md) gives $C-4L\le4(1-J)/3$. Two equal amplitudes .50 apart give opposite arrows, so their overlap cost is half the integral distance between f and its half-unit translate. For this symmetric decreasing f it equals the mass on $[-.25,.25]$, or $.25+\sin(\pi/4)/\pi$. These expressions give the adverse means and Hoeffding bounds in [the power table](roll-cost.csv). The simulations use .001 probability of converting correct to wrong in each design. They do not certify a worst case. All examples assume the stationary reader knows the pulse preparation up to the time label.
