# 73I · Reverse the memory before the meter answers

[Index](README.md) · [Prior work and test design](earlyreturn-protocol.md) · [Program](earlyreturn.py) · [Data](earlyreturn-data.csv) · [Circuits](earlyreturn-circuits.csv) · [Delayed meter](earlyreturn-later.csv) · [Power](earlyreturn-power.csv) · [Trials](earlyreturn-trials.csv) · [Replay](README.md#replay)

**Stop the interaction at a chosen time. Check the light that already left and the equipment that could still emit light.** On other launches, give the memory a fresh copy of the specified empty state and reverse the interaction immediately. A separate meter can keep working on the outgoing side for as long as its protocol allows.

If the complete outgoing side matches that state 90% of the time, the reversed memory has to return an entangled pair at least **81%** of the time. If the separate meter accepts 93% of launches by a fixed deadline, at least **74.7%** of all launches must both pass the pair test and get a timely acceptance. The operations can take place in either order.

![Watching only the light can greatly overpredict the return. A delayed meter reduces the number of joint events, while the unconditional recovery stays fixed.](earlyreturn.png)

This avoids estimating the [last arrival or the mean delay](lastarrival.md). It works by changing the experiment. We now require access to whatever can still emit, a clean separation from the memory, and the ability to reverse the interaction up to that separation. We predict recovery at that time. We cannot certify that no light will ever be emitted.

## What belongs on each side

Fix time t before the measurements. Use [73F's unitary write](blankmode.md), now denoted $U_t$, with the receiver M initially independent of a uniform input code. At t assign **everything** to one of two sides.

* M is the part we can keep intact and reverse. A later detector cannot act on M or on the reference partner.
* P consists of earlier emitted modes A and residual apparatus S, including any still propagating modes and other records outside M. Its reference state is $|\phi\rangle=|0_A\rangle|s_0\rangle$. The state of S must be specified, including all hidden degeneracy relevant to reversal. Merely measuring zero energy can leave many possibilities.

Require ordinary unitary access to the prefix $U_t$ and its inverse with a compatible replacement for the whole P. Include any auxiliary spaces needed for the inverse. No entropy or energy cost of building that inverse is inferred. Let G be the reduced state of P and $a=\langle\phi|G|\phi\rangle$. For the full test, send half of a maximally entangled pair into $U_t$. Prepare a fresh $\phi$ for the inverse with M, and test for the original pair. Preserve the actual P for its own meter. No signal from that meter is required to decide whether to attempt reversal.

### Detection can be later

Let $\mathcal L$ be any subsequent channel acting only on P with independent auxiliaries, and H the effect for an accepted report by the deadline. Late and missing reports count as failures. Include any local interventions in the channel. The effective acceptance test at t is
$$
 E=\mathcal L^*(H),\qquad 0\le E\le I,\qquad p=\operatorname{Tr}(G E).
$$
If a sequence has no explicit terminal system, a bounded positive functional for the selected record gives the same effect. The laboratory test uses a finite deadline.

The inverse on M and a fresh P, including its test with the reference, acts on systems disjoint from the actual P. The two operations commute on the joint state, even when the systems are entangled. Moving the acceptance measurement earlier in the probability calculation gives [73F](blankmode.md) exactly. Thus with $P_{\rm both}$ denoting the probability per launch of **both** tests and F the probability of Bell return ignoring the meter,
$$
 \boxed{P_{\rm both}\ge a\max(0,a+p-1),\qquad F\ge a^2.}
$$
The second bound follows by setting $E=I$. Both are simultaneously attained in the qubit construction below. Ignoring late reports in the second calculation means summing over all outcomes, including silence. Selecting only launches with reports would change the statistic.

A reader might combine $F\ge a^2$ and p using the elementary intersection bound $P_{\rm both}\ge a^2+p-1$. At .90 and .93 that gives .74. The joint state calculation gives .747. A conventional quantum calculation needs only commuting local operations and the overlap estimate. There is no need for a physical future boundary condition. No change in the later local meter can alter the unconditional earlier F.

### Calibrate without waiting

On a separate ensemble with uniform random code inputs, check both A and S. Suppose the respective alarm effects satisfy
$$
 C_A\ge\eta_A(I-|0_A\rangle\langle0_A|),\qquad
 C_S\ge\eta_S(I-|s_0\rangle\langle s_0|).
$$
These are operator bounds on the allowed input spaces. A list of individual basis efficiencies alone need not imply them. For independent local measurements, the combined alarm effect is $I-(I-C_A)\otimes(I-C_S)$. Bound both silence effects from above and take their tensor product. The resulting diagonal comparison on the four reference and orthogonal sectors gives
$$
 c=\Pr(\text{either alarm})\ge\min(\eta_A,\eta_S)(1-a).
$$
Both devices can fire. Count a double only once. No independence of the two physical states was used. The [short randomized gate](movinggate.md) can supply the early-field efficiency averaged over independent settings. A zero response on either side destroys the uniform bound. Irreversible measurements of S belong only on calibration launches.

## Failures and checks

In the [two-bit example](earlyreturn-data.csv) embed the [73F equality case](blankmode.md) with outgoing 0 mapped to 00 and outgoing 1 mapped to
$$
 \sqrt{1-f}\,|01\rangle+i\sqrt f\,|10\rangle .
$$
A is the first bit. A unitary rotation completes the mapping. The mean blank probability is .90 and $E$ is diagonal with entry $.83/.90$ on 00 and one elsewhere. For every $0\le f\le1$ this gives $p=.93$, $P_{\rm both}=.747$ and $F=.81$. With response .8 on either occupied bit the combined alarm rate is .08. The field-only alarm rate is $.08f$. At $f=0$ a quiet field would incorrectly predict $P_{\rm both}\ge.93$. Copying the retained label to an extra meter before inversion leaves both calibrations unchanged but halves $P_{\rm both}$ and F. This is a deliberate failure of the separation premise.

[Later operations](earlyreturn-later.csv) distinguish a drive from a leak. At $f=0$ flip S after separation and compensate the meter by the same basis change. The final 00 probability falls from .90 to .10, while p, $P_{\rm both}$ and F retain their values. Resetting the outgoing bits to 00 while transferring their state to a local environment can give final 00 probability one. With independent acceptance .93 the joint rate then becomes $.93\times.81=.7533$. The final 00 column only tests the displayed bits. The environment still exists. In the delay scan, an independent exponential reporting clock of mean $\tau$ relative to deadline D changes the accepted effect by $1-\exp(-D/\tau)$. A meter that never reports gives $p=P_{\rm both}=0$ but still $F=.81$.

[48 random circuits](earlyreturn-circuits.csv) use complex unitaries, mixed memories of sizes two through four, local environments and arbitrary effects. Direct evolution with the delayed detector first, the inverse first, and a reduced adjoint effect agree within $1.1\times10^{-15}$. This checks the probability calculation. It cannot establish real isolation.

## Decision and proposed test

Choose the time, assignment of modes, reporting deadline and one sample size in advance. Calibrate the complete earlier field, residual reference and replacement, and the action of the inverse on independent test states. Check coupling across the separation by varying later controls and tracking unconditional early records, timing and misses. Absence of observed dependence alone cannot exclude a hidden leak.

For a single confirmatory joint test use the three one-sided Clopper–Pearson limits of [73G](movinggate.md) with .001 total error split equally. Add .0005 to the alarm upper limit, subtract .002 from the acceptance lower limit, and add .003 to the joint upper limit. Clip to physical probabilities. With independently established efficiency floor .78, set $a_L=\max(0,1-c_U/.78)$. Reject the apparatus assumptions only if $P_{\rm both,U}<a_L\max(0,a_L+p_L-1)$. The unconditional comparison is descriptive here. For two confirmatory comparisons split the total error between them first, using the alarm and unconditional return arms for the second.

[Simulated counts](earlyreturn-trials.csv) from 100,000 launches per arm give 8,066 alarms, 93,156 acceptances, and a conservative joint floor .73062. Of the held-out launches, 74,734 passed both tests, 6,422 passed only the Bell test, 18,157 passed only the meter and 687 passed neither. A copied label gave 37,565 joint successes with upper limit .38388. The [power calculation](earlyreturn-power.csv) uses the .9995 alarm and .0005 acceptance quantiles with adverse bias and the sufficient joint count multiplied in probability by .999. At 1,000 launches per arm it gives over .998 power against this full copy for the stated nominal rates. The [program](earlyreturn.py) uses seed 73009. The 5,000 and 100,000 samples and the parameter scans are checks of the design. None are measurements of a physical memory.

**Assessment.** This is a simpler recovery test under a stronger access assumption. The observation need only cover the outgoing side at one time. A future autonomous drive on that side is harmless to the recovery prediction, even though it can destroy a final vacuum prediction. The test still uses the quantum probability rule, a prepared entangled reference and an engineered inverse. It yields no derivation of a unique record.
