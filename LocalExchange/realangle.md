# 71I · The three-eighths coefficient for real field packets

[Index](README.md) · [Prior work and test design](realangle-protocol.md) · [Program](realangle.py) · [Data](realangle-data.csv) · [Truncation](realangle-cutoffs.csv) · [Budget](realangle-trials.csv) · [Replay](README.md#replay)

**The largest long-range correlation of real Maxwell packets has a simple coefficient, three eighths.** The earlier bound counted the full complex wave amplitude. A localized, real-valued observable constrains how the two quadratures fit together. Imposing that constraint reduces the leading overlap from the earlier upper bound by a factor of $3/8$.

This number describes the most favorable *normalized* field correlation between two separated regions. It is neither a probability of detecting a photon nor a universal action quantum. The result uses established free-field geometry. No experimental data or priority claim is involved.

![Opposite errors of finite boost matrices and the real-field bounds on the angle](realangle.png)

## Claim and geometry

Let M be the supremum of the absolute real inner product between unit vectors of the ordinary **nonvacuum** Maxwell real Fock subspaces of two simultaneous balls of equal radius r, separated by $d>2r$. As in [71H](betweenballs.md), set
$$
 s=\operatorname{arcosh}(d/(2r)),\qquad q=e^{-2s}.
$$
Then
$$
 \boxed{\frac38\ \le\ \frac{M}{q^2}\ \le\
 \max\left\{q,\frac38+\frac58 q^2\right\}.}
$$
In particular $M=(3/8)q^2+O(q^4)\sim(3/8)(r/d)^4$. The upper bound transfers to the scale-weighted apparatus by [71G](meterdistance.md). A lower bound on the free supremum does not imply that an unknown apparatus realizes the maximizing vectors.

### 1. The real restriction

By the reflected-wedge reduction in 71H, M is the squared norm of the modular quarter power of a wedge restricted to the nearer ball's real space. Conformally map the wedge and the ball to concentric double cones of radius ratio $e^{-s}$. Write K for the outer real subspace and $J,\Delta$ for its modular conjugation and positive modular operator. Let L be the compact conformal energy in the corresponding circle coordinates. [Buchholz, D'Antoni and Longo, Proposition 3.1](realangle-protocol.md) gives the product of quarter powers as $e^{-sL}U$, where U maps the inner interval to the outer one. Conjugation by U also carries the inner modular operator to the outer one. Thus
$$
 M=\sup_{\xi\in K,\ \|\xi\|=1}\|e^{-sL}\Delta^{1/4}\xi\|^2 .
$$
Here and throughout the vacuum part is removed.

Put $D=-\log\Delta/(2\pi)$ and $C=\operatorname{sech}(\pi D)$. If $\xi\in K$ then $w=\Delta^{1/4}\xi$ satisfies $Jw=w$ since $J\Delta^{1/2}\xi=\xi$. Its norm cost is
$$
 \|\xi\|^2=\|\Delta^{-1/4}w\|^2
 =\tfrac12(\|\Delta^{-1/4}w\|^2+\|\Delta^{1/4}w\|^2)
 =\|C^{-1/2}w\|^2.
$$
Conversely every J-fixed unit u gives $w=C^{1/2}u$ and $\xi=\Delta^{-1/4}w\in K$ of norm one. The products $\Delta^{\pm1/4}C^{1/2}$ are bounded by scalar functional calculus. This treats the potentially unbounded inverse explicitly.

The geometric reflection J preserves L (it reverses circle rotation and is antiunitary) and sends D to $-D$, hence preserves C. For an operator preserving this real form, its norm there equals its complex norm by writing a vector as real plus i times real. Therefore
$$
 M=\|q^{L/2} C^{1/2}\|^2=\|q^{L/2}Cq^{L/2}\|.
$$
The dropped-reality estimate simply replaces C by identity, losing information.

### 2. Lowest weight

On a positive discrete series of integer lowest weight h use levels $L|n\rangle=(h+n)|n\rangle$. With a harmless phase convention D has zero diagonal and nearest-neighbor entries $\sqrt{(n+1)(n+2h)}/2$. This is the Möbius raising and lowering algebra with the boost normalization of the [nested identity](realangle-protocol.md). The bottom matrix coefficient of its flow is
$$
 \langle0|e^{-itD}|0\rangle=\operatorname{sech}^{2h}(t/2).
$$
For verification substitute the coefficients $\sqrt{(2h)_n/n!}\,(-i\tanh(t/2))^n\operatorname{sech}^{2h}(t/2)$ into the tridiagonal evolution. They start at the first basis vector, have unit squared sum by the binomial series and are in the generator domain at finite t. Here the label 0 is the bottom of the representation, not the global vacuum.

Fourier inversion of the hyperbolic secant gives
$$
 c_h=\langle0|C|0\rangle
 =\frac1{2\pi}\int_{-\infty}^\infty\operatorname{sech}^{2h+1}(t/2)\,dt
 =\frac{\Gamma(h+1/2)}{\sqrt{\pi}\Gamma(h+1)}
 =4^{-h}\binom{2h}{h}.
$$
The time-axis representation of either Maxwell helicity starts at $h=2$. The energy-two space consists only of lowest vectors of that weight. Multiplicities carry identity and all higher particle sectors start at energy at least four. Hence $P_2 C P_2=(3/8)P_2$.

### 3. Remainder and observation

C preserves energy parity because a half rotation sends $D\mapsto-D$. Odd energies contribute at most $q^3$ to M. On the even part
$$
 q^L\le q^2[(1-q^2)P_2+q^2 I].
$$
Sandwich by $C^{1/2}$ and use $\|C^{1/2}P_2 C^{1/2}\|=3/8$. For the lower bound evaluate $q^{L/2}Cq^{L/2}$ in a lowest vector. This proves both bounds, including the absence of an order-$q^3$ correction to the leading maximum at small q.

The [three-bin design](threebins-protocol.md) pays half the upper bound in table operator norm. At $d/r=2.8$ this plus .003 additional instrument error gives total .00915, inside the original .01 budget. The [recomputed risks](realangle-trials.csv) are below $5.88\times10^{-7}$ and $5.11\times10^{-28}$. At 2.5 radii this bound cannot certify the same budget. This is the same planned test, not an additional analysis of outcomes.

## Checks and negative result

The [second integral](realangle-data.csv) uses the boost spectral density $2^{2h-1}|\Gamma(h+ix)|^2/(\pi\Gamma(2h))$, obtained from the Fourier transform of the bottom flow. Independent boost-time and spectral quadratures agree with the binomial expression within $10^{-9}$ for h=1 through 4. The [program](realangle.py) integrates the weighted orthogonal polynomials generated by the tridiagonal recurrence to compress C **after** applying the function to D. Restricting the resulting form to 2, 6, 12 and 20 levels gives variational lower estimates, subject to floating-point and integral errors. At three radii the 20-level estimate for $M/q^2$ is .37724, below the rigorous .38831 upper bound.

[Truncating D first](realangle-cutoffs.csv) is unreliable. Eight and nine levels give .2373 and .5200 for the same bottom coefficient. Even 512 and 513 levels differ by .00583. These finite matrices do not certify the infinite-system result.

**Assessment.** The geometric ratio and real condition together explain a numerical coefficient without a fitted parameter. The proof is longer than a conventional two-point calculation for a single chosen smear. Its gain is an optimum over arbitrary real localized packets. A concrete field profile approaching that optimum would make the result more useful.
