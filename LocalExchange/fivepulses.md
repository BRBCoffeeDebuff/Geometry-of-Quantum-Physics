# 79D · Five reference pulses for one chosen input

[Index](README.md) · [Prior work and test design](fivepulses-protocol.md) · [Program](fivepulses.py) · [Data](fivepulses-data.csv) · [References](fivepulses-bank.csv) · [Averages](fivepulses-average.csv) · [Controls](fivepulses-controls.csv) · [Blind spot](fivepulses-blind.csv) · [Samples](fivepulses-samples.csv) · [Sizes](fivepulses-trials.csv) · [Replay](README.md#replay)

**We can compare a chosen pulse with just five reference pulses.** Three are the same two colors at equal strength, separated by a third of a beat cycle. The other two trade some of the first color for the second. A balanced mixer and a quarter-cycle wait change one of these last two into the other.

Choose one target input. Use a coin to prepare pulses from either of two lists. Each list has the same mean position on the sphere of wave settings. If a detector event has nearly the same frequency on the lists, we get a direct bound on the error in a prediction for **that input**. The oscillations that defeated the [fixed-wait inference](onewait.md) need no special treatment.

![Five fixed settings and a target. The multiplier taking an error between the two lists to an error in a reconstructed probability is at most about 1.71.](fivepulses.png)

There is an important change of question. We now put the pulse we want to understand into the test itself. The reference settings stay fixed. To infer a universal probability law we still need a premise applying to every target, or further physics constraining the detector between tests.

## A worked example

On [the two-mode sphere](turnthepair.md#what-has-to-be-assumed), take three equatorial dots at angles $0,120,240$ degrees. Choose a target opposite the first dot. In list A, use the target three times in four and the first dot the remaining time. In list B choose either of the other two dots with equal chances. The average position of either list is halfway from the center toward the target.

Try a nonlinear event rate of $.5+.3\cos(3\phi)$ on the equator. It gives .8 on all three dots and .2 on the target. List A then gives .35 and list B gives .8. The gap is **.45**. In a numerical run of 100,000 independent pulses per list the gap was .45046. For the ordinary one-photon law the exact gap vanishes whatever common binary effect we choose. A classical device using the same probability rule passes too.

## How time averaging found the prescription

Use $n=(r\cos\phi,r\sin\phi,z)$ with $r=\sqrt{1-z^2}$. Write $F_z(\phi)$ for the event probability and $g(z)$ for its circular mean. Assume one fixed apparatus at one total action, blind to global phase and to the list or internal coin beyond the selected pulse. The following integral derivation needs bounded measurable rates. The finite test below only needs rates on the actual inputs.

Consider the [79A identity](closepulse.md#one-precise-mixture-test) with a main pair consisting of $n$ and a uniformly delayed partner on the same latitude. Average the **unnormalized** discrepancy, multiplying each list difference by $1+s$ where $s$ is the half-chord length. The direction of the chord toward $n$ has equatorial angle $\phi+\gamma$ with $\gamma$ uniform on $[-\pi/2,\pi/2]$ and $s=r\cos\gamma$. This follows by writing the partner azimuth as $\phi+2\gamma+\pi$. The two opposite auxiliary terms together therefore give the first angular harmonic. The average defect is
$$
 F_z(\phi)-g(z)-2r\int_0^{2\pi}\cos(t-\phi)F_0(t)\,\frac{dt}{2\pi}.
$$
For the [meridian input](onewait.md) use a quarter turn about the first axis and apply the same private uniform phase shift to every type of pulse before measuring. The heights of the main pair are $z,0$ and the auxiliary heights are $\pm a$ with $a=1/\sqrt2$. The average defect is
$$
 g(z)-g(0)-\frac{z}{2a}[g(a)-g(-a)].
$$
Adding eliminates the entire unknown function $g(z)$. The sum is the target rate minus an affine prediction using only the equatorial mean, its two first harmonic coefficients and a single height difference. Errors in this sum are not amplified by arbitrarily many iterations of a nearly repeating turn.

**What can be discretized?** On affine rates, the three equatorial points integrate the required products exactly because orders one and two average to zero. Two elevated points with the same transverse coordinates give the exact height difference. On arbitrary rates these replacements can change the answer. In the nonlinear example the equatorial mean changes from .5 to .8. Thus discretization gives a **new test** with the same geometry, not a numerical estimate of unknown continuous averages.

## Five references and two actual lists

Let $e_j=(\cos(2\pi j/3),\sin(2\pi j/3),0)$ for $j=0,1,2$. Take $v_\pm=(0,\sqrt{1-a^2},\pm a)$ with $0<a\le1$. The quarter-turn version uses $a=1/\sqrt2$. With a 1 GHz beat, the equatorial separation is a wait of one third ns. A wait of .25 ns conjugated by the balanced mixer carries $v_-$ to $v_+$. Choosing other heights changes that rotation. Precise two-color mixing requires an external phase reference and control of energy exchange.

The reference coefficients for a target $n=(x,y,z)$ are
$$
 w_j=\frac{1+2 n\cdot e_j}{3},\qquad w_\pm=\pm\frac{z}{2a}.
$$
They sum to one. Their weighted vector sum is $n$, since the three equatorial vectors sum to zero and their outer products sum to $3/2$ times the equatorial projector. Define the affine prediction
$$
 Lf(n)=\sum_i w_i(n) f(n_i)
$$
over the five named references $n_i$. No assumption about $f$ besides a common response is used to form this expression. In general $Lf$ can lie outside the probability interval.

Turn all negative coefficients into ordinary probabilities. Put $t=\sum_i(-w_i)_+$. Prepare

* **A**, the target with weight one and every negative reference with weight $-w_i$,
* **B**, every positive reference with weight $w_i$.

Divide both lists by $1+t$. The mean vectors and hence mean coherence matrices agree. For their actual event rates,
$$
 \boxed{f(n)-Lf(n)=(1+t)(p_A-p_B).}
$$
Standard quantum theory gives zero on the right by linearity. Operational agreement supplies this conclusion only for the events tested. It is a premise about the response, not an explanation of why the mixture is physically indistinguishable.

## Worst error multiplier for this construction

At most one equatorial coefficient is negative because the sum of two equatorial vectors has norm one. Its negative part is at most $(2r-1)_+/3$. With $\beta=1/(2a)$ we have
$$
 t\le\beta |z|+(2r-1)_+/3\le\beta.
$$
Indeed for $r>1/2$ the expression is at most $\sqrt{\beta^2+4/9}-1/3\le\beta$ because $\beta\ge1/2$. At either pole equality holds. This is also unavoidable **when the two elevated coefficients must sum to zero**, as they do in the separate height-difference prescription. Their difference must then supply all of the height. We have not proved optimality over arbitrary reference sets or over all decompositions on these five points.

Thus if the two rates agree to $\delta$, the prediction error is at most $\eta=(1+\beta)\delta$. The multiplier is at most $1+1/\sqrt2$ for the quarter-turn version and $1.5$ when the elevated inputs are the poles. If each measured reference rate has separate error at most $u$, allow an additional $(1+2\beta)u$, since $\sum|w_i|=1+2t$. Agreement for every target gives this uniform estimate without continuity. Four equally spaced phases also reconstruct the geometry, while two opposite phases miss one component entirely.

## How much of the Born law follows?

If the equality is exact for every target, $f=Lf$ is affine. Opposite polar rates one and zero again force $f=(1+z)/2$ by the probability range. There is no proof of a physical cause of those calibrations.

If $|f-Lf|\le\eta$ everywhere and the two polar rates are within $e$ of the required extremes, put $Lf=A+b\cdot n$. Then $|b|\le.5+\eta$ from the full range and $b_z\ge.5-e-\eta$ from the poles. Provided $e+\eta\le.5$, the transverse norm is at most $\sqrt{(2\eta+e)(1-e)}$. The axial part differs from the ideal line by at most $e+\eta$ by interpolation. Consequently
$$
 |f(n)-(1+z)/2|\le 2\eta+e+r\sqrt{(2\eta+e)(1-e)}.
$$
This distinction between a reconstructed probability and a particular ideal detector matters. A detector axis tilted so its pole error is $e$ can have equatorial error $\sqrt{e(1-e)}$ and **zero** list defect. Even with exact poles, clip the function $(1+z)/2+x\sqrt{\eta(1+\eta)}$ to $[0,1]$. For sufficiently small $\eta$ no reference is clipped. Its affine reconstruction is the unclipped function. The clipping costs at most $\eta$ everywhere while the error at $x=1$ is $\sqrt{\eta(1+\eta)}$. A uniform linear estimate from the pole checks alone would be false.

## Readout, checks and decision

For one target fixed before taking data, a departure $|f-Lf|\ge .10$ guarantees an absolute list gap of at least .05857864 for the quarter-turn construction. Assume independent launches and a separately justified bound of .005 on systematic error in the signed list gap. Randomize the order, record the chosen pulse and flag including every missed launch, and independently check the coin probabilities, waveform, timing and recipe isolation. With 12,884 launches per list, a gap above .02928932 in magnitude is a possible rejection rule for equality. For $N$ independent observations in each list Hoeffding gives $2\exp[-N(.02928932-.005)^2]<.001$ after rounding the threshold as shown. The alternative has the same one-sided margin up to rounding. A null result can constrain the stated departure at that target. These are sizing calculations only, conditional on the bias bound. Additional targets require their own simultaneous error calculation. No laboratory decision has been added.

Run **python3 LocalExchange/fivepulses.py** in the [recorded environment](README.md#replay), seed 79004. Direct complex rotations and coherence matrices on 20,000 random targets plus the six coordinate directions agree within $2\times10^{-14}$ for three and four phases at the specified heights and the extra .49 height. The two-phase control misses by .5 in a matrix entry. The [integral check](fivepulses-average.csv) separates phase quadrature from the discrete test. Order 8 was insufficient. Orders 24 and 72 agree with the integral formula below $10^{-10}$. Twelve [simulated list comparisons](fivepulses-samples.csv) agree within .0037. A [single changed input](fivepulses-blind.csv) outside the tested set leaves all observations unchanged.

The stable per-target test removes unlimited sensitivity to the *comparison error* but still relies on preparing the intended states. A small optical misalignment can be visible to a sharp reader. The linear coefficients also have the character of ordinary tomography. The next question is what must fail if the observed probability hides a predetermined single answer for each input.
