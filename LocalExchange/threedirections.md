# 70P · Three directions can constrain a whole sky

[Index](README.md) · [Prior work and test design](threedirections-protocol.md) · [Program](threedirections.py) · [Data](threedirections-data.csv) · [Angles](threedirections-angles.csv) · [Opposite directions](threedirections-opposite.csv) · [Grid](threedirections-grid.csv) · [Mixtures](threedirections-random.csv) · [Trials](threedirections-trials.csv) · [Replay](README.md#replay)

**A wave could hide a slow direction between the directions we test.** In this model there is a way to rule that out. Give the whole wave a verified spherical speed limit, then check three independent directions at the same quarter period. If all three hit the limit exactly, every direction does.

One trap matters. A diagonal can be faster than all three axes. Checking front speeds only along those axes cannot justify a spherical upper bound. That bound must come from separate information.

![An almost flat measurement arrangement loses sensitivity. An ellipsoidal wave can have unit speed along both axes but greater speed on a diagonal](threedirections.png)

## Combining directions without assuming a round response

Use [70O](onequarter.md) in d spatial dimensions with a normalized nonnegative frequency measure at every wave vector. Require $C_t(0)=1$ and the inverse spatial transform of the real $C_t$ to be supported in the ball of radius $ct$ for $t>0$. Allow $C_t(k)\ne C_t(-k)$, as for complex fields. Assume no rotational symmetry. For directions $u_i$ of unit norm, probabilities $w_i>0$ summing to one, wave number $r>0$ and time $T=\pi/(2cr)$ define
$$
 W=\sum_i w_i u_i u_i^T,\qquad e=\sum_i w_i C_T(r u_i),\qquad \lambda=\lambda_{\min}(W).
$$
If the directions span, $\lambda>0$. For every nonzero wave vector k,
$$
 E_{\nu_k}\left(\frac{\omega}{c|k|}-1\right)^2
 \le \frac{3\,\lceil r/|k|\rceil^2}{(1-\pi/4)(1-1/\pi^2)}
 \frac{e}{\lambda}.
$$
With equal opposite responses replace 3 by $4/3$. Thus e zero fixes the entire visible frequency magnitude, even without assuming isotropy. A spherical upper speed is a restriction on possible support, much weaker than saying every direction attains it.

### The proof

The spatial Hessian at zero defines a real symmetric matrix
$$
 H_t=I+\nabla^2 C_t(0)/(ct)^2.
$$
On any line the gradient term vanishes because zero is a maximum. In the [interpolation formula](fullspeed-protocol.md) for $f(z)=C_t(\pi z u/(ct))$, keep the negative and positive integers separate since f can be asymmetric. With $d_n=1-(-1)^n f(n)$ we have
$$
 f(z)-\cos(\pi z)=\frac{z\sin(\pi z)}{\pi}
 \sum_{n\ne0}\frac{d_n}{n(n-z)},\qquad
 u^TH_tu=\frac{2}{\pi^2}\sum_{n\ne0}\frac{d_n}{n^2}.
$$
Hence $H_t$ is positive semidefinite. At $z=1/2$ the ratio of coefficients is $(\pi/4)n/(n-1/2)$ between $\pi/6$ and $\pi/2$. At $|z|<1$ the difference remains nonnegative, so the moment bound and time comparison from 70O apply along each oriented direction. In particular
$$
 e\ge(\pi/6)\operatorname{tr}(WH_T)
 \ge(\pi/6)\lambda\operatorname{tr} H_T
 \ge(\pi/6)\lambda u^T H_T u .
$$
Use the time comparison on this last direction and the upper quarter-period ratio $\pi/2$, then the cosine minorant. This gives the stated factor 3. For even response use the two sharper ratios in 70O. Since W has trace one, its smallest eigenvalue cannot exceed $1/d$. Orthogonal axes with equal weights and any weighted tight frame attain this optimum for the displayed bound. [Frame optimality](threedirections-protocol.md) is classical.

## What the tests miss

* **A missing direction.** For $u_i$ confined to a proper subspace choose a perpendicular unit vector n. Let $\omega^2=c^2 k^T(I-.75nn^T)k$. This is the standard wave equation after a linear change of spatial coordinates, with an ellipsoidal cone contained in the given ball. Every probe passes but speed along n is halved. Thus spanning is necessary for a universal inference. In three dimensions as the third direction rises by angle a above two orthogonal axes in a plane, the smallest eigenvalue with equal weights is $(1-\cos a)/3$ for $0\le a\le\pi/2$.
* **Wrong cone.** In units c one add off-diagonal entries .5 in positions 12 and 21 of the identity instead. Every axial wave speed is one, but along $(1,1,0)/\sqrt2$ it is $\sqrt{1.5}$. The global support hypothesis fails.
* **Opposite responses.** A complex two-component wave has positive squared frequency matrix with rows $(|k|^2,k_z)$ and $(k_z,4+k_z+.5|k|^2)$. The second diagonal is at least 3.5, so the determinant is nonnegative. First derivatives and constants leave the principal speed upper bound one by the same energy estimate as [70N](fullspeed.md). Launch and project onto the first component. At the two opposite axial unit wave vectors and time $\pi/2$ the real cosine responses are .132856 and .158137. The nonsymmetric formula bounds both with the same directional curvature.

## Measurement and checks

Select one of the three axes uniformly each trial. The ideal mean bright probability $(1+e)/2$ is .5 for the straight wave and .617851 for the half-speed third axis. At gain .8 and absolute bias .005, reject the straight wave at 2,200 or more bright events in 5,000 launches retaining all misses. The [registered pooled test](threedirections-protocol.md) gives false alarm at most $2.77\times10^{-7}$ and miss at most $1.33\times10^{-12}$ for these alternatives. Calibrate phase, alignment, wave number, angular acceptance, gain and losses independently. A finite sample cannot establish global speed support. Apply the error theorem only with a justified cone and upper confidence limit for e.

[Program](threedirections.py), seed 70016, checks 700 randomly oriented mixtures with held-out directions, three frame designs, near coplanarity and the asymmetric model by two matrix methods. The finite interpolation tail is bounded by $2/[\pi N(1-.5/N)]$ after both signs through N. Refining from 24 to 6,144 sky points resolves the broken diagonal speed. Algebra checks pass $10^{-9}$, and direct pooled sampling at two sizes passes five standard errors. Standard coherent and quantum projections give the same probabilities. These tests concern scalar contacts, not yet the transverse polarization of electromagnetic fields.
