# 65Y · How much can a later reading differ?

[Index](README.md) · [Prior work and test design](laterbit-protocol.md) · [Program](laterbit.py) · [Data](laterbit-data.csv) · [Controls](laterbit-check.csv) · [Mesh](laterbit-grid.csv) · [Trials](laterbit-trials.csv) · [Replay](README.md#replay)

A resting detector changes its displayed answer on 25% of adjacent pairs and 28.125% of pairs two intervals apart. If we look again after twelve intervals, what range of changes is still possible?

**Between 28.57% and 44.25%**, to two decimal places, under the continuous reversible rate model. We can get arbitrarily close to either limit with only three connected states for this example. Even if the laboratory keeps **every** one of the eight frequencies of early three-bit strings, the later interval is just as wide.

![The allowed change probability and a continuous family of physical models interpolating between its limits](laterbit.png)

The shaded region is a prediction about different endpoints. If the bit switched twice, the readings would agree. The calculation does not measure uninterrupted survival.

## A bound and its meaning

Use the stationary [65X](threebits.md) model and its exact triple $(q,e,z,w)$ with $e>0$. Measure delay in sampling intervals. Set
$$
 V=q(1-q),\quad D_t=\Pr(Y_{t\tau}\ne Y_0),\quad
 a=1-\frac{D_1}{2V},\quad b=1-\frac{D_2}{2V},\quad
 u=\frac{a-b}{1-a}.
$$
Here $D_1=2e$, $D_2=4e-2(z+w)$, $0<a<1$ and $a^2\le b<a$. For any real $t>2$,
$$
 \boxed{
 2e\frac{1-u^t}{1-u}\ \le D_t\le\
 2V\left[1-a(b/a)^{t-1}\right].
 } \tag{1}
$$
With zero flow the display is frozen. If $b=a^2$ the bounds coincide and a single relaxation rate suffices. If $b>a^2$ the upper limit is a supremum, and connected models have strict inequalities on both sides. Every interior value is attainable at the specified delay.

**Established spectral step.** Center and normalize the bit. In the equilibrium inner product the interval operator is symmetric with eigenvalues $0<x\le1$. The squared projections of the normalized bit define a probability measure $\rho$ on these values. Thus $1-D_t/(2V)=E_\rho x^t$, $E_\rho x=a$, $E_\rho x^2=b$. This is the [usual moment representation](laterbit-protocol.md). Tilting the measure by $x/a$ and using convexity of $x^{t-1}$ gives the upper bound on $D_t$. Tilting by $(1-x)/(1-a)$ gives mean $u$. Apply Jensen to
$$
 g_t(x)=\frac{1-x^t}{1-x}=t\int_0^1(1-s+sx)^{t-1}ds
$$
to obtain the lower bound. The integral proves strict convexity also at noninteger delays. For nonzero spectral variance equality needs support on $\{0,b/a\}$ for the upper limit or $\{u,1\}$ for the lower. A finite rate generator cannot give eigenvalue zero at positive time, and a connected one has no nonconstant fixed mode.

## Why the separate 101 and 010 readings do not improve this interval

The moment argument alone allows spectral distributions that might be incompatible with a physical bit. Use the [65X construction](threebits.md) with its one active pair and remaining fixed states. First use no reset. Only the fixed modes and the pair mode with eigenvalue $1-(z+w)/e=u$ contribute. This attains the lower bound simultaneously at every later time.

Now let the global reset probability run over
$$
 0<\eta<\frac{e-z-w}{V-e}=1-b/a .
$$
Use the adjusted early frequencies of 65X to build the pair **before** adding the reset. The residual flow stays positive since $1-b/a\le1-a=e/V$. Its difference from the adjusted two-change sum is
$$
 e'-z'-w'=\frac{e-z-w-\eta(V-e)}{(1-\eta)^2}>0 .
$$
The variances retain their signs. Hence these are actual connected generators with the exact same eight probabilities. For $b>a^2$ the centered bit now sees two eigenvalues. Centered fixed modes of the pre-reset dynamics become $d=1-\eta$ and the pair eigenvalue becomes $x<d$. The fixed first two moments require
$$
 x=\frac{ad-b}{d-a},\qquad \rho(d)=\frac{a-x}{d-x}.
$$
As $\eta$ approaches the upper limit, $d\to b/a$ and $x\to0$. The upper bound follows as a limit at every fixed later time. By continuity the connected family covers the whole open interval at a given time. This does not allow independently choosing a different point in every time slice. A single device has one spectral measure.

## Held-out measurement

Use $q=.5,e=.125,z=5/64,w=1/32$, hence $a=.5,b=.4375,u=.125$. The connected example in [65X](threebits.md) gives $D_{12}=.42380498$. The minimum is .28571429 and the supremum .44245222. Fitting a single exponential to the first delay would give almost .50 and already misses the second delay.

For the [registered check](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e6fc9d14497488da8f8cea3a972d7eb17f0a0d20) take $\beta=g'_{12}(.125)$ and $\alpha=g_{12}(.125)-1.125\beta$. The tangent inequality gives $\alpha D_1+\beta D_2-D_{12}\le0$ for any admissible table because $u=D_2/D_1-1$. Zero flow satisfies it too. Estimate the three probabilities on independent groups of 100,000 launches. Reject above .035. Count invalid attempts against rejection using the sign of each coefficient. Bound the total adverse shift by .01, including passive-read calibration, equilibrium, drift, timing, failures and uncontrolled writing. The one-sided sampling risk is at most
$$
 \exp[-2(100000)(.025)^2/(\alpha^2+\beta^2+1)]<e^{-44.44}
$$
plus calibration risk. Restoring the first bit deliberately at time twelve makes the population score .28571429 with a missed rejection bound below $e^{-4000}$ under the same assumptions. A failure could signal an active reset or a broken equilibrium assumption. It would not by itself identify quantum behavior.

## Reproduction

Run **python3 -B laterbit.py**, seed 65025. The program checks the full triple at each reset strength and compares direct generator exponentials to the two-mode prediction to $10^{-9}$. The [controls](laterbit-check.csv) vary occupancy, include fractional waits and check a frozen detector and a single rate. An [independent spectral linear program](laterbit-grid.csv) sees only $a,b$. Its largest endpoint error falls from .000914 at 31 points to below $10^{-7}$ at 6,401 points. A grid containing both extremal supports already agrees at 401 points. The [simulated scores](laterbit-trials.csv) for the connected example and active restoration were $-.13771$ and .28386. All data are simulated. Classical rates and diagonal quantum dynamics make identical predictions here.
