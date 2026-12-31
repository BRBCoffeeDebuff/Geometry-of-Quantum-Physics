# 60G · The first to finish can be behind early

[Index](README.md) · [Prior work and test design](race-protocol.md) · [Program](race.py) · [Data](race-data.csv) · [Controls](race-tests.csv) · [Replay](README.md#replay)

At two steps the device that finishes earliest also wins at every earlier stop. At **three** steps that reasoning fails. At two thirds of the shortest completion time, the fastest finisher has delivered 42.1875% of its launches past the threshold. Another device using exactly the same frequency range has delivered 44.4444%. By the finish of the first device the second has delivered only 64.76%.

![Complete curves and a close-up of the early advantage](race.png)

## Exact comparison

Use the [60E assumptions](fastest.md), with receipt levels $0,\Delta,\ldots,n\Delta$ and time $\theta=Wt/2$. Compare real symmetric tridiagonal generators in these time units. Both have zero diagonals and occupied spectra spanning $[-1,1]$. With $1\le j\le n$ their successive links are

- $\sqrt{j(n+1-j)}/n$ for the fastest complete crossing, by the rotation proof.
- $1/\sqrt 2$ on both outer edges and $1/2$ on the others for the alternative, $n\ge2$.

For the second chain take frequencies $x_k=\cos(k\pi/n)$, $0\le k\le n$, weights $1/(2n)$ at the ends and $1/n$ inside. In that measure the polynomials $1,\sqrt2 T_1,\ldots,\sqrt2 T_{n-1},T_n$ are orthonormal by the discrete cosine sum. Indeed the weighted mean of $\cos(mk\pi/n)$ vanishes for $1\le m<2n$ by pairing terms in the full $2n$-point circle. Multiplication by $x$ gives the displayed links by the cosine product rule. The last direction is $T_n(x_k)=(-1)^k$. These are actual step-limited contacts using the source embedding of [60B](reach.md).

At $n=3$ the top probabilities are therefore

$$
P_{\rm fast}=\sin^6(\theta/3),\qquad
P_{\rm alt}=(2\sin(\theta/2)-\sin\theta)^2/9.
$$

At $\theta=\pi$ the difference is $4/9-27/64=13/576>0$. At $\theta=3\pi/2$ it reverses. The comparison needs no fit or extrapolation.

For every $n\ge3$ the alternative wins at sufficiently short positive times. To have amplitude on the last site requires at least $n$ powers of the generator. The leading coefficient in magnitude is the product of the links divided by $n!$. It is $2^{1-n}/n!$ for the alternative versus $1/n^n$ for the fastest complete crossing. Their ratio equals one at two and increases by a factor $(1+1/n)^n/2>1$ thereafter. Squaring preserves the strict inequality near zero. This is a family of counterexamples to a single objective for speed.

## A replacement valid for any distance

Over all finite autonomous contacts with launch width **at most** $W$, and no binding budget through $n\Delta$, the sharp probability of receiving more than $(n-1)\Delta$ is

$$
\max \Pr_t(Q>(n-1)\Delta)
=\min_{\deg p<n}\ \max_{-1\le x\le1}|e^{-i\theta x}-p(x)|^2.
$$

The polynomial has complex coefficients. This is a physical use of the [known max–min approximation principle](race-protocol.md). The nearest-derivative argument in 60B proves the upper bound. For completeness, choose a minimizing polynomial $p_*$, which exists since the uniform norm bounds all coefficients in finite dimension. At its maximum-error points take the gradients of squared error with respect to the $2n$ real coefficients. Their convex hull contains zero. Otherwise a separating direction strictly decreases every active error, and by compactness also decreases the maximum for a small step. By the convex hull theorem of Carathéodory, weights on at most $2n+1$ active frequencies suffice to average those gradients to zero.

For that finite launch law, $p_*$ solves weighted least squares by convexity, with its mean squared residual equal to its largest squared residual. Realize the measure by its orthogonal polynomial chain with physical levels $j\Delta$. This gives equality by 60B. If only $n\Delta$ is available, clip **physical** levels at $n\Delta$ with degeneracy as in 60B. If fewer than $n+1$ distinct nodes suffice, the residual is zero by interpolation. This proof does not require the Chebyshev chain to be best at a nonzero time.

The alternative does optimize the leading amplitude. For $n\ge1$, the monic residual $2^{1-n}T_n$ has uniform norm $2^{1-n}$. A smaller monic residual would make their real difference change sign at least $n$ times despite degree below $n$. Complex coefficients cannot help since taking the real part preserves a monic leading term. Taylor expansion of the exponential with a uniform $O(\theta^{n+1})$ remainder and the triangle inequality for distance to a subspace now give the same leading constant as the chain for $n\ge2$. For one step use the elementary two-level rotation.

## Checks and test proposal

[Comparison data](race-tests.csv) cover two, three, four and six steps at 121 and 241 times. Explicit propagation and independent finite cosine sums agree within $1.2\,10^{-15}$. The three-step simulated maximum advantage changes from 2.8173 to 2.8182 percentage points with refinement. The analytic primary time remains fixed. Increasing the drive by 5% changes the alternative's primary probability to 0.51374, illustrating why a bandwidth mismatch invalidates the comparison.

Preselect two calibrated four-level contacts at $\theta=\pi$, counting all launches above $2\Delta$. Independently verify width, timing and detector response. With total differential bias bounded by 0.003, 120,000 independent launches per device and the midpoint $13/1152$, a difference larger than the midpoint rejects a nonpositive advantage. The one-sided false rejection risk is at most $\exp[-120000(13/1152-0.003)^2]<0.0003$ conditional on calibration. The same risk applies to falling below the midpoint for the ideal gap. Take misses in the adverse direction. An analogue measures the continuous intensity difference directly and needs differential precision better than 0.008 in fraction units after the stated bias. Standard quantum evolution is the short calculation for any specified device. The geometric formula instead optimizes **over** devices. It does not supply the physical objective or a detector record.
