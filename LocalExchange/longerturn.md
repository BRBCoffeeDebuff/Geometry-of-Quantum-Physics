# 75K · How far beyond the shortest path?

[Index](README.md) · [Prior work and test design](longerturn-protocol.md) · [Program](longerturn.py) · [Data](longerturn-data.csv) · [Irregular paths](longerturn-checks.csv) · [Costs](longerturn-comparison.csv) · [Trials](longerturn-trials.csv) · [Replay](README.md#replay)

The [two-angle test](freeazimuth.md) gave a score of 1.126 where every shortest path scores at most one. How large a detour did that require? Surprisingly little. The smallest extra ray length consistent with **the score alone** is **0.01753 radians**, about 1.12% of the pole-to-pole distance.

| Route giving the same sum | Extra ray length |
|---|---:|
| The earlier 60-degree phase change at a fixed latitude | 0.34034 |
| Change phase only on the equator and read at both ends of that change | 0.07431 |
| Best route permitted by the two readings | 0.01753 |

![The best score at a given extra ray length and the large cost of restricting the middle turn to the equator](longerturn.png)

The best route makes the middle part of the journey do two things at once. It moves toward the other pole while changing relative phase. It connects three shortest arcs. The individual full transverse vectors need not agree with those of the earlier demonstration. The sum and, here by symmetry, the two measured projections do agree.

## What the distance buys

Keep the same initial north and final south poles on the unit Bloch sphere. A ray has half the angular length on that sphere. At two ordered stops measure the signed mean along equatorial unit axes $u_1,u_2$ separated by $120^\circ$. On a single prescribed path through sphere points $a,b$ write $S=u_1\cdot a+u_2\cdot b$. The experimental score averages over independent launches interrupted once each, with the same path distribution. Write $e$ for the excess ray length above $\pi/2$.

For $0\le e\le\pi/3$ define

$$
 B(e)=\max_{e\le s\le\pi/2}
 \left[\cos s+\sqrt{3\sin e\,\sin(2s-e)}\right].
$$

Set $B(e)=2$ thereafter. **The sharp maximum score for a mean excess budget $E$ is $B(E)$.** This is also the maximum with the same cap on every path. It assumes no cost for changing the generator at a stop and no bound on its speed. The derivation follows below.

With pure Schrödinger evolution the projected velocity is $(H-\langle H\rangle)|\psi\rangle/(i\hbar)$. Its norm gives the [Anandan–Aharonov relation](longerturn-protocol.md) in this convention,

$$
 \ell=\int \Delta_\psi H(t)\,dt/\hbar .
$$

Thus the example forces at least $1.58833\,\hbar$ of mean integrated energy **uncertainty** to the displayed precision, compared with $\pi\hbar/2$ for shortest travel. It does not say that the detector gained this amount. Constant offsets to $H$ change the mean energy and leave the result invariant. The unit $\hbar$ entered with the evolution law. A classical pair of normalized complex amplitudes with the same relative phases gives the same distance test without assigning any absolute energy.

## Proof of the sharp curve

Replace each of the three subpaths by a shortest segment without changing the readings. If the first polar angle exceeds the second, reflect both points across the equator. This preserves transverse projections and middle distance and lowers the total length. We can bound the score with polar angles $m-t,m+t$, where $0\le t\le\pi/2$ and $t\le m\le\pi-t$.

Let $\delta\in[0,\pi]$ be the smaller azimuth gap, let $r_1,r_2$ be the sines of the polar angles, and put

$$
 q=\sin^2 t,\quad c=\cos t,\quad
 x=\sqrt{r_1r_2}\sin(\delta/2),\quad y=\sqrt{r_1r_2}\cos(\delta/2).
$$

Then $x^2+y^2=\sin^2m-q\le c^2$. If the middle distance on the sphere is $2s$, its half-angle formula gives $\sin^2s=q+x^2$. The **reduced** extra ray length is $e=s-t$ since the first and last segments together have sphere length $\pi-2t$. In particular

$$
 x^2=\sin e\,\sin(2s-e).
$$

For fixed radii and gap, choose the sense of the azimuth change and a common rotation to maximize the score. Its squared maximum is

$$
 r_1^2+r_2^2+2r_1r_2\cos(2\pi/3-\delta)
 =4q(c^2-x^2-y^2)+(y+\sqrt3 x)^2 .
$$

This follows by adding two planar vectors after subtracting their analyzer directions. Pole cases follow by continuity.

**Symmetric branch.** At fixed $x,t$ the maximum over $0\le y\le\sqrt{c^2-x^2}$ is at the upper endpoint or at an interior stationary maximum. For the upper endpoint $m=\pi/2$, giving $y=\cos s$ and exactly the function inside $B$. Conversely every allowed $e,s$ is achieved with $t=s-e$, polar angles $\pi/2\mp t$ and azimuths $\mp\arg(\cos s+i x)$ about the analyzer bisector. This gives both projections equal. Join the four points by shortest great-circle segments.

**Concavity.** On $0\le e\le \pi/3,\ e\le s\le\pi/2$ both sine arguments lie in $[0,\pi]$. Their sines are nonnegative concave functions. The geometric mean is concave and increasing in each entry. Adding $\cos s$ preserves joint concavity. Taking the maximum over those fibers of a convex domain gives a concave function of $e$ by mixing optimizers. Its values at $0,\pi/3$ are 1 and 2. Since no score exceeds 2, it is nondecreasing and its constant extension is concave.

**Check asymmetric latitudes.** This step is needed because the squared score above need not increase in $y$. An interior maximizing vertex requires $u=4q-1>0$ and $y=\sqrt3 x/u$, with
$$
 x^2\le\frac{(3-u)u^2}{4(3+u^2)}.
$$
The same estimates cover the lower endpoint $y=0$ when $x=0$ and the quadratic opens down. For $u\le0$ the quadratic is nondecreasing. The vertex value is
$$
 S_{\rm vertex}^2=A(1+4x^2/u),\qquad A=(1+u)(3-u)/4 .
$$
Two simple upper bounds suffice,
$$
 S_{\rm vertex}^2\le \min\left(\frac32,\ 1+\frac{20}3 x^2\right).
$$
For the first insert the cap on $x^2$. The remaining inequality is $(1+u)^2(3-u)\le2(3+u^2)$ with difference $(u-1)^2(u+3)$. For the second, $A\le1$ and $4A/u=3/u+2-u\le20/3$ for $u\ge3/5$. Below $3/5$, when the coefficient of $x^2$ in the difference is positive, insert its cap again. The required inequality reduces to
$$
 3-15u+21u^2-(11/3)u^3\ge0.
$$
It follows by bounding this from below by $3-15u+(94/5)u^2$, whose discriminant is negative.

Since $x^2\le e$, this branch scores at most $\min(\sqrt{3/2},1+10e/3)$. The symmetric branch already exceeds $5/4$ at $e=3/40$ by taking $s=2/5$ (use $\cos(.4)\ge.92$, $\sin(.075)>.074$, $\sin(.725)>.66$). Its concavity from zero and monotonicity afterward dominate the vertex bound everywhere. This proves the global maximum, without assuming symmetric stops. Jensen's inequality gives the ensemble assertion. A single symmetric path attains it.

**Near the minimum.** The excess score starts as $\tfrac32(3e/2)^{2/3}+o(e^{2/3})$. Indeed the bounds $\cos s\le1-2s^2/\pi^2$ and $\sin(2s-e)\le2s$ force a maximizer with score at least one into $s=O(e^{1/3})$. Substituting $s=v e^{1/3}$ gives the uniformly limiting scaled gain $-v^2/2+\sqrt{6v}$ on bounded feasible $v$, maximized at $v=(3/2)^{1/3}$. A linear sensitivity estimate at zero would fail.

## Independent attempts to break it

The program propagates each segment with the exponential of a constant two-level generator about the cross-product axis. Its integrated uncertainty and endpoint score agree with the construction within $10^{-8}$. An independent four-variable constrained search over both intermediate sphere directions used 20 random starts at each interior length. The best values agreed within $10^{-5}$. Single starts are unreliable. At the target length ten of the twenty runs missed the best value by more than $10^{-5}$. The table retains the worst answers, convergence failures and suboptimal counts. Another 120 mixtures of irregular paths satisfy the mean inequality. These checks are diagnostics alongside the proof.

For a hypothetical cap of .002 extra mean ray radians the maximum score is 1.030797 approximately. With $n=32768$ independent launches per setting, count all missing successes as zero, convert positive fractions to signs, and keep raw flags and times. Independently check endpoints, phases, source stability, stop precision and loss, with total probability bias .002 per analyzer. Reject that cap if the score exceeds $B(.002)+.008+\sqrt{4\log(1000)/n}=1.067835$ approximately. One-sided risk is at most .001. In 20,000 repetitions per case with seed 75011, the adverse boundary never rejected and the adverse target always rejected. A .003 excess at its optimal score never rejected either. The apparatus would lack power at that separation.

**Decision.** Two interference readings can set a sharp lower bound on mean distance under the specified metric. The bound concerns an ensemble of pure paths. Test its stability if the visible signal first becomes mixed or interacts with an inaccessible system.
