# 81P · Four pairs of intersecting chords

[Index](README.md) · [Prior work and test design](fourtilts-protocol.md) · [Program](fourtilts.py) · [Data](fourtilts-data.csv) · [Mixtures](fourtilts-mixtures.csv) · [Counterexamples](fourtilts-extremes.csv) · [Trials](fourtilts-trials.csv) · [Replay](README.md#replay)

Take two recipes for preparing light. One draws at random from two points on a circle. The other uses two different points. The lines joining each pair cross, and we set the odds so that both recipes average to the crossing point. **Can a fixed instrument tell the recipes apart?**

For the ordinary qubit the answer is no. For a classical wave with enough light to determine each polarization, the answer can be yes. We can use this difference to test how an instrument produces a number between zero and one. At 5% average error on the two calibration poles, one familiar comparison at the center allows **40%** middle readings. Four specially chosen comparisons give **25⅓%**, exactly the [qubit limit](pursemeter.md), even if we start with completely arbitrary response laws. This result applies at the chosen calibration point.

![Four pairs of intersecting chords and the probability allowed after omitting each comparison](fourtilts.png)

The circle is in polarization **state space**. North and south are the calibration inputs. The right-hand point is the balanced probe. The four new points are labelled by numbers we will assign to readings. Every cross in the picture can be made by two private lotteries. In the green example one lottery uses north with probability $7/9$ and south otherwise. The other uses the probe with probability $28/81$ and the green point otherwise. Compare how often the two recipes produce the green label. The [recipe table](fourtilts-mixtures.csv) gives all the odds.

## What the center misses

Assume just a stable distribution of $Q\in[0,1]$ per input and ordinary averaging over independent lotteries. Write $P_+,P_-,P_x,P_y$ for the two poles and the opposite balanced inputs, $C=\mathbb E_+Q-\mathbb E_-Q=1-2d$ with $0\le C\le1$. Let $B=[a,1-a]$ for $0<a\le1/2$.

If $P_++P_-=P_x+P_y$ then $P_x(B)\le\min(1,2d/a)$. Each bit of band mass in the pole laws costs at least $a$ of pole error. For $d\le a/2$ put $d/a$ of each pole's mass on the nearest band edge, the rest on its correct endpoint. Allocate all band mass to $x$, filling both balanced laws symmetrically with endpoint mass. For $d\ge a/2$ mix the construction at $d=a/2$ with all inputs reporting half. Thus the center result is tight. The ideal $d=0$ is special.

## Four finite comparisons

Choose $0<t\le1$ **before** the run. Let $u=1-2a$. Given $r=2Q-1$, assign a label $w\in\{-1,1,-u,u\}$. Inside $B$ use the two inner labels, otherwise the outer pair. In the chosen pair $\pm v$ the probability for the positive label is $(1+r/v)/2$. For coincident zero labels use equal weights. Write these assignment probabilities as $g_w(Q)$, which can be scored directly without a random draw. They sum to one and have

$$
 \sum w g_w=r,\qquad
 \sum w^2 g_w=1-(1-u^2)\mathbf1_B.
$$

This rule includes the band edges. No reading is dropped. In coordinates $(X,Z)$ use $(0,\pm1)$ and $(1,0)$ for the original three points. Add

$$
 b_w=\frac{(w^2-t^2,-2tw)}{w^2+t^2}.
$$

Each lies on the circle. Form the signed combination of laws

$$
 L_w=t(t-w)P_+ + t(t+w)P_- + (w^2-t^2)P_x -(w^2+t^2)P_{b_w}.
$$

The coefficients sum to zero and annihilate both coordinates. Put the negative terms with signs reversed in recipe A and the positive terms in B, dividing both by the positive coefficient sum $H_w$. This is precisely the chord construction. Zero coefficients, duplicate points and repeated zero labels can be merged. No $y$ preparation is needed here.

Test only whether the expectation of $g_w$ is equal in these two recipes. Write $D_w$ for the expectation in A minus B and $H=\sum H_w$. Integrate each $g_w$ against $L_w$ and sum. The first three terms give $t^2-2t C+1-(1-u^2)P_x(B)$. Thus we have an exact identity

$$
 2t C+(1-u^2)P_x(B)-1-t^2
 +\sum_w (w^2+t^2)\mathbb E_{b_w}g_w
 =\sum_w H_w D_w.
$$

The extra sum on the left is nonnegative. Four equalities suffice, as does just a nonpositive weighted difference. If $D_w\le e_w$, the excess over the line is at most $\sum H_w e_w$. This accounts for imperfect mixtures without inferring equality from a nonsignificant result. An affine qubit measurement automatically gives $D_w=0$. Positive operators, hidden-state distributions, remote coordination and global linearity were unnecessary in the identity.

At contrast $C=t$ the resulting bound is the sharp qubit curve, attained by the [four-value meter](pursemeter.md). Away from this point the line costs $(C-t)^2/(1-u^2)$ in probability before clipping at one. At $t=.90$, $a=.25$ and $C=.85$, even matching **all** bins in each mixture permits .373333 in the linear program, above the qubit cap .37. One finite design does not enforce the entire curve. Choosing $t$ after looking at the results would change the physical preparations.

## How the checks fail

The program separately optimizes nonnegative probabilities at each input, with one normalization per input and a fixed pole contrast. It compares matching the chosen scalar, matching every bin, and omitting each check. Four possible readings suffice to exhibit the failures. The 33-point grid also agreed at the registered matched contrasts. With all four checks, $a=.25,t=C=.90$, the maximum is $19/75$. In the primary case exact rational arithmetic verified feasible counterexamples from the [optimizer](fourtilts-extremes.csv).

| Removed label, keeping the other three | Attainable with full distributions matched | Attainable with just the designated scores matched |
|---|---:|---:|
| Either outer label | $81/280$ | $3/10$ |
| Either inner label | $19/35$ | $1$ |

These examples establish that no member of **this set** can simply be deleted at the primary point. The center comparison is a separate design. The extreme tables need not correspond to positive qubit measurements.

## One blind comparison

For the primary design $H=7.04$. Randomize A versus B and choose the comparison index with probabilities $H_w/H$, independently of that choice. Conceal the recipe, comparison and preparation from the receiver. Score $g_w$ after recording the meter. The one difference $\bar D$ between arms estimates $\sum H_w D_w/H$. The conventional prediction is zero. The label-aware intensity dial $Q=(1+Z)/2$ predicts .106534, two independent copies with their mean binary reading give .072863. Direct simulations with 400,000 starts per arm gave .106651 and .073113. An input-independent noise mixture preserves zero. The score has no units and no interpretation as transferred energy without a calibrated actuator.

With $n=4{,}000$ independent starts per arm the one-sided .01 Hoeffding threshold is $\sqrt{\log(100)/n}=.03394$ to rounding. Even the two-copy effect exceeds twice that margin in the absence of systematic errors. Reject equal recipes for the designated weighted score only if the lower bound exceeds the independently allowed preparation and instrument error. Use zero for an ambiguous A score and one for an ambiguous B score, or extremize over the entire calibration interval including possible label changes at band edges. Check private randomization, pulse shape, stray modes, source drift, multiphoton contamination, time tags and misses. For trusted trace-distance bounds on each recipe from the common state add the two arm bounds with the same comparison weights. A receiver-side difference in this **local** switch is not evidence of remote signalling. Implementing the mixtures by remote steering would require the [extra tag and conditional-preparation checks](../Fields/steering-proof.md).

## Assessment

Classical mixing plus four measured equalities replace a global structural assumption for one noisy prediction. The usual positive-operator proof is shorter if one already trusts it. Neither calculation explains the unit built into $Q$. Run `python3 -B LocalExchange/fourtilts.py` with the [recorded environment](README.md#replay). Next allow two separately measured, unbounded nonnegative energies.
