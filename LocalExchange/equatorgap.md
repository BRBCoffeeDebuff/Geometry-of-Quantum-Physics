# 80G · A finite stretch requires extra time

[Index](README.md) · [Prior work and test design](equatorgap-protocol.md) · [Program](equatorgap.py) · [Data](equatorgap-data.csv) · [Samples](equatorgap-trials.csv) · [Witnesses](equatorgap-witness.csv) · [Stretch](equatorgap-stretch.csv) · [Risk](equatorgap-risk.csv) · [Replay](README.md#replay)

**A limit on how much the wave can stretch makes the 60° bound stricter. The improvement we can guarantee is small.** Imagine that each half of the motion can at most double distances between nearby points. At a total budget of 60°, this argument guarantees about 321 extra AA pairs per million above the independent rate. Testing that guarantee with a little room for errors would take hundreds of millions of pairs.

Why any improvement? An equator that still divides the sphere equally has to meet the original equator somewhere. Near a crossing it cannot suddenly reach far north or south if stretching is limited. Put two marks at the same longitude a little inside the protected caps, one on either side of the equator. With the distance and stretch limits, at least one of them must retain the same label at both ends. This adds area to the guaranteed agreement.

![Two belts of mirrored points just inside latitude 30 degrees, and the rapid decline of the guaranteed excess with stretch.](equatorgap.png)

## A quantitative version of the obstruction

Use the balanced memory of [80E](middlecap.md), with uniform area at the two readings and the middle. Let $F$ transport the first sphere to the middle and $G$ transport the last sphere **backwards** to the middle. Assume area-preserving homeomorphisms with pointwise angular displacement at most $l$ each, $0<l<\pi/2$, and spherical Lipschitz constants at most $K\ge1$. Each map may have its own dynamics. For a smooth incompressible velocity with strain norm at most $b(t)$ one sufficient certificate is $K\le\exp(\int b\,dt)$ on each half by the differential equation for lengths, with both time directions covered.

Write $r=\Pr(AA)=\Pr(BB)$, where equality follows from balanced margins. The protected polar caps from 80E have area $(1-\sin l)/2$ each. In addition define

$$
 R(t)=\arccos(\cos l/\cos t),\qquad
 g(l,K)=\frac1{4\pi}\int_0^l [t/K-R(t)]_+\cos t\,dt.
$$

Then

$$
 \boxed{r\ge(1-\sin l)/2+g(l,K).}
$$

**Step 1.** Let $E$ be the equator. The equal-area curve $F(E)$ must meet $E$. Otherwise it lies strictly within one hemisphere and one complementary disc has less than half the area. Pick an equatorial point $e_0$ with $F(e_0)\in E$. The location need never be measured.

**Step 2.** Take a middle point $s$ at positive latitude $t\le l$ and longitude $\phi$, with $e_\phi$ the point on the equator at that longitude. If $s$ is not AA, then for at least one of the two maps $J=F,G$ the preimage $y=J^{-1}s$ is in the southern half. With $n$ the north pole,

$$
 \cos l\le s\cdot y
 =\cos t\, e_\phi\cdot y+\sin t\,n\cdot y
 \le \cos t\,e_\phi\cdot y.
$$

Thus $y$ is within $R(t)$ of $e_\phi$, and $J(e_\phi)$ is within $KR(t)$ of $s$. Its latitude is at least $t-KR(t)$. By reflection, if the mark at latitude $-t$ is not BB, one of $F(e_\phi),G(e_\phi)$ must have latitude at most $-t+KR(t)$.

**Step 3.** For $|\phi-\phi_0|<t/K-R(t)$, using the smaller longitude distance in radians, $F(e_\phi)$ has absolute latitude strictly below $t-KR(t)$. It can supply neither extreme. The single point $G(e_\phi)$ cannot supply both. Therefore either the upper mark is AA or the lower mark is BB, or both. Ties are null. Integrating the extra longitude width $2[t/K-R(t)]_+$ against $\cos t\,dt/(4\pi)$ adds to AA plus BB. Dividing by two gives the bound. For finite $K$ the integrand is positive near $t=l$. This proof also excludes exact attainment by area-preserving maps with finite stretch, without differentiating the two boundaries.

The right side decreases with $l$. Increasing $l$ raises $R(t)$ at every old latitude and the added strip in the integral contributes at most $l\cos l/(4\pi K)$ per radian, smaller than the loss $\cos l/2$ in the polar cap. Thus the crossing of .25 gives a necessary time budget, not an optimal time. At $K=2$ this is about 60.085°. The shortfall of this estimate is visible at $K=1$. A bijective area-preserving nonexpanding map must preserve distances. Indeed the nonnegative loss of distance between two uniform points has expectation zero, hence vanishes everywhere by continuity. The rigid case therefore actually needs 90°.

## Why use another test?

For $l=\pi/6$, $K=2$, $g=.0003211555$. The registered rule rejects this restricted memory for an observed AA fraction below .25016058, using 285,387,348 independently initialized pairs and the unfiltered [80D count convention](angularbudget.md). Use the full numerical threshold in [the design](equatorgap-risk.csv). Total bias may be at most .00006423 in AA, including speed, stretch, axis, marginal and detector uncertainty. Hoeffding's bound $\exp(-2N(.3g)^2)$ gives at most .005 on each adverse side conditional on calibration. A fresh independent quantum input or classical rank gives .25. Simulated points do not count toward that sample size. This design is an alternative to the earlier tests, with no search over experimental outcomes.

It is easy to underestimate how fine the motion in [80F](smoothturn.md) becomes. At a zero of the imposed ripple its equator image has length derivative $\sqrt{1+(2Dn/e)^2}$ in unit sphere distance, a lower bound on the required stretch. It exceeds 537 million for the last construction. Its approach to 60° cannot establish attainability at fixed $K$.

## Numerical checks

Run `python3 -B LocalExchange/equatorgap.py` in the [replay environment](README.md#replay), seed 80007. The integrand is evaluated using a stable half-angle identity for $R$, with a change of variable at the rim. Midpoint meshes at 128 and 4,096 cells agree with adaptive quadrature within $6.1\cdot10^{-8}$ at all reported stretch limits.

As a held-out test rotate around the horizontal axis by $l x$ on one side and $-l x$ on the other, where $x$ is the sphere's horizontal component along that axis. At fixed $x$ this is an angular translation, preserving area. In an orthonormal frame its derivative is a shear of magnitude at most $l(1-x^2)$, so $K=(\sqrt{4+l^2}+l)/2$ suffices. The AA rate is $.5-l/(2\pi)$ by averaging the angular separation $2l|x|$ at uniform $x$. For opposite rigid turns by $l$ it is $.5-l/\pi$. The 220,000 shared samples had worst joint error .00161. All tested mirrored pairs passed on the deterministic mesh.

**Decision.** A positive correction, but a poor way to spend a measurement budget. Its main use is proving that increasingly fine control is unavoidable near the limit. A more direct measurable restriction may be the rate at which the field can carry area across the equator.
