# 64A · What did the meter keep on a quiet trial?

[Index](README.md) · [Prior work and test design](pairedmark-protocol.md) · [Program](pairedmark.py) · [Data](pairedmark-data.csv) · [Tail cutoff](pairedmark-steps.csv) · [Trials](pairedmark-trials.csv) · [Replay](README.md#replay)

Two meters can have the same count histogram and the same deposit histogram, with the same mean gain, while only half their underlying events coincide. Looking at the deposit **when the counter stays quiet** can expose the difference.

Once the counting statistics are independently calibrated as Poisson, we need only a yes or no flag on the trials where the deposit is read. Under the joint splitting assumptions, four bounded averages at one pulse strength are enough to test a fixed payment. No derivative at zero intensity is needed.

![The unit model and half-shared model have the same total scores but give different scores on quiet launches](pairedmark.png)

## What must be available

Keep [63Z's wave domain](clusters.md). Take a count $N$ with Poisson mean $\mu=\lambda A>0$ calibrated separately, and measure a finite nonnegative amount $Y$ retained by a meter in the same launch. Use action units, or energy divided by an independently fixed receiver frequency when such a single oscillator is appropriate. Allow $Y$ to be continuous. Require **joint** convolution of $(N,Y)$ through the one-delay split, time and boost invariance of this joint law and zero readings on a blank. A separate experiment on each marginal does not establish joint convolution.

For each $0\le z\le1,s\ge0$, require the weak-field estimate in [63Z](clusters.md) on the expectation of $z^N e^{-sY}$, with constants allowed to depend on $z,s$ and the compact band. This permits a deterministic continuous drift, which total variation on the joint law would exclude. The deposit is a scalar under the assumed observer change. A laboratory energy receiver need not have this property. No assumption of finite mean or additivity of deposits **inside** a meter is made.

## The information carried by one quiet bit

Write $M_A(z,s)=\mathbb E[z^N e^{-sY}]$, with $0^0=1$. The weak-pulse logarithm argument of [63Z](clusters.md) applies separately to each score and gives $M_A(z,s)=\exp[-A c(z,s)]$. In particular these are convolution semigroups in action. Define two directly accessible scores
$$
 R_s=M_A(1,s),\qquad Q_s=M_A(0,s)=\mathbb E[\mathbf1_{N=0}e^{-sY}].
$$
Both averages include **all** launches. We claim that
$$
 M_A(z,s)=U_A(s)\exp[\mu(z h(s)-1)],\quad
 U_A(s)=e^\mu Q_s,\qquad h(s)=\frac{\log(R_s/Q_s)}{\mu}. \tag{1}
$$
Here $U_A$ is the transform of an independent nonnegative background $B_A$ with the law of $Y$ conditional on zero counts, and $h$ is the transform of one fixed nonnegative random payment $J$. Thus in distribution
$$
 (N,Y)=\left(N,B_A+\sum_{i=1}^N J_i\right),
$$
where the $J_i$ are independent copies, independent also of the count and background. This is a statistical representation. There is no assertion about labels on microscopic transitions.

**Proof.** For a smaller action $b$, let $h_b(s)$ be the conditional expectation of $e^{-sY}$ given one count. The probability of at least two is $O(b^2)$ by the calibrated count law, regardless of how much is retained. Therefore
$$
 M_b(z,s)-M_b(0,s)=z\lambda b e^{-\lambda b}h_b(s)+O(b^2).
$$
Set $z=1$, divide by $b$ and take $b\downarrow0$. The left divided by $b$ tends to $c(0,s)-c(1,s)$, proving convergence to the claimed $h(s)$ for the conditional transform. It is continuous at zero and equals one there by the formula at any fixed $A>0$. Thus it is a probability transform. For example, any weak subsequential limit on the compactification $[0,\infty]$ has those transforms for $s>0$ and cannot put mass at infinity by continuity at zero. Uniqueness follows by the moments of $e^{-J}$ on $[0,1]$. Now use the expansion for every $z$ to obtain $c(0,s)-c(z,s)=z\lambda h(s)$, proving (1). The expression for $U_A$ follows by conditioning. The factorization constructs the asserted independent representation and determines the joint law. This is the [usual independent jump decomposition](pairedmark-protocol.md) in an elementary special case.

## Four averages and their limitations

Choose $s>0$ in inverse payment units and a target $d>0$ specified in advance. At one positive action measure $Q_s,R_s,Q_{2s},R_{2s}$. Then

* $e^\mu Q_s=1$ forces $B_A=0$ almost surely by nonnegativity. Since $\log U_A$ scales with $A$, the conclusion holds at every action.
* $h(2s)-h(s)^2=\operatorname{Var}(e^{-sJ})$. If zero then $J$ is constant. Its value is $d$ if $h(s)=e^{-sd}$.

Together these conditions are necessary and sufficient for $Y=dN$ almost surely at every input in the model. If background vanishes at the first score then $Q_{2s}$ is redundant. Measuring it checks consistency. If the target is unspecified, the data determine $d=-\log h(s)/s$. This calibrates a scale. It cannot predict the universal value of a quantum.

A nonasymptotic way to report a near miss uses $a>0$. Each payment outside $[d-a,d+a]$ differs in transformed value by at least $e^{-sd}(1-e^{-sa})$. Thus
$$
 \Pr(|J-d|>a)\le
 \frac{h(2s)-2e^{-sd}h(s)+e^{-2sd}}{e^{-2sd}(1-e^{-sa})^2},
 \qquad
 \Pr(B_A\ge a)\le\frac{1-U_A(s)}{1-e^{-sa}} .
$$
Propagate simultaneous score and rate intervals before forming these bounds. A small error in a bounded score does not bound the mean size of rare large payments.

## An exact false friend

Let $X,C,V$ be independent Poisson variables of mean $\mu/2$. Compare $N=Y$ in unit payments with $N=X+C,\ Y=V+C$. Both models have identical complete marginal laws for every input, both obey the split test, and the latter has a positive probability of silent deposits. For it $B_A=V$ and each $J$ is Bernoulli with probability $1/2$. This common component construction is [known](pairedmark-protocol.md). The joint quiet test makes its effect visible.

| Model at $\mu=A=1$, $s=\log 2$ | $R_s$ | $Q_s$ | $R_{2s}$ | $Q_{2s}$ |
|---|---:|---:|---:|---:|
| Unit payment | 0.60653 | 0.36788 | 0.47237 | 0.36788 |
| Zero or two equally | 0.68729 | 0.36788 | 0.62578 | 0.36788 |
| Unit plus silent drift $A/4$ | 0.51003 | 0.30935 | 0.33401 | 0.26013 |
| Half shared | 0.60653 | 0.28650 | 0.47237 | 0.25284 |
| Uniform on $[0,2]$ | 0.63192 | 0.36788 | 0.51589 | 0.36788 |

The last, first and second rows have identical mean payment. In an idealized quantum comparison each coherent excitation can produce a mark and transfer a calibrated amount to an oscillator with the rest balanced by an explicit reservoir. Different stochastic gains or an independent silent port give ordinary alternatives. A classical Poisson receiver with the same gain statistics gives the same table. The shared model could use two additional Poisson streams. A common mean alone cannot select an energy accounting model.

## Replay and test

Run **python3 -B pairedmark.py**. [Conditional sums](pairedmark-data.csv) over latent counts and a direct gain integral agree with the exponential model to $10^{-9}$ at the final [tail cutoff](pairedmark-steps.csv). The [sampling check](pairedmark-trials.csv) used seed 64001 with 80,000 launches per primary model and maximum error below 0.003. No physical trials were run.

A matched apparatus would need a nondestructive copy of the quiet flag and an independently calibrated measurement of the retained total. Verify blank, background, dark tags, pulse grouping, recovery, readout back action, signal saturation and absolute conversion to the intended units. Log invalids and losses explicitly, keep the launch denominator and allow for their effect in the error budget. At 80,000 independent launches, a discrepancy over 0.015 in any of four bounded scores, with at most 0.005 systematic bias per score, has family sampling risk at most $8e^{-16}$ for a specified row. This presumes a separate count calibration and an actual joint record. If only an energy receiver is available for a pulse with several frequencies, treating all energy as a scalar action payment is precisely the next assumption to examine.
