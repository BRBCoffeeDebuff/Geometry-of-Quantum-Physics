# 85U · Two turns test one residual wave

[Index](README.md) · [Prior work and test design](twoturns-protocol.md) · [Program](twoturns.py) · [Data](twoturns-data.csv) · [Curves](twoturns-curve.csv) · [Controls](twoturns-trials.csv) · [Replay](README.md#replay)

Go back to the project's original hidden wave, a pair of complex components with a common phase ignored. Imagine nudging that wave through a small angle. Suppose the pointer shift can change by at most four step units per radian of that change. We allow the shift to sit exactly on one value over most of the sphere. This removes the density restriction of [85T](broadshift.md).

Test the same preparation with a half turn and a full turn of the pointer per step. If the dark output receives 70% of trials at a half turn, **at least 11.3967% must be dark at a full turn**. A random choice between integers zero and one gives 70% and zero. The assumption doing the work is one common, continuously varying shift generated only by the hidden wave.

![The steepest response gives a lower limit at every measured half-turn rate. An integer shift has zero full-turn rate.](twoturns.png)

The straightest way to hide the transition is to put two nearly fixed answers on opposite caps of the sphere and join them by changing as fast as allowed in the angular distance. That distance is in the space of wave states. The plot uses the wave share on its horizontal axis, so the middle part need not look straight.

## Model and sharp rule

Take $z$ uniform on the complex unit sphere in two components, modulo global phase. Its ray distance is $\rho(z,w)=\arccos|\langle z,w\rangle|$. The ray sphere has radius $1/2$. A real shift $x(z)$ obeys $|x(z)-x(w)|\le K\rho(z,w)$. A fresh draw drives each calibrated experiment, with no dependence on the test choice. The observed dark probabilities are

$$
 p=\mathbb E\sin^2(\pi x/2),\qquad d=\mathbb E\sin^2(\pi x).
$$

These are ensemble probabilities, not two observations on one trial. Fold to $y=\operatorname{dist}(x,2\mathbb Z)\in[0,1]$. This preserves both readings and never increases sensitivity. With $H(y)=\sin^2(\pi y/2)$,
$$
 p=\mathbb E H,\qquad d=4\mathbb E[H(1-H)] .
$$
So the problem is to make the variance of $H$ as large as possible at its observed mean.

Let $r=\pi/4$ and $s=\rho(z,z_0)-r$ for any fixed ray $z_0$. Its density on $[-r,r]$ is $\cos(2s)$, from the cap area $\sin^2(s+r)$. Set
$$
 y_*(s)=\min(1,\max(0,b+Ks)).
$$
Choose $b$ so $\int H(y_*)\cos(2s)\,ds=p$. The integral is continuous and strictly increasing between saturation limits. Then the **sharp floor** is
$$
 D_K(p)=\int_{-r}^r\sin^2(\pi y_*(s))\cos(2s)\,ds.
$$
The same rule covers $K=0$, giving $4p(1-p)$, and the end rates 0 and 1, giving zero. For any fixed interior rate the floor is positive for finite $K$ and tends to zero with unbounded sensitivity.

## Why no more complicated pattern helps

By [spherical isoperimetry](twoturns-protocol.md) the distribution of a $K$-Lipschitz $y$ is reproduced by a nondecreasing $K$-Lipschitz function of $s$. To see this, start with a sublevel set at the quantile corresponding to $s_1$. Expanding by $s_2-s_1$ puts at least the area of the cap at $s_2$ in the sublevel set increased by $K(s_2-s_1)$. This bounds the difference of the two quantiles, including flat regions. Taking limits handles cap endpoints.

On this sorted line $y-y_*$ is nonnegative where $y_*=0$, nonincreasing on the ramp, and nonpositive where $y_*=1$. The same signs hold for $H(y)-H(y_*)$. Unless equal almost everywhere, the two increasing curves cross, with $H(y_*)$ smaller on the left. If $c$ is the common height at a crossing, the product
$$
 [H(y_*)-H(y)][H(y_*)+H(y)-2c]
$$
is nonnegative everywhere. Integrate and cancel the linear part by equality of the means. Thus $\mathbb E H(y_*)^2\ge\mathbb E H(y)^2$. The ramp itself is allowed and attains the bound. No assumption that the original map is monotone, that its output has a density, or that a particular port wins was used.

## A formula without a numerical optimizer

When $K>2/\pi$ and the whole ramp centered at $a=(1/2-b)/K$ fits inside the sphere's latitude interval, put
$$
 A=\frac{(\pi K)^2\cos(1/K)}{(\pi K)^2-4},\qquad
 B=\frac{(\pi K)^2\sin(1/K)}{2[(\pi K)^2-1]} .
$$
Then
$$
 p=(1-A\sin(2a))/2,\qquad D_K(p)=B\cos(2a)
 =B\sqrt{1-[(1-2p)/A]^2}.
$$
Indeed the half-turn response on the ramp has derivative $(\pi K/2)\cos(\pi K(s-a))$. Average the cap tail $(1-\sin(2s))/2$ against this symmetric derivative to obtain $p$. For the full turn integrate $\cos^2(\pi K(s-a))\cos(2s)$ over $|s-a|\le1/(2K)$. Check $|a|+1/(2K)\le r$ before use. A clipped pole needs the integral instead. For fixed $0<p<1$, $D_K(p)\sim\sqrt{p(1-p)}/K$ as $K\to\infty$. The small-$K$ limit follows directly by the diameter bound.

| Sensitivity limit | $p=.50$ | $p=.70$ |
|---:|---:|---:|
| 1 | .468171 | .420352 |
| 2 | .245943 | .224363 |
| 4 | .124490 | .113968 |
| 8 | .062436 | .057208 |

## Independent checks and failed variants

[The simulation](twoturns.py) solves the half-turn constraint with split Gauss–Legendre quadrature at 16 and 32 nodes. It checks a balanced closed form including small $K$, and separately propagates the two complex pointer components on 2,048 and 32,768 area midpoints. The fine discrepancies are below $4\times10^{-8}$. Normalizing four Gaussian components independently samples 131,072 Haar rays with seed 85021. The largest probability discrepancy for the ramps was .00139, smaller than the simulation check of .008. Sampling error is distinct from the deterministic grid error.

[Controls](twoturns-trials.csv) include a constant and $b+K(n_x+.4n_y n_z)/2.8$ on the unit Bloch vector $n$. Its ambient gradient before scaling has length at most 1.4 and the Bloch angle is twice the ray angle. Both pass the floor at their own half rates within sampling tolerance. The discontinuous step from the original selector and an independent random bit both evade it. Even if every realization of an extra seed has sensitivity zero, mixing them need not obey the bound. The ray must supply **all** variation of the fixed shift. No topology removes that requirement.

## One finite test

Preselect $K\le4$ and take 20,000 independent trials at each setting. With joint 99% coverage each rate has error at most $\sqrt{\log(400)/(40000)}<.01225$ by Hoeffding and a union bound. Allow a further .0075 absolute bias at each setting from independently checked preparation, phase scale, missing events and readout. With observed rates .70 and .02 the underlying $p$ lies inside $[.68,.72]$. The closed formula throughout that band exceeds .11, while the upper bound for $d$ is below .04. Reject the deterministic bounded-sensitivity model when the full upper bound falls below the smallest floor on the half-turn confidence interval. If phase-rate error is nonzero, controlling its effect requires a shift scale or moment bound beyond the ideal theorem. Calibrate $K$ from device dynamics or an independent uniform bound. A finite collection of observed slopes alone gives no upper certificate.

An ordinary random integer and a quantum state with the same diagonal probabilities agree on these tests. An analogue can program the shift from a measured continuous fraction. The calculation constrains the proposed way of generating that fraction. It neither creates a quantum of action nor explains an irreversible outcome.
