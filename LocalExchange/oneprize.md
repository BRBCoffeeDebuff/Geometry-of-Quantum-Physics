# 64E · One score for the count and the energy together

[Index](README.md) · [Prior work and test design](oneprize-protocol.md) · [Program](oneprize.py) · [Data](oneprize-data.csv) · [Mesh](oneprize-steps.csv) · [Rate scan](oneprize-series.csv) · [Replay](README.md#replay)

An instrument can fool the [shape comparison](logmatch.md) if energy arrives independently of the counts. Imagine a counter that consumes no signal energy and a continuous flow that always delivers one energy unit to a reservoir. Its single-count readings fall right at the peak of the desired pattern. **It scores even higher than the desired meter.**

There is a correction. Charge the instrument a penalty for energy recorded when the counter stays quiet. For the example below, attaining the highest possible corrected score fixes the ideal count and energy statistics for the entire class of pulses. We do not assume a Poisson count law, the rate, or absence of silent transfer in this result.

![The unpenalized reward favors the wrong instrument. Suppressing the quiet readings defeats the corrected score too](oneprize.png)

This is a conditional certification test. The mathematics supplies no reason that nature must maximize the score.

## Setup and object of the test

Keep [64B's joint convolution through one delay, blank, time and scale responses and weak-field score bounds](colorcost.md). Counts are finite nonnegative integers, and true energy is finite and nonnegative. **Drop the Poisson assumption.** Require the count and energy to be genuine joint readings with the same interpretation on all launches. Distinguish zero, one and more than one report accurately. Measure energy $Y=E e^\xi$, with the same independent log error on quiet and counted trials, and zero mapped to zero. These are still strong assumptions.

Use the two-band reference pulse and energy template $F$ in [64D](logmatch.md), independently chosen action $d=1$, reference angular frequency one, and independent log error uniform on $[-0.02,0.02]$. Give $F$ the argument of **linear measured energy**. It is zero at zero and is the trapezoidal template evaluated at $\log Y$ elsewhere. It lies in $[0,1]$ and has a global Lipschitz constant $L=e^{0.12}/0.04$ in inverse energy units, by differentiating on the ramps. Let $k=K(0)=14/15$ be the mean score at perfect alignment on a genuine one-count event.

On every launch define
$$
 S=\mathbf1_{N=1} F(Y)-2\mathbf1_{N=0}\min(1,LY).
$$
Then
$$
 \boxed{\mathbb E S\le k/e=0.3433541\ldots}
$$
Equality forces the following for every admitted input $f$, with reference action $A_*$.

* The count is Poisson with mean $A(f)/A_*$.
* No energy is recorded independently of the count in the representation.
* The true joint law is that obtained by drawing one frequency independently per count with probabilities $dA_f/A(f)$ and adding energies $d\omega$ per count, where $d$ denotes the prescribed amount of action. Blank has no counts and no energy.

Conversely these laws attain equality on the reference pulse. The scale $A_*$ enters by specifying the launch for the test. The target $d$ enters through the template. If one additionally requires equality of the mean recorded and mean incident energy with no external payment, then $d=A_*$ follows by comparing $d\int\omega\,dA_f/A_*$ with $\int\omega\,dA_f$. This fixes their ratio, leaving the absolute action scale unexplained.

## Recover just the needed part of the joint law

The [63Z](clusters.md) proof uses only the weak-field bound for each generating-function argument separately. It gives count groups of rates $\lambda_i$ per action, sum $\lambda<\infty$. At a fixed pulse the group mean is $\mu=\lambda A$ and write $r=\lambda_1/\lambda$ for the single fraction if $\lambda>0$. In particular
$$
 P_0=e^{-\mu},\qquad P_1=\mu r e^{-\mu}.
$$
If $\lambda=0$, the score is nonpositive.

The interval and rectangle steps of [64B](colorcost.md) hold for each joint score. At zero energy parameter replace $\lambda(1-z)$ by $\sum_i\lambda_i(1-z^i)$ there. The same shrinking-interval limit produces a convolution semigroup of marked laws in the reference action variable $u$ at unit frequency. Write its transforms as $\exp[-u\psi_z(q)]$.

For any fixed $q\ge0$, $-\psi_z(q)$ is analytic in $z$ near zero by taking the local log of the unit-action generating function, whose constant coefficient is positive. If $\lambda_1>0$ then
$$
 \frac{-\partial_z\psi_z(q)|_{z=0}}{\lambda_1}=h_1(q)
$$
is the conditional energy transform for **one** count at unit frequency, divided by the conditional transform for **zero** counts. Indeed the derivative of the log generating function at zero equals the ratio of its one and zero coefficients. The count probability ratio is $u\lambda_1$. This transform ratio is independent of $u$. As $u\downarrow0$, the zero-count conditional transform tends to one. Consequently $h_1$ is a probability transform by continuity at the origin, as in 64A. Call its nonnegative action variable $J$.

For a general pulse, the one-to-zero coefficient ratio of the joint transform equals $\lambda_1\int h_1(s\omega)dA_f$. One may differentiate the integrated exponent from the right. For the unit-action law on a compact range of $s\omega$ the zero coefficient has positive minimum by continuity and the higher terms are bounded by $z$ for $0<z<1$, so the log difference quotients are uniformly bounded. Dividing by $\lambda_1 A$ gives the following conditional laws,
$$
 E\mid N=0\ \sim B,\qquad E\mid N=1\ \sim B+J\Omega ,
$$
where independent variables suffice, $B$ has the quiet energy law and $\Omega$ has distribution $dA_f/A$. No ordering of actual events has been inferred. When $\lambda_1=0$ the positive term in the score vanishes.

## Bound and equality

Write $m=\mathbb E\min(1,L B e^\xi)$ and $v=\mathbb E F(J\Omega e^\xi)$. The matched profile gives $v\le k$, with equality just at $J=d$ almost surely. Couple the counted and quiet laws using the same $B,\xi$. The increase in the one-count term from adding the background is at most $\min(1,L B e^\xi)$ pointwise. Therefore
$$
 \mathbb E S\le e^{-\mu}\{\mu r v-(2-\mu r)m\}. \tag{1}
$$
If $\mu\ge2$, the cruder bound $\mathbb E S\le\mu e^{-\mu}\le2e^{-2}<k/e$ suffices. Otherwise (1) gives the result from $\mu e^{-\mu}\le1/e$. Equality needs $\mu=1,r=1,v=k,m=0$. Thus all larger groups have zero rate, $J=d$ and $B=0$. The no-background conclusion holds on all inputs since a nonzero background exponent at unit frequency would give positive loss of the quiet transform at every positive argument. The count law is now simple Poisson and (1) of [64B](colorcost.md) fixes all joint totals. The [classical single-count maximum](oneprize-protocol.md) is established. It is the combination with the energy comparison that does the additional work here.

## How stable is this conclusion?

Let a lower limit on the true score be $s_0=k/e-\epsilon>2e^{-2}$. Then $\mu<2$ and $\mu e^{-\mu}\ge s_0/k$. Let $u<2$ be the larger root of $u e^{-u}=s_0/k$. From (1) and $\mu r e^{-\mu}\ge s_0/k$,
$$
 1-r\le\epsilon/s_0,\qquad m\le\epsilon e^u/(2-u),\qquad
 \Pr(|\log(J/d)|\ge0.12)\le2\epsilon/s_0 .
$$
Zero belongs to the last bad set. The last inequality uses the half-peak gap in 64D and refers to the distribution for **single groups**. At $\epsilon=0.02$, $0.692<\mu<1.388$, at most 6.19% of groups are multiple, $m<0.131$ and at most 12.38% of single-group payments lie outside tolerance. The background bound controls a clipped response. Rare enormously large groups or energies can still dominate unbounded moments.

## Controls, calibration and computation

| Model on the reference pulse | Reward alone | Corrected mean |
|---|---:|---:|
| Target | 0.34335 | 0.34335 |
| 30% double groups | 0.24035 | 0.24035 |
| Shifted by a band | 0.17168 | 0.17168 |
| Energy one regardless of count, zero payment on marks | 0.36788 | −0.36788 |
| Target plus 0.001 silent energy | 0.34344 | 0.32270 |
| Suppress the quiet energy readings of the fourth row | 0.36788 | 0.36788 |

The last control violates the common energy-readout assumption. An erasure on a quiet trial now **can** increase the score. Treat missing negative terms pessimistically for a lower bound, even charging the full penalty of two when the flag or quiet energy is unavailable. Require calibration independent of the counter, including blank subtraction, false singles, response saturation, recovery, timing, unit conversion and external energy supply. Reject the ideal law for a discrepancy above 0.02 with total systematic error bounded by 0.005. With 300,000 independent launches per model, $S\in[-2,1]$ gives family sampling risk at most $16e^{-15}$ over eight comparisons. The near-equality inference uses a lower confidence limit after these allowances.

Run **python3 -B oneprize.py**. [Integrated and simulated results](oneprize-data.csv) include group means 0.4 and 3 and use seed 64005. Maximum sampling discrepancy was below 0.00224. A [two-dimensional midpoint integration](oneprize-steps.csv) missed the $10^{-8}$ requirement at 4,096 points per coordinate. At 8,192 it agrees with integration of the trapezoid primitive within $7\times10^{-9}$. The [rate scan](oneprize-series.csv) is deterministic.

Ordinary coherent counting with complete calorimetry in calibrated units attains this bound. An engineered classical random receiver can implement the same joint law if a sufficient source of energy is available. A pulse with a strict, deterministic per-launch energy budget presents a different question.
