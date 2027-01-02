# 73S · What can one lit counter be hiding?

[Index](README.md) · [Prior work and test design](splitreceipt-protocol.md) · [Program](splitreceipt.py) · [Data](splitreceipt-data.csv) · [Tensor checks](splitreceipt-checks.csv) · [Angles](splitreceipt-angles.csv) · [Power](splitreceipt-power.csv) · [Trials](splitreceipt-trials.csv) · [Replay](README.md#replay)

**Split a receiving port equally among four lamps.** Suppose that per 10,000 launches, on average 5,696 light one lamp and 96 light several. How much extra absorption could those 5,696 solitary flashes conceal?

Two photons reaching the four absorbers share a lamp one quarter of the time and split up three quarters of the time. A third photon makes it still harder for them all to hide in one lamp. In the model below, 96 coincidences therefore allow at most 32 extra absorbed photons hidden in the sole flashes on average per 10,000 launches. The mean per sole flash is at most **1.00562**. We need no limit on incident brightness.

![The hardest number of photons changes with imbalance. An extra input can allow all light to enter one counter, breaking a claimed balanced bound.](splitreceipt.png)

The [previous counterexample](equalclick.md) let a wave reach one lamp directly. The splitter changes how light can reach the absorbers. The result concerns average absorption when just one lamp lights. It leaves individual trials and the unrestricted mean open.

## A geometric criterion

Use a passive linear receiver with m disjoint monitored absorbers at fixed frequency. Model loss into other modes **before** absorption. A lamp reports whether its absorber took at least one photon during the gate. Assume no dark events, blind absorption or dead gates initially. Let K count all photons absorbed by the monitored parts, S denote the event of one lit lamp and C two or more lit lamps. Count a triple only once. Allow arbitrary photon statistics and entangled internal modes within the admitted inputs.

Let T be the one-photon amplitude map from those inputs into the monitored outputs, a nonzero contraction. Let $\mathcal M=\overline{\operatorname{ran}T}$ be the accessible detected subspace and $P_j$ the orthogonal projections onto the lamp subspaces. Put
$$
 g=\max_j\sup_{Tv\ne0}\frac{\|P_jTv\|^2}{\|Tv\|^2}
   =\max_j\left\|P_j|_{\mathcal M}\right\|^2.
$$
Thus $g=\cos^2\theta$ for the smallest angle between the detected subspace and any lamp. The angle is between **waveforms**. In infinite dimension g may equal one even without an exact aligning vector.

**Claim.** A finite B satisfying
$$
 \mathbb E[(K-1){\bf1}_S]\le B\,\Pr(C)
$$
for every source exists exactly when $g<1$. Then $B=g/(1-g)=\cot^2\theta$ suffices and for $\Pr(S)>0$,
$$
 1\le\mathbb E[K\mid S]\le1+B\,\frac{\Pr(C)}{\Pr(S)}.
$$
The excess term also bounds $\Pr(K\ge2\mid S)$. The smallest achievable constant over receiver designs with $m\ge2$ lamps is $1/(m-1)$. The general B need not be the best for an unbalanced design.

### Why the angle is enough

Condition mathematically on $K=k$. The survivors occupy the symmetric part of $\mathcal M^{\otimes k}$. Indeed, each input creation operator maps to a sum of a detected creation in $\mathcal M$ and a lost creation. Expand products and trace over losses. The property extends from finite superpositions to mixtures and limits.

Compress the projections to $\mathcal M$ to obtain effects $0\le E_j\le gI$ with $\sum E_j=I$. For $k\ge1$ the effect of all absorptions occurring at a single lamp satisfies
$$
 \sum_j E_j^{\otimes k}\le
 g^{k-1}\sum_j E_j\otimes I^{\otimes(k-1)}=g^{k-1}I .
$$
No common eigenbasis or independent photon statistics are needed. Thus the sole probability $s_k$ given k obeys $s_k\le g^{k-1}$. For $k\ge2$, $(1/g)^{k-1}\ge1+(k-1)(1/g-1)$ gives
$$
 (k-1)s_k\le\frac{g}{1-g}(1-s_k).
$$
The excess at zero or one is zero. Sum nonnegative terms over k, even if $\mathbb E K$ is infinite.

**Necessity.** If $g=1$, choose an accessible waveform placing at least $1-\epsilon$ of the detected intensity in one lamp. Send a coherent pulse scaled to detected mean L. The independent Poisson output counts give $\Pr(C)\le\epsilon L$. The expected excess from that lamp with all others quiet is at least $e^{-\epsilon L}((1-\epsilon)L-1)$. Choosing $\epsilon<L^{-2}$ and increasing L defeats any finite B and any fixed upper limit on the conditional mean. Input power may be large in weakly transmitted directions. Each example requires only finite power.

**Optimal design.** Put two photons in any one input waveform with positive transmission. Conditional on their joint survival the lamp probabilities $p_j$ give $s_2=\sum p_j^2\ge1/m$. With fewer survivors both excess and coincidence vanish. Therefore $B\ge1/(m-1)$. Sending equal copies of each admitted amplitude to m outputs with amplitude factor $1/\sqrt m$ gives $g=1/m$ even with common upstream attenuation. It reaches the lower limit. Compare the [known optical reductions](splitreceipt-protocol.md).

### How it can fail

* A 90/10 splitter has two-photon excess per coincidence 4.556. Five photons give 5.768, since $s_k=.9^k+.1^k$. Calibrating a universal coefficient on pairs alone fails. The safe bound is 9. [Asymmetry scan](splitreceipt-angles.csv)
* Opening all inputs of a unitary splitter admits the inverse image of a single output, so $g=1$ even if every input basis probe illuminates the outputs equally. Test coherent combinations including relative phases. A finite scan cannot exclude untested modes without a physical restriction.
* Direct an independent bright field into a thermally connected blind absorber. The same records can then hide arbitrarily high total heating. The theorem covers **only the monitored absorbers**. Readout inefficiency after absorption, upstream losses and electronics require separate energy balances.

## Instrument and rejection test

Use four equal arms with unused inputs in vacuum. Verify the transfers and absorption efficiencies across admitted polarizations and pulse shapes independently. In finite dimension check $T^\dagger P_j T\le .26\,T^\dagger T$ for each j including error on dim directions. Test empty gates, detector recovery and crosstalk. Keep all records in a fixed time window. To challenge the prediction add an energy flag H on S when the same absorber took at least two quanta. Calibrate it using a separate energy standard.

With 28% vacuum, 70% singles, 2% pairs and independent .80 survival, silence, sole and coincidence have probabilities .4208, .5696 and .0096. The expected excess is .0032 per launch and the balanced bound is saturated. A coherent pulse of mean one gives independent Poisson detections of mean .20 per counter, hence .44933, .39793 and .15274. Classical waves with Poisson counting predict the same coherent control.

Set $B=.26/.74$. Reject the joint model if the empirical mean of $\mathbf1_H-B\mathbf1_C$ exceeds
$$
 .0005+(1+B)\sqrt{\log(1000)/(2n)}.
$$
The conditional systematic allowance .0005 must include overreporting H and losing coincidences. It is a design requirement. Hoeffding gives level .001. With all surviving photons directed to one lamp, the population score is .0128. At 300,000 launches the threshold is .00509, so [power is at least .999](splitreceipt-power.csv) even allowing adverse bias. In [simulation](splitreceipt-trials.csv) the extra-input score was .01250 and the balanced score was negative. Other designs and sizes are diagnostics.

The plotted lamp-only limits use $r=.0005+\sqrt{\log(2000)/(2n)}$ with .0005 allowances on each rate. Insert the observed C frequency plus r and S frequency minus r if the denominator remains positive. This separate simultaneous .999 calculation gives 1.00849 in the balanced simulation. The simulated actual mean is a diagnostic with no distribution-free error bar.

The [code](splitreceipt.py) compares 210 mask updates with binomial sums through 128 photons, then 96 direct tensor experiments with loss, complex random inputs and noncommuting effects. Errors are below $4.3\times10^{-14}$. [Tensor checks](splitreceipt-checks.csv) · [Occupations](splitreceipt-data.csv). No experiment was conducted.

**Decision.** A subspace angle limits how much excess absorption one flash can hide. The simplest design needs four equal arms and two measured rates. Multiplying absorbed count by $\hbar$ to get action still assumes a fixed action per photon. The rates do not establish that premise.
