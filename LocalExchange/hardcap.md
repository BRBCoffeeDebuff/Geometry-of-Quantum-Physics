# 64F · A fixed budget leaves no fluctuating energy

[Index](README.md) · [Prior work and test design](hardcap-protocol.md) · [Program](hardcap.py) · [Data](hardcap-data.csv) · [Mesh](hardcap-steps.csv) · [Delay tree](hardcap-tree.csv) · [Replay](README.md#replay)

Give every launch exactly the energy in the classical pulse. Allow the meter to retain any fraction. Can it retain a **random** amount while preserving the statistics of an independent split at every stage?

No. The finer the splitting, the smaller the possible fluctuations in the sum. The conclusion needs no assumptions about the frequency preferences of a detector or the distribution of counts. There is an important alternative. A source can itself fluctuate from launch to launch, even at fixed mean power. That distinction already matters for ordinary coherent states.

![Clamping the recorded energy removes a large tail. Independent splitting reduces the largest possible variance, while a shared random fraction survives](hardcap.png)

## A hard budget removes the variance

Let $C(f)=c\|f\|^2$ be an upper bound on energy available to a meter on a given input field, with a fixed finite $c>0$. Its true retained energy $Y_f$ obeys $0\le Y_f\le C(f)$ every time. Impose only
$$
 \operatorname{Var}Y_f=\operatorname{Var}Y_{m_+ f}+\operatorname{Var}Y_{m_- f}
$$
for one [nonzero delay](onepath.md) on the input and all its descendants. This follows from the independent convolution law. A source of additional energy whose capacity stays constant as the pulse becomes arbitrarily weak is outside the stated premise.

At depth $n$ let $w_j=C(f_j)/C(f)$ for each path on a nonzero pulse and $R_n=\sum_j w_j^2$. The $w_j$ sum to one. Since a variable in $[0,b]$ has variance at most $b^2/4$ by comparison to the midpoint,
$$
 \operatorname{Var}Y_f/C(f)^2\le R_n/4\le \max_j w_j/4 .
$$
The last quantity tends to zero. Each leaf energy is bounded by the integral of the initial spectral energy times $\max(p,1-p)^n$, where $p=\cos^2(\omega\tau/2)$. Use dominated convergence as in [63Z](clusters.md). A spectrum with atoms at exact transmission or reflection frequencies can break this last step. Thus on the field domain the energy is deterministic. The retained amount need not equal all available energy.

This proof dispenses with both scale covariance and the [known obstruction for bounded infinitely divisible laws](hardcap-protocol.md). The descendants need not have identical shapes or identically distributed readings. It uses only a second moment and a cap for every descendant. It does not require physical construction of an infinitely deep tree.

**Finite version.** Allow an absolute variance error at each node of at most $\epsilon$ times that node's squared cap. Recursion gives
$$
 \frac{\operatorname{Var}Y_f}{C(f)^2}\le R_n/4+\epsilon\sum_{\ell=0}^{n-1}R_\ell .
$$
On the reference pulse, at depth 16, $\epsilon=0.001$ gives 0.00291 for delay 0.8 and 0.04260 for delay 1. The latter almost transmits one band entirely into a single path. The bound needs an actual estimate of the node errors. Two independent trials give the bounded variance score $(Y-Y')^2/(2C^2)$ with range $[0,1/2]$. Estimating its mean to 0.0005 with two-sided error risk 0.01 at a single profile by Hoeffding alone takes about 2.65 million pairs. A whole tree requires a simultaneous error budget. The simpler tail measurement below avoids that burden.

**Failure control.** Let all simultaneous outputs share one fair binary variable, keeping everything or nothing together. The output sum now matches the original variable on every launch, even though its normalized variance is $1/4$. The covariance terms are precisely what the independent-split test excludes.

## Energy the fixed pulse cannot supply

Use the [64E ideal joint law](oneprize.md) at unit action with unit payment. Counts in the two log bands are independent Poisson variables of mean $1/2$ in its frequency representation. Write $m=\sinh(0.1)/0.1$. Lower and higher energies have means $m$ and $em$ per relevant mark. The incident mean is $(1+e)m/2=1.86224$. This is a mean in the coherent-state preparation. Interpreting it as the exact supply per pulse makes a different physical hypothesis.

Give the fixed-budget model a more generous allowance $B=2.25$. Even the lowest high-band mark costs more, as do three low marks. Any two low marks fit. Hence
$$
 \Pr(E>B)=1-e^{-1}(1+1/2+1/8)=0.402196\ldots .
$$
This is the least total variation discrepancy of any capped joint law from the target. The event gives the lower bound and clamping the total to $B$ with the counts unchanged attains it as a statistical modification. It need not respect the delay law.

If a reserve can be used, its mean **gross** contribution per launch must be at least $\mathbb E(E-B)_+$. This is attained as a bookkeeping rule by supplying precisely each excess. It excludes implementation and reset costs. There is no finite maximum reserve for exact reproduction, and unused energy on earlier trials cannot be assumed available for free. For this cap
$$
 \mathbb E(E-B)_+=\frac{1+e}{2}m-\frac{3m}{4e}-B\Pr(E>B)=0.68093\ldots .
$$
At the mean-energy cap, two low marks may or may not fit. Integrating the second log frequency up to $\log(B-e^x)$ clipped to its support gives exceedance 0.44631 and mean excess 0.84341. These calculations apply the [earlier reserve argument](../OpticalStates/reserve-proof.md) to continuous energy for one source. They do not assert a need for a hidden battery in a coherent-state experiment.

## Instrument, simulations and limit

Use an independently calibrated calorimeter with multiplicative error bounded by $e^{\pm0.02}$. For the conservative allowance the energy threshold **2.32** still separates any high mark or at least three low marks from the remaining outcomes. Indeed $2e^{0.12}<2.32<e^{0.88}$, $3e^{-0.12}>2.32$, and $2.25e^{0.02}<2.32$. No accurate color identification is needed. The ideal coherent preparation gives 40.22% above threshold, a strict cap gives zero and a powered random emulator can give the full 40.22%.

Keep all launches and independently bound source fluctuations, reserve and bias energy, clipping, calorimeter efficiency, leakage, missed and spurious events. At 20,000 independent launches a discrepancy over 0.03 with total systematic allowance 0.01 has two-sided sampling risk at most $2e^{-16}$ per specified prediction. Without the hard supply premise the tail does not disprove a classical stochastic source. Conversely a quantum state with a strict upper energy cutoff would not be the stipulated coherent input.

Run **python3 -B hardcap.py**. [Tail integrals and 200,000 simulated launches](hardcap-data.csv) use seed 64006, with simulated conservative exceedance 0.40115 and standard error about 0.0030 for the mean excess. [Mesh refinement](hardcap-steps.csv) and the [grouped versus explicit delay paths](hardcap-tree.csv) passed $10^{-8}$ at the scheduled comparisons. The hard clamp sacrifices the independent split identity. A stochastic incident field may be a less artificial escape. Its behavior on **different delay settings** is the next issue.
