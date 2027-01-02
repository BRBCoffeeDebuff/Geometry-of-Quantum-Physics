# 65F · Two energy histograms give one polygon

[Index](README.md) · [Prior work and test design](depositpolygon-protocol.md) · [Program](depositpolygon.py) · [Data](depositpolygon-data.csv) · [Allocation](depositpolygon-allocation.csv) · [Trial counts](depositpolygon-trials.csv) · [Curve](depositpolygon-curve.csv) · [Replay](README.md#replay)

Imagine being handed two pairs of histograms, one for the total incoming energy and one for the meter's retained energy. Each pair compares low and high input colors. Nobody kept track of which entries in the two files went together. **How much interference could this receiver still show?**

With four clock levels populated in the proportions 1, 99, 99, 1, the two histograms separately permit contrast of 59.45% and 59.83% after excluding impossible edge payments. Used together they permit only **48.94%** when one in ten inputs of either color gives the other receipt. An ideal conserving analyzer reaches this value. Assuming that the two files are independent given each color would give only 35.75%.

![The combined polygon has edges from both individual comparisons. Their jointly attainable contrast falls below either limit near ten percent.](depositpolygon.png)

## How to draw the prediction

Keep [65E's closed receiver](tworeceipts.md), matched bands, random sign, calibrated energy units and readout. Allow arbitrary clock level probabilities $p_0,\ldots,p_{d-1}$. Levels with zero initial weight are still available as physical outputs. To attain the limit, allow the coherent pure state with those populations and known phases. For a mixed clock this is an upper bound.

At the two edges the same single payment is forced as before. Remove those rows. Each remaining datum below is a pair of masses, for the low and high preparations respectively.

* The total energy index $s=1,\ldots,d-1$ contributes a vector $R_s=(p_s,p_{s-1})$.
* The low and high meter readings contribute $D_0=(l-\alpha,\beta)$ and $D_1=(\alpha,h-\beta)$ where $l=1-p_0,\ h=1-p_{d-1}$. The allowed ranges are $0\le\alpha\le l,\ 0\le\beta\le h$.

Order the total vectors by increasing slope, draw them end to end starting at the origin and repeat separately for the two meter vectors. Ignore zero vectors. Both paths end at $(l,h)$. Take the **lower convex hull** of both paths together. For each successive edge $(x_i,y_i)$ of that lower boundary multiply the horizontal and vertical steps and take the square root. Add the results,
$$
 \boxed{V_{\max}=\sum_i\sqrt{x_i y_i}.} \tag{1}
$$
A vertical edge contributes zero. If either total mass vanishes the bound is zero. With a uniform clock the total vectors lie along a straight line and this reduces to [65E](tworeceipts.md).

In our example the steps are $(.495,.005),(.4,.095),(.095,.4),(.005,.495)$. The [attaining allocation](depositpolygon-allocation.csv) keeps the lowest interior total entirely on the low receipt and the highest on the high receipt. It divides the middle one between the two.

## What the geometry proves

For any conserving device let $Z_{sb}=(L_{sb},H_{sb})$ be the two masses in the same total and deposit cell. The sums over $b$ give $R_s$ and the sums over $s$ give $D_b$. By projecting onto each cell as in 65E, the signed contrast cannot exceed the sum of $\sqrt{L_{sb}H_{sb}}$.

Conversely every such joint table works here. Inside each total with low mass $p_s>0$, split its low column into receipt bands with amplitudes $\sqrt{L_{sb}/p_s}$. Do the corresponding split with $\sqrt{H_{sb}/p_{s-1}}$ for the high column. At each receipt $b$ leave the clock at $s-b$ and use the symmetric and antisymmetric sign vectors for the two columns. Omit absent inputs and complete unused directions within that energy. The two columns are normalized and orthogonal. Their contributions to contrast add with the same sign. The prescription is constant across the matched offset $x$, so it works for the continuous bands, given the same two meter continua. Other constraints on the coupling or unavailable output levels could invalidate this step.

The remaining reasoning uses the [established binary Blackwell order](depositpolygon-protocol.md). For clarity divide the two coordinates by $l,h$ so each sums to one. Each set of vectors is now a channel with two possible inputs. A yes-or-no randomized decision on its outputs has a pair of acceptance probabilities. Their region is the sum of the segments from zero to each output vector. Its lower boundary takes the outputs in increasing order of slope, because this minimizes the second probability for each fixed first probability. The upper boundary follows by reflection in the midpoint.

By Bertschinger and Rauh, Propositions 15 and 16, inclusion of one such binary decision region in another is equivalent to obtaining the smaller experiment by a stochastic map from the larger. The convex hull of the union is the smallest region containing both and is itself an experiment. Its lower edge vectors give its channel. Rescaling the axes back preserves both the stochastic maps and the hull.

Any joint table can be processed to give both marginals. Thus it can be processed to give the hull channel as well. Processing can only **increase** the sum of square roots of paired masses by Cauchy–Schwarz. This proves the upper bound in (1). In the reverse direction, let $A_{is}$ and $B_{ib}$ be the two stochastic maps from the hull to the given data. Take
$$
 Z_{sb}=\sum_i A_{is} B_{ib}\,(x_i,y_i).
$$
It has the stated margins. As another processing of the hull, it has affinity at least that of the hull, hence exactly equal. Conditional independence was used only to construct the two outputs from the finer channel. Assuming independence directly given the input color loses information. No binary-order argument here licenses the same calculation on three input colors.

## A separate check without constructing the polygon

The following inequality covers **any** four-level populations and permitted exchange rates. Set
$$
 u=\tfrac12\sqrt{.005/.495},\quad v=\tfrac12\sqrt{.095/.4},\quad
 g=1/(4v)-v,\quad z=1/(4u)-g,\quad \eta=z-u-v .
$$
Then
$$
 V\le u+v+\eta(p_0+p_3)+g(\alpha+\beta). \tag{2}
$$
Give the three rows the pairs of coefficients $(u,z),(v,v),(z,u)$. In the high receipt column add $g$ to the coefficient on low input. In the low receipt column add $g$ to that on high input. Each final pair $A,B$ is positive with $AB\ge1/4$. Therefore $AL+BH\ge\sqrt{LH}$ in each cell. Summing proves (2) and direct substitution of the displayed allocation gives equality. This makes the clock calibration explicit. An uncertainty .001 on the sum of edge populations costs up to .00390 in the threshold.

## What would be measured

Run **python3 -B depositpolygon.py**, seed 65006. The program orders and tests slopes in rational arithmetic. Two linear feasibility solves recover the stochastic maps. Direct amplitude propagation through the levels, receipt and pointer gives agreement with the predicted optimum within $7\times10^{-15}$ over the 136 primary and control settings. These include empty initial levels, edges, unequal exchange rates and random ladders. The standard optical amplitude calculation gives the same normalized intensity means. The energy spectrum, one excitation and the event rule have been supplied.

Use the [65E preparations and event handling](tworeceipts.md) with 100,000 independent triggers in each of three blinded families. The reference is freshly prepared for each and calibrated separately. Include its population uncertainty and every loss, source and readout bias in .015. With nominal $p_0+p_3=.01$, reject if the empirical score exceeds (2) by .06. The bound on false rejection is $\exp[-2(100000)(.045)^2/(4+2g^2)]<2.2\times10^{-34}$ plus calibration risk.

The broken control switches only on the phase family, giving each incoming column the same equal split between receipts in every interior row. This reaches the total-only contrast .594499. It still preserves the balanced overall receipt proportions in that family. The expected excess is .105128, leaving missed rejection below $8.2\times10^{-16}$ with the same allowance. The simulated excesses were −.00021 for the attaining device and .10631 for the switch. A flag of this kind suffices to explain an excess without new physics.

One distinction remains. Even measuring the whole clock population distribution after a run does not establish whether its phase is still available. How much can another pulse read using the same clock?
