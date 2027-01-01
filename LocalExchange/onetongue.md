# 80B · Analytic edges and finite accuracy

[Index](README.md) · [Prior work and test design](onetongue-protocol.md) · [Program](onetongue.py) · [Data](onetongue-data.csv) · [Integration checks](onetongue-control.csv) · [Direct samples](onetongue-trials.csv) · [Replay](README.md#replay)

**An exact mathematical difference can be too small to test.** In [80A](latitude.md) we painted a strip exactly one quarter of a turn wide and changed its shape near the poles. That worked because a smooth curve can follow a prescribed path for a while and then peel away. A real analytic curve, locally given by convergent power series, cannot do that.

If each horizontal circle meets the edge just twice, a constant width would make one edge a rotated copy of the other. Analyticity forces that rotation to carry the entire boundary onto itself. It would exchange painted and bare regions. That is possible only if both have the same area.

Even so, analytic resets can come arbitrarily close to all the measured probabilities. The distinction between exact equality and finite resolution is crucial here.

![Analytic rounded strips approach a quarter width. The biggest gap on the sampled settings falls as the tips sharpen.](onetongue.png)

## Assumptions and exact exclusion

Use the [two-launch protocol](latitude-protocol.md). The first A occupies a cap of normalized area $0<q<1$. The fixed reset before the next setting is an area-preserving real analytic diffeomorphism $F$ of the ray sphere. Its image of that cap is $D$. On a nonempty open band of area coordinates $t=(1-s_z)/2$ suppose the boundary meets each latitude transversely exactly twice. A single transverse double crossing at an interior setting with no other intersections is enough locally by compactness. Longitude is in turns. The observed second A is $t\le p$.

Suppose $\Pr(AA)=qp$ throughout that band. In equal-area coordinates this overlap is the integral from 0 to $p$ of the length fraction of longitude painted. Transversality makes that fraction continuous on the band. Differentiation gives length $q$ on every latitude there. Starting at the entry point and moving in the positive longitude direction by $q$ turns reaches the exit point.

Let $R_q$ denote this fixed rotation. Write $\gamma$ for the analytic parametrization of the whole boundary obtained by applying $F$ to the original circle. The global analytic function $g(s)=(F^{-1}s)_z-(1-2q)$ cuts out $D=\{g\ge0\}$. Along the entry arc,

$$
 g(R_q\gamma(\theta))=0.
$$

The one-variable identity theorem extends this equality around the entire connected parameter circle. Hence the rotated boundary lies in the old one, and it coincides with it since the rotated embedded circle is both open and closed there. The rotation permutes the two components of the complement. At the entry point, a small positive longitude step goes inside. At its image, the same step goes outside. Thus the components are exchanged. Rotation preserves area, forcing $q=1-q$.

A vertical hemisphere realizes $q=1/2$ at every setting. Multiple disjoint longitude arcs would give only a constraint on their **sum**. This proof deliberately leaves that case open. The argument concerns an interval, not a finite list of settings.

## No positive error floor for the analytic models

Fix $0<\epsilon<1/2$ and any desired joint probability error $\eta>0$. Start with the smooth Hamiltonian construction of 80A for the slightly larger band $[\epsilon/2,1-\epsilon/2]$. Its boundary is transverse with exactly two crossings over the smaller compact band. The following steps approximate the dynamics itself.

1. Extend the smooth time-dependent Hamiltonian to a neighborhood of the sphere by radial projection with a cutoff away from the origin. Extend in time using the flat ends of the joined stages. On a containing space-time box, approximate it together with its first two spatial derivatives uniformly by polynomials. This follows from [Fellhauer, Theorem 6.7](https://arxiv.org/pdf/1609.01940#page=14) on the rescaled box, applied to finitely many derivative indices.
2. Restrict those polynomials to the sphere. The Hamiltonian vector fields converge uniformly in space and time together with their first spatial derivatives. On this compact space their time-one maps converge in $C^1$. Indeed the position difference is bounded by Grönwall's inequality using a common Lipschitz bound. The derivative matrices solve the variational equations with coefficients converging uniformly along those trajectories, so the same estimate gives derivative convergence. Each approximant has analytic dependence on initial data by the analytic ODE theorem and preserves area by Hamiltonian evolution.
3. The two crossing arcs stay transverse on the smaller band because their height derivatives along the boundary are bounded away from zero there and in a slightly larger band. The rest of the compact curve, after taking out those enlarged arcs, has a positive height margin. Consequently sufficiently close $C^1$ maps retain exactly the two crossings.
4. Couple the two maps on identical initial points. If terminal heights in area units differ everywhere by at most $\eta/2$, their second choices can differ only for smooth terminal heights within $\eta/2$ of $p$. Those heights are uniform. The probability of this event is at most $\eta$ simultaneously as a bound for each $p$. This bounds the AA error uniformly on the whole promised interval.

**Statistical consequence.** For a pair of binary readings with these fixed marginals, changing the AA rate by $d$ changes the four probabilities by $(d,-d,-d,d)$, so total variation is $2|d|$. For $N$ independently reinitialized pairs the distance is at most $2N\eta$ by coupling. The bound also holds when a new pair's setting is chosen from earlier pairs by the same policy in each model, with the within-pair setting independent of the private state and first output. Any rejection probability differs by at most this much. For any finite $N$ the approximation can be chosen arbitrarily close. There is no uniform sample size separating this class from independent ideal quantum inputs by two-label data alone. This does not require any particular detector noise. A common stochastic readout can only decrease total variation.

## Shape examples and controls

The left panel shows illustrative analytic **curves**, distinct from the polynomial flow approximation proved above. In the unrolled $(t,f)$ chart use the analytic closed regular curve

$$
 t=.5+A\cos\theta,\qquad f=\tfrac{w}{2}\tanh(k\sin\theta),\qquad
 A=.5-k^{-2}.
$$

Choose $w$ by integrating the width with $w=1$ and dividing $q$ by that area. This fixes the total exactly. In the displayed cases $w<1$, the curve avoids the seam and the tips are outside the tested band. On 97 settings from .02 to .98 at $q=.25$, the largest integrated AA error falls from .004481 at $k=8$ to .0000177 at $k=128$. These are grid values. The proof of uniform approximation does not extrapolate from them.

Run `python3 -B LocalExchange/onetongue.py` in the [replay environment](README.md#replay), seed 80002. Angle quadrature and direct latitude integration at 40,000 and 160,000 intervals agreed to within $5.36\cdot10^{-7}$ in joint probability. Direct area sampling used 300,000 uniform sphere points shared across settings and shapes. Its largest joint discrepancy was .002062 or less, much larger than the smallest curve errors. The adaptive integral resolves what those samples cannot. The same trend held for $q=.37$. A balanced hemisphere and the smooth compensated patch agree to numerical precision. An uncompensated rotated round patch of area .25 has grid error .02193.

**Decision.** Analyticity with two crossings gives exact rigidity. Without an independent bound on complexity or dynamics this change supplies no measurable separation at finite precision. The usual product rule is still the shortest calculation. A physical explanation of the threshold, memory, recorded amount and repeatable preparation remains missing.
