# 71M · One cubic weight compares space and time

[Index](README.md) · [Prior work and test design](cubicball-protocol.md) · [Program](cubicball.py) · [Data](cubicball-data.csv) · [Alias](cubicball-alias.csv) · [Fields](cubicball-fields.csv) · [Trials](cubicball-trials.csv) · [Replay](README.md#replay)

**Use the cube of the distance left to the edge of a ball.** Take a photograph of a wave and average the field with that weight. For the clock reading, slice the same ball into thin slabs and use each slab's total weight at the corresponding time. The middle slab supplies the largest weight.

If a free wave moves at speed $c$, these two averages agree. On the whole of spacetime, agreement at every center for **one** ball size forces the scalar wave equation on tempered fields. The quadratic version fails. On an explicitly limited range of frequencies we can even say how well the wave equation holds if the two recordings nearly agree.

![Cubic weight in space, its projection in time, and sensitivity on a logarithmic scale](cubicball.png)

## The instrument and its limit

Let $R>0$, $T=R/c$, $c>0$. For a signed field component take two normalized linear averages with densities

$$
w_R(x)=\frac{15}{\pi R^3}(1-|x|/R)_+^3,\qquad
h_T(t)=\frac{3}{2T}(1-|t|/T)_+^4(1+4|t|/T).
$$

At unit scale, radial integration gives the density $60r^2(1-r)^3$ for radius. Integrating over a slice at coordinate $v$ gives $30\int_{|v|}^1 r(1-r)^3\,dr$ for $|v|\le1$, exactly the clock weight. The support fits the original ball and clock of [71K](pointwindow.md), half the extent of [71L](onewindow.md). The densities have units of inverse volume and inverse time. A camera that reports only intensity cannot average a signed component this way.

Write $D$ for the temporal average minus the spatial one and $L=T^2(\partial_t^2-c^2\Delta)$. If $u$ is square-integrable with both $R|k|,T|\omega|\le\sqrt{20}$ in Fourier support, or periodic with those same spectral bounds, then

$$
.01\,\|Lu\|_2\le\|Du\|_2\le\tfrac1{28}\|Lu\|_2 .
$$

For instance, an upper bound .0002 on the true RMS difference on a periodic box implies at most .02 RMS in the scaled wave equation. This requires the complete norm or a certified sampling rule and independent bandwidth checks. A single reading can vanish by cancellation.

## Proof including the constants

Put $z=\sqrt{s}$. Spatial and temporal responses are the same function $H$ of their respective squared frequencies. Integrating the polynomial by parts gives

$$
H(s)=60\int_0^1 r^2(1-r)^3\operatorname{sinc}(zr)\,dr
=\frac{360}{z^6}\left[z^2+z\sin z-4(1-\cos z)\right]
$$

with $\operatorname{sinc} x=\sin(x)/x$ and the continuous values at zero. For a random slice coordinate $V$, $H(s)=\mathbb E\cos(zV)$. The second and fourth moments are $1/14,1/70$ by integrating the radial density times the angular moments $1/3,1/5$. Since $1-x^2/6\le\operatorname{sinc} x\le1$ by integration of the cosine bounds,

$$
1/28-s/840\le -H'(s)=\tfrac12\mathbb E[V^2\operatorname{sinc}(zV)]\le 1/28.
$$

This gives at least $1/84$ through $s=20$. Beyond that, differentiation gives

$$
-H'(s)=180s^{-4}\left[4s-24+(24-s)\cos z+9z\sin z\right].
$$

Bound the last two terms below by $-\sqrt{(24-s)^2+81s}$. The difference of the squares of $4s-24$ and that root is $15s(s-15)$. Rationalizing the difference gives a lower bound on the bracket of $15s(s-15)/(8s)\ge15s/32$ for $s\ge20$. Hence throughout the half-line

$$
-H'(s)\ge m(s)=\begin{cases}.01 &s\le20,\\80/s^3&s>20.\end{cases}
$$

With $a=R^2|k|^2$ and $b=T^2\omega^2$ we have $H(b)-H(a)=(a-b)\int_0^1-H'((1-y)a+yb)\,dy$. Local division as in [71L](onewindow.md) proves the exact tempered equivalence, including at zero. On a band $\max(a,b)\le S$, the integral lies between $m(S)$ and $1/28$. Plancherel gives the norm claim. A sequence of periodic unit tones with spatial and temporal indices $n,n+1$ at $R=T=1$ defeats every uniform positive lower bound as $n$ grows. The readings go to zero while the scaled residual grows.

## Why use a cube?

Within $(1-r)^d_+$ on the unit ball for **nonnegative integer** $d$, the cube is the first option with no frequency aliases.

* The uniform and linear responses are $3(\sin z-z\cos z)/z^3$ and $12(2-2\cos z-z\sin z)/z^4$. They are negative at $2\pi$ and $5\pi/2$, respectively. Both start at one and tend to zero, so continuity forces repeated values.
* The quadratic response is $30[(4+2\cos z)z-6\sin z]/z^5$. At $z=7\pi/2$ it is positive with derivative $30(2z^2-16z-30)/z^6>0$. It later tends to zero. [Direct integration](cubicball-alias.csv) finds identical responses .00932927 at 10.99557 and 11.46060 to the shown precision. The cubic gives .02157347 and .01888966.

Strict positivity via dimension change is [prior mathematics](cubicball-protocol.md). The elementary estimates here let us avoid appealing to it and specify a measurement tolerance.

## Checks and decision

[Spatial and temporal quadrature](cubicball-data.csv) use separate integrals. At 80, ten nodes miss by .142 and 128 pass the registered $10^{-9}$ tolerance against the high-precision formula. In the [periodic check](cubicball-fields.csv) the low-band RMS difference is .3113 with scaled residual 11.54, inside the bounds. A high-frequency case has residual 200.29 and difference below $5\times10^{-7}$. Grid points integrate deterministic fields.

In the [one registered analogue](cubicball-protocol.md) read a unit cosine at a crest. At $kR=3$ the reading is zero for $\omega T=3$ and −.02590 for $\sqrt{10}$. Given the latter change of one unit in squared frequency, the conservative response magnitude is at least .01. For 1,600 independent launches of Gaussian difference noise .04 RMS and total absolute bias at most .001, threshold −.005 has each error bounded by $e^{-4^2/2}<.000336$. [Simulated readings](cubicball-trials.csv), seed 71013. The smaller gap test is the sole primary comparison here. The broken quadratic and grids serve as checks. A calibrated failure challenges the specified wave law, masks or apparatus.

Use the cubic for detecting a mismatch and the [chord](ballprofile.md) for a quiet vacuum average. A single linear test covers classical waves and the free quantum field equation equally. The differential equation remains the shorter mathematical description. The spatial picture makes a testable time comparison easy to build. It assumes $c$ and global translation of the comparison. It supplies no mechanism for a photon, a detector event or a universal unit of action.
