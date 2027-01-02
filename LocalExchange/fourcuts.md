# 86P · Four cuts in one strip

[Index](README.md) · [Prior work and test design](fourcuts-protocol.md) · [Program](fourcuts.py) · [Data](fourcuts-data.csv) · [Synthetic tests](fourcuts-trials.csv) · [Power](fourcuts-power.csv) · [Linear feasibility](fourcuts-checks.csv) · [Replay](README.md#replay)

Imagine cutting a strip into pieces. Two counters can share which piece was chosen and then use their own private positions in it. A clean split with no double report requires a cut somewhere between the amount reserved for the left counter and the amount left over by the right. Sometimes one cut can serve two settings. Four separated required cuts mean at least five pieces.

![Four separated intervals for the cuts and four exact four-piece solutions when one setting is removed.](fourcuts.png)

The picture is compulsory for a whole class of detectors, even ones whose internal workings look nothing like a strip. At 95% efficiency the useful fractions reaching A are **16.84%, 38.95%, 61.05% and 83.16%**. Remove any one and four shared instructions can reproduce every ideal record at the remaining settings. With all four, a [noisy simulation](fourcuts-data.csv) still excludes four instructions under the stated assumptions.

## Exact reduction for zero doubles

Use the [86N](fewthresholds.md) conditional independence model. At each shared label A responds monotonically as its power rises. Allow arbitrary responses at B. For finite ordered settings let $A_i$ be nondecreasing and $0\le B_i\le1-A_i$. All probabilities include all gates. Draw the closed intervals

$$
I_i=[A_i,1-B_i].
$$

Discard intervals containing 0 or 1. Let $r$ be the largest number of remaining pairwise disjoint intervals. **The least possible number of positive label weights is exactly $r+1$.** If B is also required to respond monotonically, add the necessary condition that $B_i$ be nonincreasing. The formula is unchanged.

* At zero double rate, for each label either A or B must have conditional firing probability zero. The sets of labels on which A has positive probability are nested. Order the labels by first activation. At each setting the cumulative weight of the active prefix is at least $A_i$ and at most $1-B_i$. Only $K-1$ internal cumulative weights exist for $K$ labels.
* By the interval theorem credited in the [screen](fourcuts-protocol.md), $r$ points suffice. Take the smallest right endpoint and discard every interval it hits. Repeat. The intervals furnishing the successive endpoints are disjoint, which proves optimality, including ties at an endpoint.
* Partition the unit strip at the selected points. Sample the piece according to length, then private uniform positions within it. Accept A below $A_i$ and B above $1-B_i$. No piece crosses both boundaries strictly, so the joint rate vanishes. The construction respects both required marginal curves and their respective order whenever prescribed.

For a one-photon input and empty other arm with matched efficiency $\eta$, every interval has length $h=1-\eta$. To exclude $K$ labels requires at least $K$ settings. To place $K$ intervals with equal free gaps, including the outside edges, use

$$
g=\frac{1-Kh}{K+1},\qquad
p_i=\frac{g+(i-1)(g+h)}{\eta},\quad i=1,\ldots,K .
$$

This maximizes the smallest free gap by summing their lengths. It works exactly when $g>0$. At equality, touching intervals can share a boundary, and [86N](fewthresholds.md) already reproduces the whole continuum with $K$ labels. This optimality concerns the **zero-double target** and the gap criterion. It does not claim minimum sample size.

## Allowing both missed and double reports

Let $s,d,c$ denote the probabilities of A alone, neither and both. For a fixed $0<t<1$ order labels by the first setting where the conditional A probability $a$ exceeds $t$. The cumulative weight $W$ of those labels at each setting must satisfy

$$
s-\frac{t}{1-t}d\ \le W\le\ s+d+c/t.
$$

On labels with $a\le t$, $a(1-b)\le t(1-a)(1-b)/(1-t)$ for conditional B probability $b$. On the other labels, the total B contribution is at most $c/t$ because $ab\ge tb$. Combine with $P(\text{B silent})=s+d$. This proves the bounds. The same threshold is used across settings to ensure nesting. It is a device in the proof and requires no experimental conditioning. The broadened ranges give a sufficient rejection rule. Overlap alone does not prove feasibility.

## Counts, errors and a counterexample

Use the [86O](ninecuts.md) one-plus-pair benchmark, independent dark probabilities and the same timing, power-order, independent reset and bias requirements. Each record has a fixed binary outcome per arm. The [program](fourcuts.py) propagates each photon to A, B or loss and combines reports by logical OR. Standard single-photon optics gives zero ideal doubles before these errors. A shared continuous threshold with suitable losses can do the same.

* Randomize order at fixed totals and use 10,000 independent identically distributed gates per setting. Use $t=1/3$. For the four settings form 16 one-sided exact binomial bounds, lower and upper for $s$, upper for $d,c$, each at tail .01/16. Widen by .001 per field for independently controlled residual bias. Reject only if all four enlarged intervals are strictly internal and separated in order. This controls the family error regardless of within-table dependencies.
* Seed 8616. The primary [trial](fourcuts-trials.csv) has 19 double reports in 40,000 gates and still leaves a minimum gap of 0.0791. For [power](fourcuts-power.csv), take adverse binomial count quantiles at .01/16 each, even moving each benchmark probability by .001 against the test. Apply the same confidence bounds and bias allowances. The guaranteed gap is 0.0235, sufficient for 99% power under those assumptions. The bound fails to assure this at 5,000 gates per setting. At 75% efficiency the simulated test is inconclusive, as it should be.
* Run **python3 -B fourcuts.py** in a disposable copy. The [feasibility search](fourcuts-checks.csv) enumerates sets of first-activation times and solves linear constraints for weights and both response masses, forcing B silent after A activates on a label. Labels with a common activation time can be combined since their firing supports never conflict. It agrees in all 56 cases, including endpoint contacts and irregular B, at $10^{-8}$. A further 4,000 randomized checks verify the rounding inequality.
* If conditional monotonicity fails, even four separated singleton intervals at $1/7,2/7,3/7,4/7$ can be served by **three** labels. Use weights $1,2,4$ divided by seven and let A read the corresponding digit of the setting index in binary. B takes the complement. The apparent exclusions would be spurious.

**Assessment.** The strip gives a shorter measurement design than fitting a whole response curve. It leaves the physical origin and resolution of the common information open. Next allow nonmonotone responses and change the actual apparatus to include controlled attenuation.
