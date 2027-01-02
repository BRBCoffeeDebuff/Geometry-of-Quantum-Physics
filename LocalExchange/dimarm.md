# 66V · Keep one lamp dim and open the other shutter

[Index](README.md) · [Prior work and test design](dimarm-protocol.md) · [Program](dimarm.py) · [Data](dimarm-data.csv) · [Checks](dimarm-check.csv) · [Sectors](dimarm-sectors.csv) · [Trials](dimarm-trials.csv) · [Replay](README.md#replay)

Keep the faint light on B unchanged. Open a shutter on a much brighter beam at A. Suppose B still lights on 20% of launches but is credited with just one ninth of the marks when only one lamp lights.

**Both lamps must light on at least 10% of launches.** It does not matter how decisions are made or how much randomness the lamps share. At the best possible limit 80 of 100 launches light A alone, 10 light B alone and 10 light both. Blanks push the required number of coincidences higher.

![Sharp coincidence floor and the separate contributions to the dim lamp's constant rate](dimarm.png)

## Four boxes suffice

Write $a,b,c,d$ for the probabilities of A alone, B alone, both and neither. Keep all launches. Let $r=b+c$ be the total B rate, $p=x/(x+y)$ and $q=1-p$ for local powers $x,y>0$. The sole-mark score $D=qa-pb$ satisfies

$$
 D=q(1-c-d)-(r-c)=q+pc-r-qd.
$$

Consequently if $|D|\le\epsilon$,

$$
 c\ge\max\{0,(r-q-\epsilon)/p\}.
$$

The bound is sharp for these constraints alone. If $r\le q$ set $b=r,a=pr/q,c=0$ and put the rest in blanks. If $r>q$ take the lower bound for $c$, set $a=1-r,b=r-c,d=0$. The zero-rate cases can have no sole marks, in which case a conditional fraction is undefined. Linear minimization on the four probabilities checks 303 choices to $10^{-9}$.

The inequality is an identity plus positivity. The **physical** input comes from a different setting. With the shutter closed measure the B rate $r_0$. If opening it changes the unconditional B rate by at most $\delta$, substitute $r_0-\delta$ for $r$. With perfect ratios and stable $r>0$, the coincidence rate approaches $r$ as $x$ increases without bound, since $c\le r$. Zero coincidence for every brightness is impossible under these premises. There is no assumption of independent detectors, a particular source distribution or a Poisson response in this argument.

At fixed total, changing the splitter also changes B's input. Stability then has no justification. The complementary thresholds in [30N](../Absorption/locality.md) work at fixed total. Even here a very weak B response with $r\le q$ need not force coincidences at a single pair. A joint selector that always gives the label according to the new power ratios without any missed events changes $r$ from 1 to $1/9$ despite the same dim illumination. That global rule fails the local comparison. It is no evidence of physical signalling.

## One instrument, two settings

Use the [uniform complementary attenuators](simplexloss.md) with coherent means $(4,.5)$ just before attenuation. Put the independent shutter after the splitter on A. Do not renormalize the other input. In the model B lights on $r_0=1-2(1-e^{-.5})=.2130613$ of launches. The zero-score lower bound on coincidences with A open is about .114694. Standard Poisson counting with those attenuators gives the stronger prediction below.

| A setting | A alone | B alone | Both | Neither | Total B |
|---|---:|---:|---:|---:|---:|
| Closed | 0 | .21306 | 0 | .78694 | .21306 |
| Open | .61888 | .07736 | .13570 | .16806 | .21306 |

In the simulation 200,000 trials per arm give B rates .21493 and .21280, open score −.000111 and coincidence fraction .13530. The three registered comparisons reject only zero coincidence. The deliberately global control instead changes B by −.88875. A shutter leak, common electronics, shared recovery, trigger-dependent losses or changing gate delays could also change the dim arm. Inspect local timestamps, missing records and backgrounds before drawing physical conclusions.

Use a source-defined gate on every trial, one binary reading per lamp and a fixed coincidence window for the launch. Preserve late and failed reports with flags, scoring unconfirmed marks as absent. Recheck the bound with adverse corrections for all ambiguous records. Independently verify incoming power and phase at B, the shutter timing, the control electronics and trial independence. If total bias per comparison is at most .003 and the cutoff is .014, a union bound on the three nulls gives $2e^{-24.2}+4e^{-48.4}$. The miss risk for the predicted coincidence rate is at most $\exp[-400\,000(.13570-.017)^2]$. These are synthetic probabilities conditional on the apparatus assumptions. The elementary bound concerns the observed record even when a source produces many photons.

## A separate limit at low brightness

For this part assume a fixed joint response to locally number-diagonal states, including all correlations of the two detectors. Probe with **independently phase-randomized** coherent inputs so their occupations are independent Poisson variables. Denote by $a_{ij},b_{ij}$ the probabilities of A alone and B alone given occupations $i,j$. Then $y a(x,y)=x b(x,y)$ on an open set implies

$$
 \frac{a_{i+1,j}}{i+1}=\frac{b_{i,j+1}}{j+1},\qquad i,j\ge0.
$$

Multiply by $e^{x+y}$ and compare the coefficients of $x^{i+1}y^{j+1}$. The boundary coefficients also force $a_{0j}=b_{i0}=0$. Conversely these relations imply the identity by absolute convergence. Thus $b_{n,1}=a_{n+1,0}/(n+1)\le1/(n+1)$. If B lights with probability $\eta$ on one local photon regardless of A's occupation, then at $(n,1)$ the probability of both is at least $\eta-1/(n+1)$. Interchange arms for the other bound assuming equal one-photon calibration. There is no independence requirement on their decisions.

Take $\eta=.5$ and sum the disjoint events $(n,1),(1,n)$ for $2\le n\le30$. At means .7 and .3 this already forces

$$
 c\ \ge\ e^{-1}\sum_{n=2}^{30}
 \frac{.7^n .3+.3^n .7}{n!}\left(\frac12-\frac1{n+1}\right)>.00872.
$$

The unused tail is nonnegative. The [66U](simplexloss.md) construction has conditional coincidence $1/2-1/(n+2)$ on each such input and .02748 overall. This weaker floor covers a broader class of instruments. Exact agreement on an open set and the number-state marginal assumption do substantial work. A few settings with small residual scores do not prove either premise.

The first proof is the simpler experiment. The second explains why changing photon number is relevant even when low-power fractions are almost indistinguishable. Neither derives a discrete energy transfer from the continuous geometry.
