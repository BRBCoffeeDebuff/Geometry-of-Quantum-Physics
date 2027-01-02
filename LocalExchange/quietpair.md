# 78B · What blank trials tell us

[Index](README.md) · [Prior work and test design](quietpair-protocol.md) · [Program](quietpair.py) · [Data](quietpair-data.csv) · [Weights](quietpair-weights.csv) · [Mixtures](quietpair-mixtures.csv) · [Mesh](quietpair-mesh.csv) · [Sampling](quietpair-samples.csv) · [Controls](quietpair-controls.csv) · [Trials](quietpair-trials.csv) · [Replay](README.md#replay)

**A wave can avoid lighting two counters together by getting dimmer. Then it must sometimes leave all three dark.** Under the uniform three-port rotation and identical thresholds of [78A](threeports.md), those two kinds of failure have a sharp tradeoff.

Let $Z$ be the probability of a blank gate and $M$ that of two or more marks in one gate. The entire region is
$$
 Z\ge0,\quad M\ge0,\quad Z+M\le1,\qquad
 \boxed{2\sqrt Z+\sqrt{3M}\ge1.}
$$
With no multiple marks, at least **one launch in four** must be blank. At 82% single-photon detection efficiency, ideal quantum theory gives 18% blank and no multiples. The single-mark rate alone is below the previous six-in-seven ceiling. Counting **which** failures occurred recovers the comparison.

![Lower edge of the allowed blank rate and the expected penalty for counting every multiple and a random fraction of blanks](quietpair.png)

The dotted line at left is tangent to the boundary for the planned score. At right a very high penalty for a blank can erase the contrast. Keep the original weights even if another setting in the diagnostic scan looks better.

## Shorter proof of the three-port limit

Keep the [full assumptions and clipped triangle decomposition of 78A](threeports.md). Any incident coherence matrix is allowed. Each shape in the mixture has a uniform area law on shares $y_i\ge0$ summing to one, clipped at $y_i\le1-r$ where $0\le r\le1/2$. A scalar matrix gives only blanks or triples. The repeated high eigenvalue case is the inverted simplex, equivalently the clipped triangle at $r=1/2$ after normalization.

First use the uncut triangle. With common threshold fraction $1/3\le t\le1/2$ the blank event is the central inverted triangle and a multiple occurs in one of three disjoint small triangles. Their relative areas are
$$
 Z_0=(3t-1)^2,\qquad M_0=3(1-2t)^2.
$$
The sum of scaled side lengths is $2\sqrt{Z_0}+\sqrt{3M_0}=1$.

Clipping off the three corners retains the entire blank triangle, since $t\le1/2\le1-r$. In a removed corner either smaller coordinate exceeds $t$ on an area $(r-t)_+^2$ relative to the original triangle. Thus
$$
 Z_r=\frac{Z_0}{1-3r^2}\ge Z_0,\qquad
 M_r=\frac{M_0-6(r-t)_+^2}{1-3r^2}\ge M_0.
$$
The last inequality follows from $(r-t)_+\le r(1-2t)$ for $r\le1/2$. Below a third, $M$ can only increase from at least $1/3$. Above a half, $Z$ can only increase from at least $1/4$. This includes thresholds outside the share range. Concavity of the square root preserves the bound upon mixing shapes, sources, thresholds or histories. Cauchy–Schwarz now gives $1\le7(Z+M)$, reproving the earlier limit in one line.

**Sufficiency.** The curve for the uncut triangle runs from $(0,1/3)$ to $(1/4,0)$. It is realized at fixed unit threshold by a rank-one field of action $1/t$. For a given $M\le1/3$ one may mix the corresponding boundary point with a mixture of vacuum and a pulse always lighting all three counters at that same average $M$. This fills the vertical interval up to $Z=1-M$. Above $M=1/3$ mix the endpoint $(0,1/3)$ with all-three pulses and vacuum. A sufficiently large isotropic matrix always gives three marks. The [example decompositions](quietpair-mixtures.csv) use these ingredients. This classifies the two pooled probabilities, not all angular correlations or how doubles split from triples.

**Consequences.** At photon efficiency $\eta\le.75$, mixing the $t=1/2$ wave with vacuum reproduces $(Z,M)=(1-\eta,0)$ exactly. For $\eta>.75$ ideal records lie outside the region. The distinction depends on deterministic equal thresholds in the wave law. Ordinary Poisson photodetection of classical fields obeys different [known click inequalities](quietpair-protocol.md).

## A decision that retains zeros

Assign a penalty of one to any multiple mark. On each blank, use an independent one-in-five random choice to assign one penalty. Award zero penalties otherwise. Log the coin and raw outcomes on every scheduled launch. The randomization makes the final statistic binary. More generally, for blank probability of penalty $w>0$,
$$
 wZ+M\ \ge\ \frac{w}{4+3w},
$$
by weighted Cauchy–Schwarz. Equality occurs at $t=(2+w)/(4+3w)$ on the uncut triangle. The example $w=.20$ gives $t=11/23$, $Z=100/529$, $M=3/529$ and a minimum penalty probability $1/23$.

Use a single photon, any three-path state, and .82 end-to-end reporting probability with no ideal coincidences. The ideal penalty probability is .036. Allow .001 harmful-event probability conditional on each past, including source and gate failures. The wave lower bound is $1/23-.001$ and the reference upper bound is .037. **Reject the specified threshold response at 1,575 or fewer penalties in 40,000 scheduled launches.** [Exact binomial tails](quietpair-trials.csv) give sampling risk .000975 or less plus .001 joint calibration risk, with conditional power .99393 or better. As in [77J](blankchoice.md) a conditional bound suffices. For the planned decisions from 77S through 78B the sum of allocated risks is at most .018, excluding diagnostic variations.

Use a common gate covering all paths. Independently check the [randomization and threshold requirements](threeports.md), photon efficiency, dark marks, multiple incoming photons, afterpulses, recovery, crosstalk, and simultaneous registration across outputs. The new fault premise is much tighter than in 78A. In particular .82 efficiency in the photon comparison does not mean we may arbitrarily lose 18% of threshold reports in the wave model. The two detector laws must each be specified from incident field to observed record. Those calibrations have not been demonstrated.

[Broken control](quietpair-controls.csv). Suppressing one report from each double at the best single-mark setting of 78A changes $(Z,M)$ from $(4/49,3/49)$ to $(4/49,0)$. The penalty falls to .01633, well below the photon expectation. A veto in ordinary electronics is sufficient to fake a violation. No trial should be conditioned away.

## Checks

Run **python3 LocalExchange/quietpair.py** in the [replay environment](README.md#replay), seed 78002. An independent calculation intersects the interlacing polytope with each mark pattern by enumerating vertices and computing volumes. The [350 tests](quietpair-data.csv) include spectra very close to repeated levels, and the analytic boundary is recovered to $10^{-8}$ or better. At [409,600 equal-area cells](quietpair-mesh.csv) the error on the registered penalty was below .00000026. [Direct unitary propagation](quietpair-samples.csv) with 262,144 matrices per setting checks probabilities separately. The setting samples share matrices. Empirical square-root expressions can dip below one due to sampling. They are not the decision statistic. The 100,000 simulated batches at the wave minimum gave .00119 rejections against .000975 theoretically, a difference of about 2.2 Monte Carlo standard errors. Use the exact tail.

The two side lengths give a simpler explanation and a stronger readout than the sole-mark ceiling. They do not explain why a detector reacts at a common level or pays a fixed amount. A pressing experimental issue is whether a small fixed threshold mismatch can be defeated by changing the controls.
