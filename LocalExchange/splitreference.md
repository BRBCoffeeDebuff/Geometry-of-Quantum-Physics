# 83U · A single coincidence and the quarter bound

[Index](README.md) · [Prior work and test design](splitreference-protocol.md) · [Program](splitreference.py) · [Data](splitreference-data.csv) · [Score design](splitreference-score.md) · [Power](splitreference-trials.csv) · [Photon sums](splitreference-sums.csv) · [Sectors](splitreference-sectors.csv) · [Extensions](splitreference-joint.csv) · [Controls](splitreference-controls.csv) · [Failed rule](splitreference-naive.csv) · [Replay](README.md#replay)

**The useful event is a click in the weaker of two counters while the stronger one stays quiet.** Split the reference beam between them. Count that pattern when the signal detector also fires. If the same signal could give us both its direct report and a returning beam that cancels perfectly, the pattern should occur on at most a quarter of the tagged launches at a suitably chosen split.

The example with only 14% signal detection predicts **33.44%**. A finite version with 75,000 launches per setting and the detector assumptions below would reject the common explanation with probability about **99.95%**. This is a design calculation. No experiment has been performed.

![For a faint squeezed source the conditional pattern exceeds one quarter. Lower signal efficiency reduces how often it can be measured.](splitreference.png)

We changed the instrument. The [earlier experiment](halfsample.md) could reproduce all its data with a suitable common device. It put an extra counter on the returning bright beam. Here we move the extra counter to the original reference, giving new information about the signal-tagged launches. There is no contradiction between the conclusions. A detected pattern of this kind **alone** can also be produced by a separable source. Its strength comes from combining it with a cancellation test on other launches.

## The experiment in two settings

Randomly choose the setting independently of a fixed source producing one mode each for reference $R$ and signal $A$. As in [83R](pairlabel.md), the reference is isolated. The device acts on $A$ with no shared ancillary system or message from the source.

* **Direct setting.** Obtain a binary signal label. Call outcome one a tag. Its detector efficiency is untrusted. Send $R$ to two local on/off counters. A photon has effective probabilities $v=0.48$ to register at the stronger and $y-v=0.42$ at the weaker, leaving 0.10 missed. These probabilities include splitter fractions, losses and detector responses. Measure the number $U$ of tags and $K$ of tags accompanied by a click at just the weaker counter.
* **Return setting.** Send $A$ through the box, returning $B$. Use the intact reference. Monitor $c=\sqrt{1-\alpha}R-\sqrt\alpha B$, nominally $\alpha=0.20$. Record its number of hits $H$. Discard no launches in either setting. No bright tap, high-energy measurement or independent copies of an individual launch are needed.

The two direct counters can be simultaneous because they sample different outputs of a passive splitter with a vacuum auxiliary. A photon sent to one cannot also reach the other. A classical split of an existing detector log does not implement this measurement.

## Why one quarter?

Assume a common description. As in [83R](pairlabel.md), there must be a positive subnormalized state $\rho_1$ of $RB$ for the tagged group with trace $u=\Pr(\text{tag})$. It reproduces the direct reference statistics in that group and is bounded by the total returned state. Any separable original source allows this by labelling each term of a product mixture. A device that could implement both operations by one instrument also allows it. This is a mathematical test of a possible joint description, with no attempt to measure both on the same signal.

First neglect false clicks and assume $c$ exactly empty. Reverse the final splitter. For $n$ photons in the occupied port, a photon has probability $\alpha v$ to reach the strong direct counter and $\alpha y$ to reach either. The chance of the specified event is

$$
(1-\alpha v)^n-(1-\alpha y)^n .
$$

All off-diagonal contributions disappear because the measurement preserves total number. Set

$$
v_*=\frac{1-\sqrt{1-\alpha y}}{\alpha}=\frac{y}{1+\sqrt{1-\alpha y}} .
$$

At $v=v_*$ write $r=(1-\alpha v_*)^n$. The event probability is $r-r^2\le1/4$. Larger $v$ at fixed $y$ can only lower it. Every mixture obeys the same bound. The slight departure from equal splitting is essential to this argument. At $y=0.90,\alpha=0.20$ and an equal split, **seven** bright photons at exact cancellation already give 0.26748. The usual coherent-wave calculation would miss this case.

The simplest classical comparison is a pair of independent missed detections of probability $r$ on equal coherent beams. The chance of firing at only the chosen one is $r(1-r)$. Here the same parabola holds even for a definite bright photon number and an arbitrary compatible device because we changed the splitter. The geometric input is an overlap of two vacuum directions, realized as a no-click probability.

## A finite inequality that keeps every trial

Let $S$ denote the effect on $R$ for the weak-only pattern and $D$ the ideal vacuum projection on $c$. Assume the calibration implies

$$
0\le S\le 0.432 I,\qquad DSD\le 0.25002 D .
$$

One sufficient set of guarantees is $0<\alpha\le0.205$, $v\ge0.479$, $y\le0.91$ with $v\le y$, independent photon routing, number-diagonal threshold detection, and independent false-click probabilities at most $10^{-5}$ per reference counter. Indeed $v_*(0.205,0.91)<0.479$. On $k$ incoming reference photons the ideal effect is $(1-v)^k-(1-y)^k$. It vanishes for vacuum, is at most 0.431 at one, and is at most $0.521^2$ thereafter. False clicks change the probability by at most 0.00002. Binomial compression onto $D$ yields the second bound. These conditions require characterization across the admitted modes and brightness range. Checking single photons alone cannot exclude a failing detector model at high input.

The following elementary operator step avoids estimating several rare frequencies separately. For any $0\le S\le m I$ and $DSD\le pD$, if $p<b<m$, then

$$
S\le bI+\ell(I-D)\qquad
\text{whenever }\ell\ge\frac{b(m-b)}{b-p}.
$$

To verify, set $A=bI+\ell(I-D)$. The desired inequality is equivalent to $\|\sqrt S A^{-1}\sqrt S\|\le1$ by comparing the two products of $A^{-1/2}\sqrt S$ and its adjoint. Now $\|\sqrt S D\sqrt S\|=\|DSD\|\le p$ and

$$
\sqrt S A^{-1}\sqrt S=\frac{S+(\ell/b)\sqrt S D\sqrt S}{b+\ell}.
$$

The stated condition makes its norm at most one. With $b=0.28$ the sufficient coefficient is below 1.420. Use $\ell=1.5$.

Let $m_1=\Pr(\text{tag and weak only})$, and $\epsilon$ be the true return probability of nonvacuum at $c$. Taking the trace against $\rho_1$ gives

$$
m_1\le0.28u+1.5\epsilon .
$$

The entire dark-error allowance can be assigned to the tagged group. No independence of the error and the hypothetical tag is presumed. The actual hit probability $h$ satisfies $h\ge0.90\epsilon$ for a calibrated dark detector whose click effect dominates 0.90 times the nonvacuum projection. Thus $m_1-0.28u\le (5/3)h$. This is a linear bound with deliberate slack at perfect silence. The [failure of a linear correction](halfsample.md#a-linear-error-allowance-fails) there concerned retaining the exact zero-error boundary for a different observable.

## Fixed rejection rule

Use 75,000 independent attempts in each setting. Form the product

$$
L=1.144^K\,0.944^{U-K}\,(2/3)^H .
$$

Reject the common description when $L\ge100$. Evaluate in logs. For example, if there are 3,345 tags and one dark hit, at least 1,030 coincidences suffice. The design predicts about 1,119.

The expected factor per direct launch is $1+0.2(m_1-0.28u)$, counting all untagged attempts with factor one. The return expectation is $1-h/3$. Their product is bounded by $(1+h/3)(1-h/3)\le1$. Independence gives $\mathbb E L\le1$ under the null. Markov's inequality gives size at most 1% conditional on calibration. The [fixed score and statistical precedent](splitreference-score.md) were recorded before computing power. Repeated settings or alternative cuts selected after inspection would need a fresh error budget.

**What rejection means.** Under the common-source and local-device premises, the source is entangled and one instrument cannot perform both specified operations with those statistics. The direct label does not need a trusted interpretation as a photon. It may not receive the reference results or influence the reference path. A [hidden phase message](vacuumtap.md#ordinary-predictions-and-attempts-to-fool-the-test) from source to return device breaks the argument. A failed rejection is inconclusive. Neither outcome is a test against standard quantum mechanics.

## Optical prediction and the price of rare tags

Use the standard number-matched squeezed pair with geometric ratio $x=1/4$ and the [quantum-limited phase conjugator](darkprobe.md) with $\alpha=x/(1+x)$. Let the tag be produced by an on/off detector of nominal efficiency $z$. Without noise, the conditional probability of silence of the reference tested at sensitivity $w$ is

$$
F(w)=\frac{1-w}{(1+r w)(1+r' w)},\qquad
r=\frac{x}{1-x},\quad r'=\frac{x(1-z)}{1-x(1-z)} .
$$

This follows by weighting the geometric probability of $n$ with $1-(1-z)^n$ and summing, the [known heralded thermal difference](splitreference-protocol.md). The conditional event has probability $F(v)-F(y)$. For **every** $z>0$ at $v=0.48,y=0.90$, this is at least

$$
\frac{0.52}{(1+0.48/3)^2}-\frac{0.10}{1+0.90/3}>0.309 .
$$

Thus even the slack 0.28 is exceeded in the noiseless model. The tag rate $xz/(1-x+xz)$ tends to zero with $z$. At $z=0$ there are no ideal tags. A finite acquisition cannot test arbitrarily weak detection at fixed power. For $x=2/3$ the conditional rates need not even cross a quarter. The phenomenon is source dependent.

For independent false probability $f$ on every counter put $g(q)=(1-x)/(1-xq)$ and $J(w)=g(1-w)-(1-f)g((1-z)(1-w))$. Then $u=J(0)$ and $m_1=(1-f)J(v)-(1-f)^2J(y)$. Perfect cancellation gives $h=f$. At $z=0.14,f=10^{-5}$ this gives $u=0.044596$, $m_1=0.014914$, and an excess $m_1-0.28u-(5/3)h$ of about 0.00241 per attempt pair.

| Change from primary design | Calculated probability of rejection |
|---|---:|
| None | 99.95% |
| Signal sensitivity 5% | 74.85% |
| Reference strong-arm sensitivity 50%, same total | 82.86% |
| Constant relative phase error 0.03 radians | 97.41% |
| Constant relative phase error 0.06 radians | 7.37% |
| Independent Poisson background of 0.002 photons per dark gate before detection | Below 0.000004% |

The phase case uses leakage fraction $4\alpha(1-\alpha)\sin^2(\phi/2)$ of a thermal bright beam. Stabilize phase and temporal alignment with independent reference pulses. Verify losses, coincidences and dark-detector recovery on known inputs, and choose the routing independently of the pair. These are requirements on a proposed experiment. The power numbers are for fixed ideal settings including the specified errors, with no guarantee over all nuisance parameters.

## Checks and failed variants

Run `python3 -B LocalExchange/splitreference.py` with the [recorded environment](README.md#replay), seed 8321. The [power table](splitreference-trials.csv) sums over binomial tag and dark counts, then evaluates the conditional binomial tail for $K$, with omitted probability below $10^{-9}$. Independent simulations use 30,000 replicate acquisitions per row. They give 99.94% in the primary design. The comparison to explicit photon sums reaches $10^{-8}$ by cutoff 256. Sector tests exponentiate rotations and check the largest eigenvalue of the operator difference. Arbitrary compatible branches are tested separately.

* At $v=0.36,y=0.90$ seven bright photons with a constant tag and perfect darkness yield 0.3434. The wrong reference split can fake an exclusion. At equal splitting a compatible state already beats the ideal quarter rule. Neither is inside the assumed calibration.
* A source emitting $|1,1\rangle$ on a quarter of launches and vacuum otherwise, with a box returning vacuum, can give a weak-only rate of 42% on ideal tags. Its dark exit is nonempty on 20% of attempts. Omitting the return check would falsely incriminate this separable example.
* [Separate binomial endpoints](splitreference-naive.csv) for the earlier square-root argument at illustrative adverse three-standard-deviation counts leave a negative gap even at 100,000 per setting. That approach lost much of the value of recording a single coincidence. No optimality is claimed for the new test.

The geometry offers an actual simplification. Two effective transmissions satisfy a square relation and give one raw pattern a quarter bound. The derivation continues to assume bosonic number states and the rule connecting probabilities to clicks. It supplies neither a new unit of action nor a reason for an individual outcome.
