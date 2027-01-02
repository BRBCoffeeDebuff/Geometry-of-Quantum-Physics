# 85W · A separate finite-time floor for many ports

[Index](README.md) · [Prior work and test design](manymeters-protocol.md) · [Program](manymeters.py) · [Data](manymeters-data.csv) · [Per port](manymeters-port.csv) · [Convergence](manymeters-trials.csv) · [Replay](README.md#replay)

Read the center and every port on each launch. Multiply the readings of each pair of different ports, sum the products and double the result. One port taking everything gives zero. Two ports taking half each give .5. Three equal shares give two thirds. This score counts actual sharing without asking which channel was supposed to win.

**With three, four or more ports there is a separate finite-time bound.** For the 60/30/10 pulse of duration eight, inserting the simulated first moments and the measured center correction requires a mean score of at least .0300. The simulation gives .6215. The bound is loose. It holds for a much wider class of sweeps than this particular choice of center and links.

![The contribution required by one mean changes with the number of ports. Simulated scores and bounds for six sweeps.](manymeters.png)

## The rule

Take $m\ge2$ active nominal gains $p_i>0$, summing to one, fixed duration $T$, and $X_i=|z_i|^2$ from a uniform complex unit vector modulo phase. Use the [original detuning](../PhaseRouting/README.md) $d_i=X_i/(X_i+p_i)$. Only these diagonal terms may depend on the draw in the phase-free evolution. Start at the center. At the turn let $q_0,q_1,\ldots,q_m$ be the normalized nonnegative fractions summing to one, and $a_i=\mathbb E q_i$. Set
$$
 S=\sum_{i\ne k,\ i,k\ge1} q_i q_k,\quad C=q_0(1-q_0),\qquad
 K=\frac{3\sqrt3\,T}{8\pi}\sqrt{\frac1{p_{(1)}}+\frac1{p_{(2)}}}
$$
using the **two smallest** gains. Then
$$
 \mathbb E S\ \ge\ \max\left(0,\sum_{i=1}^m B_{m,K}(a_i)-\mathbb E C\right).
$$

To obtain $B$, use the latitude $s$ of a comparison sphere of dimension $n=2m-2$ and radius $R=\sqrt{(n-1)/(2m)}$, with density
$$
 f(s)=\frac{\cos^{n-1}(s/R)}{R\,\mathrm{Beta}(1/2,n/2)},\qquad |s|\le\pi R/2.
$$
Clip $b+Ks$ to $[0,1]$ and take $H_b=\sin^2(\pi\,\mathrm{clip}(b+Ks)/2)$. Adjust the intercept to give $\int H_b f=a$. Set $B_{m,K}(a)=\int H_b(1-H_b) f$. At two ports $R=1/2$ and this is exactly [85U](twoturns.md)'s floor divided by four for the same $K$. The [binary speed estimate](turnmeters.md) can be tighter.

## Why the bound extends

**Sensitivity.** Lift a unit-speed ray path horizontally to the unit sphere, with tangent $v$ of norm one. Along this lift
$$
 |d'_i|\le \frac{2p_i\sqrt{X_i}}{(X_i+p_i)^2}|v_i|
 \le \frac{3\sqrt3}{8\sqrt{p_i}}|v_i|,
$$
by maximizing at $X_i=p_i/3$. The spread of the diagonal derivatives, including zero for the center, is at most the largest difference between two entries. Cauchy–Schwarz on their two tangent components gives the bound $\pi K/T$ for positive $T$. The [ray speed and effect argument](turnmeters.md) then makes $(2/\pi)\arcsin\sqrt{q_i}$ a $K$-Lipschitz function for each port. This holds also for a disconnected link. At zero time all port means vanish.

**Geometry.** For more than two components the ray space is complex projective space, with distance $\arccos|\langle z,w\rangle|$. In this normalization its Ricci tensor equals $2m$ times the metric. One check uses the cap volume $\sin^{2m-2}r$ from the beta law of one squared component. By isotropy the radial volume density relative to its Euclidean leading term is
$$
 (\sin r/r)^{n-1}\cos r=1-(n+2)r^2/6+O(r^4).
$$
The normal-coordinate volume coefficient is $-\mathrm{Ric}(v,v)/6$ in a unit direction. This follows by expanding the transverse Jacobi fields as $r e-r^3\mathcal R(e,v)v/6+O(r^4)$ and taking the determinant. Hence the Ricci value is $n+2=2m$.

By [Lévy–Gromov comparison](manymeters-protocol.md), a sublevel set expands in normalized volume at least as fast as a same-volume cap on the stated comparison sphere, whose Ricci curvature is $(n-1)/R^2=2m$. Equivalently, integrate the perimeter inequality for expanding distance sublevel sets. The quantile argument of [85U](twoturns.md) gives a nondecreasing $K$-Lipschitz representation on its latitude. The same one-crossing argument gives $\mathbb E[q_i(1-q_i)]\ge B_{m,K}(a_i)$. Adding over the ports gives the claim because $\sum_i q_i(1-q_i)=S+C$ on every trial.

No exact classification of optimal sets on projective space is needed. The latitude profile need not be attainable by the physical response. Simultaneous equality for several ports would require more than individual extremality. As a check one can instead lift to the real unit sphere of dimension $2m-1$. The ray distance is at most the distance there. This gives a valid second comparison ignoring phase invariance. For the first numerical row its gross requirement drops from .05987 to .04779.

## Numerical attempts to break it

| Gains | Duration | Links | Mean score | Center term | Required after subtraction |
|---|---:|---|---:|---:|---:|
| .6/.3/.1 | 8 | equal | .62145 | .02987 | .03001 |
| .6/.3/.1 | 32 | equal | .37784 | .00701 | .00685 |
| .6/.3/.1 | 128 | equal | .10546 | .00000060 | .00325 |
| Four equal | 32 | equal | .40506 | .00433 | .02139 |
| Eight equal | 32 | equal | .54577 | .00348 | .02893 |
| .6/.3/.1 | 32 | last at 40% | .33771 | .01072 | .00181 |
| .6/.3/.1 | 32 | first alone | 0 | .07829 | 0 |

One active link gives a nonzero gross requirement but satisfies it wholly through the center. Replacing the continuous dynamics by an exclusive draw with the same marginal means including the center makes both products zero. That control violates continuity whenever at least two means are positive.

The [simulation](manymeters.py) uses the integrable diagonal phases and an exact rotation of the coupled branch combination, with a symmetric three-stage splitting. It calculates each result without a supplied winner. Halving the step count changes selected probabilities by under $7\times10^{-7}$. [Independent adaptive integration](manymeters-trials.csv) differs by less than $4\times10^{-8}$ on checked points, including the fully tied input. Sampled directional derivatives respect the analytic cap. Comparison quadrature at 24 and 40 nodes agrees to $10^{-10}$.

The displayed values use 1,024 Sobol spacing draws, with seeds 85030 through 85036. Halving this grid changes the score by up to .00491. A separate 2,048-draw complex Gaussian normalization with seed 85023 gives .10724 with estimated standard error .00362 at duration 128. The [earlier two 8,192-point grids](metervariance-data.csv) give .10520 and .10518. These are numerical checks, not population certificates or new physical observations.

## One preselected test

Use three ports and duration eight. Normalize every launch by an independent action calibration and check closure. The function $B(a)$ is 1-Lipschitz in its mean since the ramps are pointwise ordered and $H(1-H)$ is 1-Lipschitz on $[0,1]$. Compute the floor at an independently verified upper sensitivity, taking the worst case over any calibration ranges. A larger allowed sensitivity cannot raise the optimum on the comparison sphere.

For one million independent launches, a union bound gives simultaneous 99% sampling error on the three means, $C$ and $S$ of at most $\sqrt{\log(1000)/(2\cdot10^6)}$ times their respective ranges $1,1,1,1/4,2/3$. Add e.g. .001 absolute systematic error per statistic only if independently justified, including drift, cross-talk and missing outcomes. Reject if the observed sum of the three floors minus the measured mean center term and score exceeds the sum of all five tolerances. This is about .0123 in the example. It would separate an ideal exclusive control from these moment constraints at the displayed means. Actual wave propagation predicts a much larger score. A successful test constrains the response law, with no deduction about fundamental particle counts or a universal unit of action.
