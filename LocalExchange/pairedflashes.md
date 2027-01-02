# 91L · Turning while the light is on

[Index](README.md) · [Prior work and test design](pairedflashes-protocol.md) · [Program](pairedflashes.py) · [Data](pairedflashes-data.csv) · [Mesh](pairedflashes-mesh.csv) · [Reference weights](pairedflashes-weights.csv) · [Boundary](pairedflashes-boundary.csv) · [Rank](pairedflashes-rank.csv) · [Power](pairedflashes-power.csv) · [Replay](README.md#replay)

**Let the phase move while the light is on.** In the [four-signal comparison](phasebudget.md), a harmonic clock needed 2.40 cycles and four stationary sign patterns needed 2.10. Two cooperating controls take just 1.80 at the same brightness and speed. Every duration up to and including 1.65 is impossible. The exact minimum in the remaining interval is open.

![Two phases taking turns and bounds on four signals](pairedflashes.png)

Time is measured in cycles at the maximum allowed relative phase speed. Green shading marks the lit intervals. The triangle on the right is a separate finite-grid exclusion at 1.60. The stronger analytic exclusion at 1.65 follows below.

## Two cooperating controls

Use four phases $0,\alpha,\beta,\alpha+\beta$ in cycles. Illuminate at the allowed peak $1/.60$ in four .15-cycle flashes starting at $0,.50,1.15,1.65$. During the first .65 cycles advance $\alpha$ at speed one and hold $\beta$ fixed. From .65 to 1.15 advance $\beta$ by half a cycle and freeze $\alpha$. Repeat the first motion during the final .65 cycles.

Any pairwise speed is at most one. In each pair of flashes the $\alpha$ phases at corresponding points are opposite. Thus all phase factors involving a difference in $\alpha$ average to zero within each pair. Differences involving only $\beta$ cancel between pairs. These are all six orthogonality tests. Moving both controls simultaneously at full speed would give relative speed two for one pair.

More generally let $m=2g$, with a real Hadamard matrix of order $g$. Use its $g$ columns of signs as the outer program, each column held across a pair of flashes. Double each signal by optionally adding $\alpha$. Switch outer signs over a dark half-cycle with $\alpha$ fixed. For minimum on-time $A$ and $d=A/m\le.5$, each flash has width $d$ with pair starts separated internally by half a cycle. The total duration is
$$
 g(.5+d)+(g-1)/2=(m-1)/2+A/2.
$$
[Direct integration](pairedflashes-data.csv) includes 8 and 16 labels. Optimality has not been established.

## A positive penalty for finite brightness

Use [91K's notation](phasebudget.md). The normalized instantaneous vector $q(t)$ has $m$ equal-magnitude components. Orthogonal temporal signals require $B=\int q(s)q(s)^\dagger p(s)ds=I/m$. Every reference time $t$ then has return $q(t)^\dagger Bq(t)=1/m$. The speed limit gives
$$
 |\langle q(t),q(s)\rangle|^2\ge K(t-s),\qquad
 K(u)=\cos^2(\pi\min(|u|,1/2)).
$$
Suppose $m\ge3$, so $T\ge1$. Integrate reference times over $[r,T-r]$ with extra mass $1/4$ at each new endpoint, $0\le r\le1/4$. Within the shortened interval the reference integral of $K$ is at least $1/2$ by 91K. A light sample outside it by distance $x$ loses
$$
 \ell(x)=\int_0^x K(v)dv+(1-K(x))/4
 =x/2+\frac{\sin(2\pi x)}{4\pi}+\frac{\sin^2(\pi x)}4
$$
relative to $1/2$. The other endpoint is at least half a cycle away. Since $p\le1/A$, the normalized return obeys
$$
 {\cal R}_r\ge\frac{1/2-(2/A)\int_0^r \ell(x)dx}{T-2r+1/2}.
$$
For perfectly distinct signals this gives
$$
 T\ge (m-1)/2+2r-\frac{2m}{A}\int_0^r\ell(x)dx .
$$
The correction is positive for small enough $r$ because $\ell(0)=0$. Optimize by $\ell(r)=A/m$ or use $r=1/4$ if the solution is outside the interval. Also require $T\ge A$. At four labels and $A=.60$ the best shifted reference gives 1.627826 cycles.

## Why even 1.65 cannot work

This [exploratory proof](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/889f3de99b3803a99590324e7b53cfe777a56fa9) was prompted by a numerical near-equality. It does not rely on rounding. Set $d=.15$, $T=1.5+d$, $A=4d$, $c=T/2$. Suppose four orthogonal signals exist.

### First force the exposure windows

Write $G(t)=\int K(t-s)p(s)ds$. Necessarily $G(t)\le1/4$ for every $t$. Consider
$$
 E=\bigcup_{j=0}^3[j/2,j/2+d].
$$
For $p_*=\mathbf1_E/A$, $G_*(t)=1/4$ on $[d,1.5]$. For each $0\le v\le d$ the four translates $K(t-v-j/2)$ sum to one there. Two neighboring terms are squared sine and squared cosine.

Choose $\theta\in(0,\pi/2)$ and three reference times using
$$
 \tan\theta=\frac{2\cos(\pi d)}{1-\sin(\pi d)},\quad
 r=d/2+\theta/(2\pi),\quad \beta=\sin\theta,\quad
 t\in\{r,c,T-r\}.
$$
Weight them proportionally to $1,\beta,1$. Numerically $r=.2776803$, $\beta=.9561255$. The unnormalized sum
$$
 f(s)=K(s-r)+\beta K(s-c)+K(s-T+r)
$$
is strictly below $f(d)$ in the interiors of $E$ and strictly above it in the intervening gaps. To verify this on the left half, the rightmost kernel is absent. Up to $c-.5$ the first kernel rises to $r$ and then falls. Where both terms act, from $c-.5$ to $r+.5$, angle addition gives
$$
 f(s)=\frac{1+\beta-\cos\theta\cos(2\pi(s-.5-d/2))}{2}.
$$
There is one trough at $.5+d/2$. The equation for $\theta$ gives $f(.5)=f(.5+d)=f(d)$. The overlap interval contains both .5 and $.5+d$ strictly since $.25<r<.30$. Its outer ends lie above the cut. Only the middle kernel acts from $r+.5$ to $c$, increasing up to $c$. Reflection completes the sign check.

Among densities with integral one and cap $1/A$, the unique minimizer of $\int fp$ is therefore $p_*$. Integrate $(f-f(d))(p-p_*)\ge0$. Its weighted mean return for the kernel is already $1/4$, while every individual $G(t)$ must be at most $1/4$. Thus the four bright intervals are forced.

### Then force an impossible motion

For $t\in[d,1.5]$ the actual return and integrated kernel are both $1/4$. Their integrands are ordered. By continuity
$$
 |\langle q(t),q(s)\rangle|^2=K(t-s)\quad\text{for every }s\in E.
$$
For separation strictly between zero and .5, equality in the middle-arrow projection requires the four phase changes to lie at the ends of an arc of length $|t-s|$ cycles, two at each end. Each cross-group phase difference saturates the speed bound. It is therefore linear with slope of magnitude one over the entire intervening interval. Within each group the rates are identical almost everywhere.

Six intervals suffice. Each has an illuminated endpoint and an admissible reference at the other end.
$$
 [0,.45],\quad [.20,.65],\quad [.50,.95],\quad
 [.70,1.15],\quad [1,1.45],\quad [1.20,1.65].
$$
Consecutive intervals overlap in positive length. The partition into velocity groups must agree throughout, since on each overlap the rates differ by one. After removing a common phase, $q(t)$ lies in the span of just two fixed vectors. Its averaged projector has rank at most two, contradicting $I/4$. The [rank control](pairedflashes-rank.csv) gives the two groups relative speed one. The kernel average is .25 in the middle while the true return is .50.

Any shorter solution could be extended in darkness. To exclude an unattained infimum at 1.65, subtract the first signal's phase, choose initial lifts modulo one, and extend relative phases constantly through 1.8, extending illumination by zero. The phases are uniformly bounded and equicontinuous. Extract uniformly convergent subsequences and a weakly convergent subsequence of exposure measures. The density cap passes to the limit by testing continuous nonnegative functions. Support in the limiting duration and every orthogonality integral pass to the limit as well. Thus a shortest duration exists and
$$
 \boxed{1.65<T_{\min}\le1.80\quad(m=4,\ A=.60).}
$$

## Measurement and independent checks

For the [registered comparison](pairedflashes-protocol.md) use the four-path return measurement of [91K](phasebudget.md) at duration 1.50, $r=.125$. The reference distribution has uniform weight on $[.125,1.375]$ plus .25 at each end, divided by 1.75. The minimum predicted return from the inequality is .26824125. Orthogonal reset signals give .25. A classical coherent wave gives the same normalized intensity as the single-photon return probability. With efficiency $\eta$ both return and other-port probabilities are multiplied by $\eta$ and silence has probability $1-\eta$. A single ideal excitation gives no double. Count missing, ambiguous and double gates as returns. Check extra input numbers, dark gates, recovery, loss asymmetry, available peak, speed through the gaps and the compensating phases. Bound their combined adverse shift independently by .005.

Use 100000 independent attempts. Reject only below $.26824125-.005-\sqrt{\log(200)/200000}=.25809425$ approximately, with one-sided risk .005. The [power calculation](pairedflashes-power.csv) gives .66669 at .99 efficiency for the reset control but only .00000035 at .98. This finite-margin test at 1.50 is separate from the exact proof at 1.65.

Run **python3 -B LocalExchange/pairedflashes.py** in the [pinned environment](README.md#replay), seed 91012. Gauss quadrature checks the full Gram matrix to $10^{-8}$. The [linear programs](pairedflashes-mesh.csv) seek the smallest maximum kernel average. To audit each reference distribution, round nonnegative weights to integers and normalize. For any allowed illumination, interpolation onto uniform nodes gives masses at most the trapezoid weights divided by $A$. Filling the cheapest nodes first gives a lower bound after subtracting $\pi^2h^2/4$ for step $h$, since $K'$ is Lipschitz with constant $2\pi^2$. The program uses rational cosine lower bounds from $3.14159<\pi<355/113$ and the Taylor sum through degree 18, with integer rounding down. The [160-interval weights](pairedflashes-weights.csv) give a verified .261874 at 1.60, above .25. At 1.65 they give only .249723. This failed numerical exclusion motivated the proof. [Direct integration](pairedflashes-boundary.csv) checks the three-point calculation independently.

**Decision.** The scalar return comparison misses a rank restriction at its boundary. Keeping the vector geometry improved a strict impossibility result. Closing the remaining .15-cycle interval needs a new argument or a faster program. No action scale follows from the code.
