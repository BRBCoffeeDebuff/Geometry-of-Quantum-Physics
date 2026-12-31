# 67P · How hot can the hottest receiver get?

[Index](README.md) · [Prior work and test design](brightest-protocol.md) · [Program](brightest.py) · [Data](brightest-data.csv) · [Checks](brightest-check.csv) · [Trials](brightest-trials.csv) · [Controls](brightest-controls.csv) · [Replay](README.md#replay)

**Mix the light a different way on each launch. Read the hottest receiver.** A wave can be focused extremely well if the source knows the mixer. A surprise rotation frustrates that strategy. With one photon, changing the mixer can change *which* receiver gets hot. A complete absorption still gives that receiver the whole energy.

In the calculation below **half the photons can escape**. A bank of 31 receivers with a fresh choice of 32 settings gives a conservative difference of **.02621 energy units per launch**. The calculation makes no assumption about which optical direction the single photon occupies. It does require a full energy budget, accurate measurements of local heat, limits on what a receiver can save, and calibrated mixing of every admitted mode. This is a proposed test of a particular divisible wave model, with no experimental result.

![The largest possible concentration decreases with mode count. At 31 modes the calculation separates the photon and wave predictions even at half absorption.](brightest.png)

## How to do the comparison

One bank of $d$ isolated receivers stays in place. Immediately before it, a passive mixer makes one of several physical transformations. Draw the setting **after** the incoming waves are committed, independently of the fields and all past variables. Each output goes to one receiver. All other energy must be caught or bounded. Keep every launch.

Let $h_i$ be the irreversible withdrawal at receiver $i$, and $y_i$ its reading relative to baseline, with $|y_i-h_i|\le r$ everywhere. Let $K$ be the most that a receiver can start a gate with, $c>K$ the chosen readout cap. Score
$$
 W=\big[\min(c,\max_i y_i-r)-K\big]_+,\qquad L=c-K.
$$
For $c=1$, $K=.5$, $r=.02$, a largest reading of .99 earns .47. The lamp spent at least .97 and may have saved .50 earlier. At least .47 has to be supplied now. A largest reading of .42 earns zero. Both count as launches. The audit $U$ covers the **full** incident energy over the run, using [spent, escaped and stored energy](alltheheat.md). A record of flags cannot establish this.

## Why a wave has a ceiling

Write the wave as $d$ amplitudes, possibly vectors in an unresolved mode space. Squared norm measures spendable energy. Every component must undergo the specified transformation. Let $T$ be total incoming energy, $w_i$ the local energy after the chosen transformation, before loss. No lamp can spend more than $w_i+K$. There is no sharing, recycling or side power funding a withdrawal. Therefore
$$
 W\le Y=\min(L,\max_i w_i).
$$
This deduction spends the entire storage allowance on **every** launch. It works even with complicated retention and feedback between launches. No receiver response function or unbiased-noise hypothesis enters.

For $T>0$ the normalized wave covariance $\rho=A A^\dagger/T$ is positive of trace one, where each row of $A$ holds the amplitudes in one input arm. Fractions in the output of mixer $B$ are the diagonal of $B\rho B^\dagger$. This is classical wave algebra. At $T=0$ the credit vanishes.

Use $m$ orthonormal bases with squared overlap $1/d$ between any vectors from different bases. Choose a basis uniformly. The [known bound of Rastegin, Proposition 1](brightest-protocol.md) gives
$$
 \mathbb E(\max_i w_i\mid A)\le\lambda T,\qquad
 \lambda=\frac{1+(d-1)/\sqrt m}{d}.
$$
**Short proof.** For each basis pick a projector $P_j$ giving its largest fraction. The matrices $P_j-I/d$ are mutually orthogonal under the trace inner product and each has squared length $1-1/d$. Their mean has length $\sqrt{(1-1/d)/m}$. Its inner product with $\rho-I/d$, of length at most $\sqrt{1-1/d}$, bounds the excess above $1/d$. The choices can depend on the entire input. Ties cause no problem.

For odd prime $d$ use the identity and the $d$ matrices
$$
 B^{(a)}_{jx}=d^{-1/2}\exp[2\pi i(ax^2+jx)/d],\qquad a,j,x=0,\ldots,d-1 .
$$
Within a basis the common phase cancels in every row inner product. For different $a$ the squared magnitude of the unnormalized quadratic sum is $d$. Expand it in two indices and put one index equal to the other plus $u$. The sum over the other index vanishes unless $2(a-a')u=0$ modulo $d$, leaving only $u=0$. This is the [standard construction](bases-protocol.md). For $d=31$, $m=32$, the bound is .2033323. It can be conservative. Exact enumeration gives .654508 for four bases in dimension three versus the bound .666667.

The observable excess is $D=(\sum W-\lambda U)/M$ for $M$ launches. The conditional mean of $Y$ is at most $\lambda T$. As in [67L](alltheheat.md), $MD$ is bounded by a sum of centered variables of conditional range width $L$. Thus
$$
 \Pr(D\ge x)\le\exp(-2Mx^2/L^2),\qquad x>0.
$$
Arbitrary time variation and adaptation to earlier outcomes are allowed. Even an input without a finite ensemble mean causes no difficulty if every launch has finite energy and the output audit is valid.

## What is the best possible random rotation?

This is a separate question about the **optical fraction**, before caps, stores or instrument errors. Minimize over distributions of complex bases the largest, over states, expected maximum fraction. The answer is $H_d/d$, where $H_d=\sum_{k=1}^d 1/k$. The [maximum of uniform simplex coordinates](brightest-protocol.md) and the corresponding steering integral are prior results.

* Fix any schedule distribution and average the incident pure direction uniformly. In each basis the fractions are uniform on the simplex. Inclusion-exclusion gives $\Pr(\max_i q_i>x)=\sum_{j=1}^d(-1)^{j+1}\binom dj(1-jx)_+^{d-1}$. Integrating gives $H_d/d$, by expanding and integrating $[1-(1-t)^d]/t$ on $[0,1]$. A worst direction does at least as well as this average.
* A Haar-uniform mixer gives that average for every pure direction. Convexity in $\rho$ bounds every mixture by the same value.
* No finite list with positive weights attains it for $d\ge2$. Equality would make the continuous function of pure directions constant, since its maximum equals its full-support average. In a basis on that list follow the real unit vector $(\cos\theta,\sin\theta,0,\ldots)$ through $\theta=\pi/4$. Its largest fraction has a strictly upward derivative jump. Each other basis contributes a maximum of finitely many smooth functions, whose right derivative at a tie is at least the left derivative. No positive weighted sum cancels the jump. Finite lists can approximate the Haar value by partitioning the compact unitary group into small cells, since dependence on the mixer is uniformly continuous over all directions.

The ideal continuous value is .12991 for 31 modes. Do not substitute it into the 32-setting experiment.

## Ordinary prediction and attempted failures

Prepare independent narrowband pulses with probabilities .001, .998 and .001 of zero, one and two photons, energy per photon one. A photon in **any** state in the admitted modes is absorbed in one output with total probability $e$ under uniform loss. A missed photon exits separately. Recover all receivers between launches. With a complete audit of mean one, ignore all favorable pair events and allow the worst heat error twice, once in the reading and once in the correction. At $e=.50$,
$$
 \mathbb E D\ge .998\,e(1-2r-K)-\lambda=.0262077 .
$$
A lower bound on absorption in every output suffices. Independent occupation and loss events suffice for the power calculation even if the readout errors are correlated, since the displayed lower comparison holds pathwise with the single-absorption indicator and actual photon number. The budget must also be accurate for power.

For the simulation put the two photons, when present, in the same pure mode and draw independent uniform errors on all ports. One absorbed photon then earns mean $L-r$. Two earn $L$ if together and $L-2r/3$ if separate. The probability of the same port averaged over settings is $2/(d+1)$ by the [complete basis second moment](bases-protocol.md), also checked by direct propagation. Thus use weights $.998e+.002e(1-e)$ and $.001e^2$ for one and two absorptions. The predicted excess is **.03655**.

| Simulated input, 65,536 launches each | Excess | Sampling error |
|---|---:|---:|
| One coordinate | .03701 | .00094 |
| Equal coherent inputs | .03662 | .00094 |
| Complex direction held out | .03875 | .00094 |
| Complex direction, .40 absorption | −.01163 | .00092 |

[Trials](brightest-trials.csv) retain occupancies including zero and two lit ports. [Optical checks](brightest-data.csv) include exact small matrix spectra, mixed waves, purity sums and 48,000 complex directions per dimension, seed 67016. The scans are diagnostics. The registered test concerns one run.

**Broken controls.** With a fixed or leaked setting aim at one receiver by using the inverse mixer. A unit wave with allowed favorable errors gives $D=.29667$. With actual stores of one, send equal incoherent inputs in orthogonal unresolved modes. Every output gets $1/d$ whatever the mixer. Pay one unit by cycling through the lamps. Each refills in $d$ steps. Falsely billing those stores as .5 produces the same spurious excess. A [source betting on the previous choice](brightest-controls.csv) including bright bursts gave −.22390.

## Precision, scope and cost

Reject above .013 on 65,536 launches with additional adverse change at most .003 per launch averaged over the run. [Conditional false risk](brightest-check.csv) at .010 is below $1.8\,10^{-23}$. The independent single-event lower comparison minus $\lambda$ times the number emitted has width at most $L+2\lambda$. At the .016 adverse cutoff the Hoeffding miss bound is below $6.1\,10^{-8}$. The conservative mean crosses .016 at 47.78% absorption. That crossing alone gives no power guarantee.

Verify the absolute heat bound simultaneously over all ports, including saturation, background and recovery. Calibrate supplies and reserves using independent loads. Verify loss and the transfer matrix on **every usable mode** including delay, polarization and sidebands, and count the energy of the lost half. If actual row projectors differ from nominal by operator norm at most $\delta$, each fraction changes by at most $\delta$. Use $\lambda+\delta$ in the audit, or account for at most $\delta U/M$ in the score allowance. At mean one, .003 uses the full allowance. Extra paths and remote power need their own bounds. Add calibration failure probabilities to the conditional risks.

**Simplicity check.** The history of labels, separate receiver banks and special input phase have disappeared. The price is 31 calibrated receivers and 32 settings. With just **one** trusted occupied input and every other input certainly empty, a fixed uniform splitter would already bound each share by $1/d$. Our late choice protects against arbitrary fields in the other inputs. Standard quantum optics still gives the shorter explanation of a single complete absorption. No inference here fixes the unit of action or requires a new spacetime path.
