# 84X · A straight path and its curved imitation

[Index](README.md) · [Prior work and test design](outward-protocol.md) · [Program](outward.py) · [Data](outward-data.csv) · [Checks](outward-checks.csv) · [Bins](outward-trials.csv) · [Replay](README.md#replay)

Picture three numbers that add to one as a point in a triangle. Pick a random point $X$. Put a pin at the point $p$ representing the input power fractions. Move $X$ directly away from the pin, doubling its distance from the pin every $\log 2$ time units. Stop at the first edge. Name the output after the coordinate that just reached zero.

The most surprising part is how little the final record tells us. Even if we see **the exact point of contact and the clock**, we cannot tell whether the paths were straight or curved. The straight paths do uniquely minimize one simple measure of motion, under the assumptions below.

![Five matched starting points in a triangle. Lines on the left and curves on the right can exit through different edges. The labels at the corners denote the coordinate equal to one.](outward.png)

For the same 60/30/10 setup and 32,768 matched starting points, adding a circulation changed **15.67% ± .20%** of the individual winners. The distribution of the entire exit record is provably identical. A program with access to the same starting point on two launches can distinguish these motions. An observer with independent hidden starts and only the contact records cannot.

## The straight flow

Take a simplex $\Delta=\{x\ge0,\sum x_i=1\}$ of dimension $n=m-1$. Fix $p$ strictly inside, draw $X$ uniformly and use dimensionless time $s$ in units of one calibrated inverse growth rate. Start with

$$
 \dot x=x-p,\qquad x(0)=X,\qquad x(s)=p+e^s(X-p).
$$

An example with $p=(.6,.3,.1)$ and $X=(.3,.45,.25)$ first reaches the face $x_1=0$ at $\log 2$, at $(0,.6,.4)$. This is a face of a space of shares, with no spatial propagation implied.

Write $\tau$ for the first contact time, $i$ for that face and $y$ for the point of contact. The known minimum $R=\min X_j/p_j$ equals $1-e^{-\tau}$. Given $i,\tau$, the remaining point is uniform on its face. With $\nu_i$ normalized face volume (point mass for a vertex),

$$
 \Pr(i,\tau\in ds,y\in dy)=p_i\, n e^{-ns}\,ds\,\nu_i(dy).
$$

One way to see this is to use $X=(1-e^{-s})p+e^{-s}y$. The cone over the face occupies fraction $p_i$ of the simplex and a linear shrink by $e^{-s}$ reduces its volume by $e^{-ns}$. Equivalently this is the [conditional slice](latebit.md) and the [common-exposure clock](turnclock.md). Ties at two or more faces have probability zero. The point $X=p$ never moves. The binary interval reduces to [84W](twosides.md).

This is a permitted record law for a fixed quantum measurement. The ordinary construction reads the basis label and independently samples time and position from the indicated laws conditional on that label. Even the remaining shares can be displayed at contact. The full path generally **cannot** be displayed. At the exit the normal coordinate has derivative $-p_i$ and would reveal an input-dependent magnitude within the same sharp label. Also the hidden initial $X$ given the label lies in a gain-dependent region. No claim of operational access to the complete path on a single excitation follows.

## Which motions have exactly that record law?

For each $p$ allow autonomous continuously differentiable velocities $B$ extending to a neighborhood of the closed simplex in its affine span. Require strictly outward normal speed on every face, including the corresponding one-sided conditions at corners. Divergence and gradients are taken in this $n$-dimensional Euclidean space. The full law above holds **if and only if**

$$
 B_i|_{x_i=0}=-p_i,\qquad \operatorname{div} B=n .
$$

Proof. Backward motion $\Phi_{-s}$ takes a point of a face into the interior and exists for every $s>0$ by inward pointing and compactness. Except for edges of codimension two and their backward paths, which sweep out zero volume, $(y,s)\mapsto\Phi_{-s}(y)$ parametrizes all initial points exiting in finite time exactly once. Its volume element is

$$
 [B(y)\cdot N_i]\exp\left[-\int_0^s \operatorname{div}B(\Phi_{-r}y)\,dr\right]dA_i(y)\,ds,
$$

with $N_i$ the outward unit normal. At time zero the tangent area and normal velocity give the determinant. The autonomous flow transports all columns, including the time column, so the remaining determinant is the ordinary Liouville factor.

Compare with the straight field, whose divergence is $n$ and whose normal speed is $p_i\sqrt{m/(m-1)}$. Equality of the joint laws gives equality of the two densities by continuity on each relative face interior, including the time-zero limit. This fixes the normal data. Log differentiation in $s$ fixes divergence everywhere on the parametrized points. Under the required law they have full measure, hence continuity finishes necessity. Conversely the two conditions give the exact desired density and it integrates to one, leaving no trapped mass. This converse requires a full contact density, far more information than a mean or even the entire list of label probabilities.

## Two independent reasons to use straight lines

**Least motion in the stated metric.** Prescribe the joint law, including its time unit, and compare the expectation of $\int_0^\tau |B(x(s))|^2 ds$. At time $s$ the surviving density is uniform with remaining mass $e^{-ns}$, since every interior point can be reached by backward evolution and the Jacobian is fixed. Put $B=x-p+u$. Then $u$ is tangent on all faces and divergence free. With $\mu$ normalized volume, integration by parts gives $\int (x-p)\cdot u\,d\mu=0$ since $x-p=\nabla |x-p|^2/2$. Thus

$$
 \mathbb E\int_0^\tau |B|^2ds
 =\frac1n\left[\frac{2}{m+1}-\frac2m+\sum_i p_i^2+\int |u|^2 d\mu\right].
$$

The bracket uses $\mathbb E X_i=1/m$ and $\mathbb E X_i^2=2/[m(m+1)]$. Only the straight field minimizes this functional. The same orthogonality works for any fixed positive definite quadratic metric on the affine span, using its own quadratic potential. This is an application of the [standard gradient decomposition](outward-protocol.md). The result is about a squared speed with an assumed clock. It supplies no Planck constant, shortest physical path, or reason for this cost in wave amplitudes.

**Grouping before contact.** Instead require the same continuous instantaneous rule in all dimensions, commuting with every grouping of both $x$ and $p$, with no time rescaling. Merging all other coordinates yields a common component function $b(x_i,p_i)$. Grouping two of three gives $b(x+y,p+q)=b(x,p)+b(y,q)$ whenever the arguments fit. Continuity to the closed square gives $b(x,p)=a x+c p$ by addition on the axes and rational subdivision. Conservation forces $c=-a$. Outward motion requires $a>0$, leaving exactly the straight flow up to speed. This derivation needs no exit law. Uniform starts remain a separate premise.

Only the velocity is grouped. The first empty individual coordinate can precede the first empty group. Moreover the grouped initial law is generally not uniform on the smaller simplex. This is consistent with the [failure of a neutral grouping clock](threeclocks.md) for the original swept deposits.

## Challenge and reproduction

For three or more ports add circulation on the first three components,

$$
 u=2(x_1(x_3-x_2),x_2(x_1-x_3),x_3(x_2-x_1),0,\ldots).
$$

Its sum vanishes, each component vanishes on its own face, and the two-variable trace at fixed $x_1+x_2+x_3$ vanishes. It therefore passes the full exit test. It changes matched paths and costs an extra $48/[n m(m+1)(m+2)(m+3)]$ by the uniform fourth moments. For three ports the minimum is .14667 and circulation costs .21333 in total. The simulated means were .14630 and .21186. Multiplying the straight field by $1+x_1$ preserves the paths and the labels but breaks the clock. The mean time falls from .50 to about .383.

[Forward simulations](outward-data.csv) with seed 8424 integrate without a target face, using RK4, event subdivision and [separate adaptive solves](outward-checks.csv). Refined errors were below $8.49\times10^{-11}$ on 192 initial cases. All simulated trajectories exited by 20. [Joint bins](outward-trials.csv) use $e^{-n\tau}$ and a uniformized remaining coordinate. Largest marginal standardized deviations were 4.23 or less for both valid laws and 15.62 for the broken speed. These are diagnostics, with correlated cells. The proof covers the full position in higher dimensions even though the binned test retains just one coordinate.

A programmable experiment can replay the same initialized shares with both programmed fields. At 1,000 independent matched starts the 95% Hoeffding half-width on mismatch is .043. Calibrate repeats of the straight field first, including launch errors and edge ambiguity. For a predeclared comparison reject identity if the lower bound exceeds an independently established upper limit on such errors. Keep lost and ambiguous pairs in the denominator with worst-case assignments. This is a test of a prepared emulator. Two separate unknown photons do not provide matched hidden starts.

**Decision.** Keep the grouping argument as the shortest conditional explanation and the curved field as a counterexample to inferring paths from records. The coordinates are currently balances that stop at zero. Can they actually be the squared amplitudes of the original complex wave?
