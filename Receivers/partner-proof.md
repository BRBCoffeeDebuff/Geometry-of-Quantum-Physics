# 32C · One measurement, two scores, two information assumptions

[Explanation](partner.md) · [Frozen comparison](partner-protocol.md) · [Earlier four-site theorem](../Absorption/shuffle-proof.md#sharp-bound-from-the-four-site-geometry)

## What has changed?

The input choices, uniform ordered routing, independent private filters and actual two recorded bits are as in [32B](blur-proof.md). Conditional on all prior shared variables, the station now has up to six possible incident laws, one for each combination of arm and partner. At each station assume that any two laws differ by at most $d$ in total variation. No further message or setting-dependent response is permitted. This gives the same diameter bound on the conditional firing probabilities at that station. For the single-mode example it suffices that the **whole range** of log powers across these choices is at most .024 with independent uniform log power loss of width .12 and private random phase. Then $d=.2$. The coarser condition of matching mean powers remains insufficient.

Write $S=\Pr(\text{exactly one selected report})$, $C=\Pr(\text{both selected report})$. Use $Y_\alpha=S-\alpha C$ with $\alpha\ge0$. These are population means, estimated on all launches. Score zero if neither reports. For $\alpha=1$ [30O](../Absorption/shuffle-proof.md) derives the same active-pair objective before its additional penalty on inactive stations. Keep the other stations' full records separately here. The optical attenuation, the common-interval construction and the following vertex reduction are earlier project work.

## Sharp formula

At fixed hidden variables and address pair let the two firing probabilities be $p,q$. Conditional independence gives score $p+q-(2+\alpha)pq$ on average. Each station's probabilities fit in an interval $[b_i,b_i+d]$ with $0\le b_i\le1-d$. Affinity allows choosing each probability at an endpoint. Once endpoint choices are fixed the total is affine separately in each $b_i$, as no station appears twice on an edge. Thus low stations can use $0,d$ and high stations $1-d,1$. The maximum cross-type score is one. For two low or two high stations the four endpoint pairs give respectively

$$
f=\max\{d,2d-(2+\alpha)d^2\},\quad
g=\max\{-\alpha,d-\alpha(1-d),2(1-d)-(2+\alpha)(1-d)^2\}.
$$

Each edge can choose its endpoints independently, including in the two orientations. The ceiling is
$$
M(d,\alpha)=\max_{t=0,\ldots,4}
\frac{t(4-t)+\binom t2 g+\binom{4-t}2 f}{6}.
$$

A mixture over the common past cannot raise it. Equality needs only partner dependence. Take $t$ high stations and randomize their identities before assignment. For each endpoint on each edge independently prescribe its normal or slightly reduced power. At a fixed source brightness use full half-power for normal and multiply that half-power by $e^{-D}$ for reduced, dumping the difference locally before the private control. For $D=dW$ with $W=.12$, the low-power-only tail of the log loss has probability $d$ when reduced and zero otherwise. Low stations respond only on this tail. High stations respond except on it. Each edge can therefore attain its corner maximum, with the same settings for both orientations. The setup admits loss and a common prior plan for the router and receivers. A known router independent of that plan or exact lossless equality on every branch would further restrict this example.

At $\alpha=0$, $f=g=\max(d,2d(1-d))\le1$ and $t=2$ is optimal. Thus the ceiling is $(2+f)/3$. At $d=.2$ it is $.773333\ldots$, exceeding the 32B cutoff even with zero bias. The common two-role law in 32B forbids changing the input at fixed station and arm when the partner changes. Its plateau does not apply. For $\alpha=1$ the exact [30O formula](../Absorption/shuffle-proof.md#sharp-bound-from-the-four-site-geometry) gives .66 at .2. Here $f=.28,g=-.32$, again maximizing at two high stations. On either score the same two-high construction works. All selected-station marginals are one half after random permutation, independent of the partner. There is no need for a receiver to decode the partner's name.

## Does fine tuning earn anything?

At $d=.2$, for $0\le\alpha\le3$ the low score is $.32-.04\alpha$, thereafter .2. The high score is $.32-.64\alpha$ for all $\alpha\ge0$. Inserting these into the five cases gives
$$
M(.2,\alpha)=
\begin{cases}
(116-17\alpha)/150&0\le\alpha\le17/14,\\
.66-.02\alpha&17/14\le\alpha\le3,\\
.60&3\le\alpha .
\end{cases}
$$
For the specified source let $s=.7377751375871$, $c=.002915335105798$. The mean difference divided by the full score range is $(s-\alpha c-M)/(1+\alpha)$. On a piece with $M=A-B\alpha$ the derivative has sign $A+B-s-c$. It is positive only on the first piece, so the best choice by this metric alone is $17/14$. The normalized margin goes from .03743 for unit penalty to .04449. This ignores calibration and variance. The [optimized comparison](partner-opt.csv) is exploratory and was never used to change the primary decision. The unit penalty is simpler and meets the stated error targets.

[Checks](partner-data.csv) · [Score curve](partner-curve.csv) · [Stress tests](partner-stress.csv). Directly enumerate $2^4$ station types and $2^{12}$ endpoint assignments over six unordered edges. At fixed types both orientations have exactly the same independent maximization, so duplicating the reverse choices cannot change the optimum. A separate restricted enumeration with only two possible choices per station across all partners agrees with 32B for the singles score. Numerical maximization over the penalty on $[0,4]$ agrees within $10^{-6}$, with larger values covered analytically. Exact probability comparisons use $10^{-9}$.

## Instrument and precision

Use the [32A launch and gate controls](pair-proof.md#how-to-run-and-interpret-the-test) and [32B private optics](blur-proof.md#apparatus-and-statistics). The quantum comparator is a heralded number mixture with weights .02, .97, .01 at 0, 1, 2 photons and vacuum in the other splitter input. Total efficiency before random dimming is .80. The independent dark probability is .0001 per recovered 10 ns gate. The two local random losses use natural log power width .12. As in 32B take $A_i=.4 e^{-U_i}$, $F(x)=.02+.97x+.01x^2$, $k=.9999$. For $Z=k^2 E F(1-A_1-A_2)$ and $V=k E F(1-A_1)$, $s=2(V-Z)$ and $c=1-2V+Z$. The coherent comparator has $F(x)=e^{.99(x-1)}$. Only squared amplitudes, the number law and standard photodetection enter this prediction. Ordinary independent whole-particle routing at the specified number law gives the same prediction here.

Use the source, balance, dark, loss, recovery, timestamp and auxiliary channel controls cited above for all ordered pairs. The private controllers must be physically independent after conditioning on shared seeds. Characterize the entire conditional range at **one station over all partners and roles**. Merely bounding the distance of each arm from a nominal input by .2 can allow two actual laws .4 apart. Score all launches, even if an unselected site flashes. Also examine every station's marginal, including misses and arrival times, for partner or later-setting dependence. Any such dependence should first be checked for leakage or apparatus faults. Keep the wider controls even though this estimator uses only the selected sites. No hardware isolation or timing test was performed here.

At $n=16,384$ fresh independent launches the fixed one-sided decision is $\widehat Y_1>.70$. The score per trial lies in $[-1,1]$. For residual mean error bounded by .010, the maximum false rejection probability under the new family is at most $\exp[-n(.70-.010-.66)^2/2]<.000629$. The miss bound under the designated alternative is $\exp[-n(.7348598024813-.70-.010)^2/2]<.00633$. These conditional design bounds include neither unverified control assumptions nor the exploratory optimization. If treating both fresh 32B and 32C decisions as one family **under the common narrower null**, the sum of their size bounds is below .00063. Under the broader null the 32B decision has no size guarantee and is withdrawn. The wider research program contains many distinct exploratory comparisons. This is no global discovery-level significance statement.

* Increasing the conditional diameter to .33 raises the classical penalized ceiling to .7211. The cutoff fails under that enlarged family.
* At 10% pairs replacing singles, the expected penalized score is .70038, too small to guarantee detection. At 50% it is .54713. Use an independent source calibration or supply the entire uncertainty range.
* A single-photon-like count pattern alone does not establish intrinsic quantization. Correlated random controls, an unmodelled setting label or a hidden source of indivisible particles can each escape the stated classical model.

[Code](partner.py) integrates the source law with 20-point product Gauss quadrature then samples individual photons, losses and dark events independently. The classical controls instead flip local answers on actual optical tail draws and include any active noise in their response laws. Unselected stations get independent dark bits in all cases. The [aggregate](partner-test.csv), [ordered route](partner-routes.csv) and [station counts](partner-local.csv) include 16 aggregate outcomes, 192 route-conditioned outcomes and 192 station rates. All 400 fell inside simultaneous 99% binomial prediction ranges by the union bound, conditioning on route sizes for local checks. [Error budget](partner-design.csv).

**Decision.** Keep the old selected pair penalty for this broader comparison. The counting geometry ranks models with different conditional information. It has not fixed the mechanism for a discrete amount of action.
