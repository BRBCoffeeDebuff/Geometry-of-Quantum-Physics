# 80E · The quarter that cannot leave

[Index](README.md) · [Prior work and test design](middlecap-protocol.md) · [Program](middlecap.py) · [Data](middlecap-data.csv) · [Layer program](middlecap-grid.csv) · [Direct paths](middlecap-trials.csv) · [Crowding control](middlecap-broken.csv) · [Risk](middlecap-risk.csv) · [Replay](README.md#replay)

**Halfway through a reset, the memory still has to fit on the sphere.** Suppose the first and second settings both split evenly. Give each state at most 60° of travel, with half of that allowance before the middle and half after it. Look at every state now more than 30° north of the equator. It had to start in the north, and it has to end in the north. That region is a quarter of the sphere. Allow any less motion and it is bigger than a quarter. Independent inputs would give exactly a quarter for AA.

Why was [the previous answer](angularbudget.md) just 30°? It checked the two ends of the trip. In the shortest swap we tried, almost half the wave states crowd into a region that should hold a quarter. A closed Hamiltonian motion cannot do that.

![Balanced AA minima with unrestricted and incompressible intermediate motion and a rigid turn. An interval exchange crowds the middle of the sphere.](middlecap.png)

## Three statements about speed

* **Uniform ends only.** A worst displacement of 30° suffices in the balanced example with a discontinuous exchange.
* **Uniform at all times.** At least 60° of integrated angular speed is required. This bound is sharp if two populations may stream past one another at a single point. A smooth flow must obey the same lower bound. Its attainability is a separate question.
* **One linear two-mode wave.** Its sphere rotates rigidly. A 90° turn achieves independence and is necessary.

The unit sphere represents normalized states with an unobservable common phase. The speed integral is in radians. If speed is bounded by $\Omega$ in radians per second, the middle result requires a delay at least $\pi/(3\Omega)$ seconds. The light propagation time between two places does not follow from this state angle.

## General lower bound with a middle time

Let $P(x)=(1-\cos(\operatorname{clip}(x,0,\pi)))/2$ and $a=P^{-1}$ on $[0,1]$ with values in $[0,\pi]$. Write $\alpha=a(q),\ \beta=a(p)$ for the first and last cap angles. Parameterize elapsed time by accumulated maximum speed $u\in[0,L]$, so colatitude can change by at most $|u-v|$ over any interval. Require uniform area at every time. No differentiable velocity field is needed for this bound.

At budget $u$ any point with colatitude less than both $\alpha-u$ and $\beta-(L-u)$ belongs to AA. Its area is guaranteed by intermediate uniformity. Balance the two radii at $u=(L+\alpha-\beta)/2$ when possible. If $L<|\alpha-\beta|$, the smaller endpoint cap is entirely protected, using one endpoint for the comparison. Repeat from the south for BB and use $\Pr(AA)=q+p-1+\Pr(BB)$. Together these yield

$$
 \boxed{\Pr(AA)\ \ge\ B(\alpha,\beta,L)=
 \min\left(q,p,\max\left\{P\left(\frac{\alpha+\beta-L}{2}\right),
 q+p-P\left(\frac{\alpha+\beta+L}{2}\right)\right\}\right).}
$$

For nonconstant labels the necessary budget for independence is

$$
 L\ \ge\ \max\{\alpha+\beta-2a(qp),\
              2a(q+p-qp)-\alpha-\beta\}.
$$

If a split is constant no motion is needed. For balanced inputs $B=(1-\sin(L/2))/2$ up to $L=\pi$. The earlier inequality used just endpoint margins. The strengthened one uses the same speed premise plus uniformity at the chosen intermediate slice. A known shortfall of at most $\delta$ in that slice's cap mass weakens the corresponding overlap guarantee by at most $\delta$.

**Check by flux.** At a fixed latitude of colatitude $x$, the area per radian is $w(x)=\sin(x)/2$. For a smooth incompressible motion there is zero net volume flux through the ring. At unit speed at most half the total capacity $w(x)$ can go out while the same amount goes in. At the equator this gives $\Pr(AA)\ge 1/2-L/4$ for balanced gates. It only requires one radian for independence. The middle cap bound is stronger, since the available circumference shrinks away from the equator.

## Sharpness for generalized paths

This proof permits distinct velocities for two colors present at one point. It makes clear what is relaxed. Paint the first A region blue. For each $u$ prescribe the blue mass within angle $x$ by $F(x,u)=B(\alpha,x,u)$ and the other color by $G=P(x)-F(x,u)$. They start at the correct cap and complement. The two functions sum to the uniform cumulative area. We show they can be realized by speed-limited paths.

Outside $u>|x-\alpha|$ the blue mass is $\min(q,P(x))$. Inside that moving region the first term of the maximum applies if $\alpha+x\le\pi$, the second if $\alpha+x\ge\pi$. Indeed, before clipping, the difference between the first and second terms is

$$
 \cos((\alpha+x)/2)\left[\cos((\alpha-x)/2)-\cos(u/2)\right].
$$

When $\alpha+x\le\pi$ the first radius clips to zero first, and the second term is then nonpositive. When $\alpha+x\ge\pi$ the complementary argument applies. It suffices to consider $0\le u\le\pi$ and hold the terminal state thereafter.

In the first region let $v=(\alpha+x-u)/2$ before clipping. Then $0\le v\le\min(x,\pi-x)$ and $F_x=-F_u=w(v)/2\le w(x)/2$. Consequently $G_x=w(x)-F_x\ge |G_u|$. Reflection from the south proves the same inequalities in the other region. In constant or clipped pieces they follow directly. The continuous piecewise smooth functions satisfy

$$
 F_x\ge |F_u|,\qquad G_x\ge |G_u|
$$

almost everywhere. Their endpoint totals are $q$ and $1-q$. Along lines of slope one in either direction, these inequalities imply $F(x-h,u)\le F(x,u+h)\le F(x+h,u)$ and likewise for $G$, extending the CDFs constantly outside the sphere. This follows by integrating on each smooth piece and using continuity on shared boundaries. The generalized inverses at fixed interior ranks thus move by at most $h$ in colatitude.

Use the original uniform area rank in each color, unnormalized within that color, at all times in the corresponding inverse CDF. Keep each longitude fixed and initially uniform. This yields continuous paths of speed at most one with exactly the specified masses and uniform total area at every slice. In particular **one relaxed motion attains the lower curve at every last angle simultaneously** for fixed $\alpha,u$. This last statement is about minimal overlaps. It does not claim simultaneous independent answers for different final settings at their individual optimum times. For a single specified pair the product is attained at the stated minimum budget. The path construction can lose invertibility and cannot be presumed to be a smooth detector mechanism.

## Independent numerical and experimental checks

Run `python3 -B LocalExchange/middlecap.py` in the [replay environment](README.md#replay). A linear program sends the two initial colors separately through time layers. At each step they can stay or move one angular bin. Every bin must have its uniform spherical mass at every layer. There is no formula for a preferred stream in the program's objective, just the final blue mass in the requested cap. For six mesh-aligned designs at 24, 48 and 96 angular bins the answers agreed with the continuum bound to $3\cdot10^{-16}$. This reflects alignment of the tested cones. It is no error guarantee for arbitrary settings.

The separate inverse-CDF sampler used 125,000 points, seed 80005. Maximum intermediate radial CDF error was .00272, joint error .00131 or less and sampled step speeds at most 1.00000000002. The paths share ranks across time. The deliberately broken shortest swap put .482632 of the samples in the central quarter of area halfway through. Its endpoints alone pass the uniformity check.

For the [same two-launch apparatus and count conventions](angularbudget.md), take $L\le .75$ radians in the balanced case. The bound is .316864 versus .25 for two independent quantum inputs or fresh ranks. Require a certified Hamiltonian area law throughout the interval or independent intermediate distribution checks, a fixed axis, a verified speed integral and a total AA error at most .01. Include every launched pair. At 5,000 independent identically prepared pairs reject the calibrated memory for 1,399 or fewer AA pairs. The binomial false rejection bound is .0000154. The missed rejection probability under the adverse independent rate .26 is .000724 or less. These are conditional design risks, not observed rates. This is a separate proposed design from 80D. If both are run the union of their false rejection risks is below .000024 before calibration uncertainty.

**Decision.** An intermediate state-space constraint gives a stronger time comparison. The next issue is whether the two streams can be replaced by one smooth reversible field at the same limiting cost.
