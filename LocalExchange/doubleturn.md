# 74E · Two turns can reveal an unknown amount

[Index](README.md) · [Prior work and test design](doubleturn-protocol.md) · [Program](doubleturn.py) · [Data](doubleturn-data.csv) · [Aliases](doubleturn-aliases.csv) · [Controls](doubleturn-controls.csv) · [Checks](doubleturn-checks.csv) · [Grid](doubleturn-lp.csv) · [Scan](doubleturn-scan.csv) · [Power](doubleturn-power.csv) · [Trials](doubleturn-trials.csv) · [Replay](README.md#replay)

**Take the same batch of flashes and measure a phase shift at ordinary and double sensitivity.** Suppose a reference light goes to its difference output on 46.020% and 71.128% of launches respectively. Their ratio is about 1.546. At a single active size the ratio depends on the size of the turn alone. Blanks dilute both rates equally. Left and right turns have identical cosines.

This gives a candidate turn of **1.8 radians**. It also gives a candidate active fraction of **75%**. Why believe there was only one size in the first place? Measure the mean delivered action independently. For these two rates the least possible mean is $0.75\times1.8/\kappa$, where $\kappa$ converts action into phase. **If the mean reaches that value, then every nonblank event really did deliver that one amount entirely to one port**, up to events of probability zero. The analysis uses no upper bound on a trial and no preferred phase setting.

![The rate ratio falls from four to zero over a half-turn. For one fixed source, the inferred active size stays at one until the real base angle exceeds a half-turn.](doubleturn.png)

This resolves an apparent conflict in [74D](phasemin.md). An alternative source cost only .70567 units when constrained by both components of the **first** phase at 1.8. Keep its real component and replace the imaginary component by the real component at twice the strength. Now the lower bound is .75000. We changed the available information. We have no physical reason yet for an arbitrary source to attain the bound.

## What is measured

Let $J_1,J_2\ge0$ be delivered actions with finite mean sum $M$. Keep the same preparation and storage for both settings. An independent reference acquires phase $U=\kappa(J_1-J_2)$ or $2U$, with calibrated $\kappa>0$ in radians per action. Read the difference port of the reference. Define
$$
 q=\mathbb E\sin^2(U/2),\qquad t=\mathbb E\sin^2 U.
$$
For ordinary waves these are the means of $|(1-e^{iU})/2|^2$ and its double-strength counterpart. For commuting quantum action observables the reference qubit gives the same formula by taking the trace over their joint spectral distribution. These need not be photon counts in the two action meters. At narrow angular frequency $\omega$ a calorimetric determination of $M$ uses the mean total energy divided by $\omega$. In a device with gain the injected energy and internal supply have to be accounted for.

A simple way to remember the inference is
$$
 \cos v=\frac{t}{2q}-1,\qquad
 p=\frac{2q}{1-\cos v},\qquad
 M\ \ge\ \frac{p v}{\kappa}.                                      \tag{1}
$$
Here $0<v\le\pi$ and $q>0$. The two real readings cannot tell left from right. At equality a quarter-cycle measurement of $y=\mathbb E\sin U$ gives unconditional probabilities $(p\pm y/\sin v)/2$ if $v<\pi$. At $v=\pi$ even that phase sign disappears. The pure zero case is given below.

## Why the test works

Define $S=1-\cos U\in[0,2]$. This is the loss of the forward component of a unit pointer. The double-angle formula gives both of its first two moments,
$$
 A=\mathbb E S=2q,\qquad B=\mathbb E S^2=4q-t,\qquad
 r=B/A=2-t/(2q).
$$
For $A>0$ the feasible region is $A\le r\le2$ since $A^2\le B\le2A$. Conversely put mass $p=A/r$ at $S=r$ and the rest at zero. This realizes both moments. Equivalently $0\le t\le4q(1-q)$ for $0<q\le1$.

The least absolute rotation realizing $S=s$ is $f(s)=\arccos(1-s)$. Its third derivative on the open interval is
$$
 f^{(3)}(s)=\frac{1+2(1-s)^2}{[s(2-s)]^{5/2}}\ge1.
$$
The continuous moment extremum is [known, Eq. (4)](https://lstat.kuleuven.be/research/seminars_events/files/3afmd/Courtois.PDF#page=3). Here is a direct proof with an error term. For $0<r<2$ take the quadratic $Q$ passing through $(0,0)$ and tangent to $f$ at $r$. For $s\ne0,r$, subtract from $f-Q$ a multiple of $x(x-r)^2$ chosen to give zero at $x=s$. The resulting function has zeros at $0,r,s$ and a second zero at $r$ counting the derivative. Repeated Rolle's theorem gives a third derivative zero at an interior point. Only continuity at the interval endpoints is needed. Thus
$$
 f(s)-Q(s)\ \ge\ \tfrac16 s(s-r)^2.
$$
Averaging $Q$ gives the same answer for every distribution with these two moments. For the two masses above it is precisely $p f(r)=p v$. Consequently
$$
 \boxed{\quad
 \kappa M-pv
 \ \ge\ 2\kappa\,\mathbb E\min(J_1,J_2)
  +\mathbb E[|U|-f(S)]
  +\tfrac16\mathbb E[S(S-r)^2]\ \ge0 .
 \quad}                                                        \tag{2}
$$
The first term charges for delivery to both sides. The second charges for rotation beyond the shortest representative. The last charges for the spread of nonzero pointer displacements. Only the last estimate is an inequality in this decomposition.

Therefore equality forces exclusive delivery, $|U|\le\pi$ and $S\in\{0,r\}$ almost surely. Conversely deliver $v/\kappa$ to either single side on a fraction $p$ of launches and send nothing on the rest. This attains (1) exactly. For $r=2$ the identity $\mathbb E S(2-S)=0$ already forces $S\in\{0,2\}$, so (2) still holds. For $q=0$ one must have $t=0$. The least cost is zero, attained only by universal silence. Positive cost could be hidden in equal splits or complete turns.

The deficit bounds mean shared action and, for any $b,\eta>0$, bounds the probability of $S\ge b$ and $|S-r|\ge\eta$ by $6(\kappa M-pv)/(b\eta^2)$. This leaves open the number of arbitrarily small events. Exact equality is a theorem about populations.

## Three failures worth keeping

1. **No independent mean.** In a source with 25% blanks, 65% exclusive units and 10% equal unit splits, both split and blank launches leave the same phase. Replace all splits by blanks. The rates remain .398841 and .616446 and the mean falls from .75 to .65. The ratio alone would miss the problem.
2. **Even a mean and every integer harmonic can agree away from equality.** Start with the .65 source just constructed. On a fraction $h=.1(1.8)/(2\pi)$ of all launches taken from the blank pool, send $2\pi/1.8$ units to one port. The mean returns to .75. For every integer $n$ the added phase factor is $e^{2\pi i n}=1$. The law with ten percent splits and this law with no splits have identical mean and identical **complex** phase readings at every integer multiple. Both are above the joint minimum. [Twelve numerical checks](doubleturn-aliases.csv) illustrate this exact identity.
3. **Wrong gain or changing preparation.** With the second active fraction changed from .75 to 1 the rates still lie in the feasible region. Applying the formula to two different sources yields .81235 as an apparent minimum against the first mean .75. A gain ratio of 1.99 used as if it were 2 yields .750586 for an unchanged mean .75. [Controls](doubleturn-controls.csv). An apparent violation of (1) first challenges the calibration and the common-source assumption.

The unchanged source recovers a size of one and a .75 mean at held-out base angles .4 and 2.95. At 3.6 the shortest representative has magnitude $2\pi-3.6$, so the cheapest size becomes .74533 units and the mean .55900. Larger real amounts are allowed in the proof. A change in the inferred size beyond a half-turn is not evidence for a changing physical grain.

## Can finite data falsify equality?

Select settings independently after storage. Retain every launch. The primary challenge replaces .10 of all launches by splits as in case 1. Take $n$ independent signs per strength recorded as difference-port indicators. Assume hard absolute errors .001 per rate and .002 in the independent normalized mean $\mu=M/a$. Here $a$ is the reporting unit used to build the simulated source and test the mean. The estimator of $v,p$ never sees it. For $k=\kappa a=1.8$ use radius
$$
 e=.001+\sqrt{\log(4000)/(2n)}
$$
on each measured rate. Hoeffding and four one-sided tails give simultaneous coverage .999.

Write the clipped intervals as $[q_-,q_+]$ and $[t_-,t_+]$. If $q_-=0$ report inconclusive. Otherwise enclose $r$ by
$$
 r_-=\max(2q_-,2-t_+/(2q_-)),\qquad r_+=2-t_-/(2q_+).
$$
An empty interval calls for checking the model. With $g(s)=f(s)/s$ the largest possible minimum in phase units is at most
$$
 H=2q_+\max(g(r_-),g(r_+)).
$$
Indeed $g(s)=\int_0^1 f'(ws)\,dw$ is convex by $f^{(3)}\ge1$, with the endpoint value at 2 given by continuity. Reject attaining the minimum if $k(\hat\mu-.002)>H$. Calibrate independent losses and reference visibility, verify the factor of two with known inputs, randomize order and cross-check the storage mean under both settings. A gain ratio error $\delta$ shifts the second rate by at most $|\delta|\kappa M/2$ by the derivative bound. Include this in the rate error or enlarge the intervals. The stated numerical design assumes exact strength.

At 65,536 launches per strength, $e=.008955$. Evaluating $H$ around the split truth at twice the radius and reducing $\mu$ by .004 gives a positive worst margin .10118 radians. Thus power is at least .999 under these assumptions. In 20,000 simulations each, all large split trials rejected and no unchanged controls did. At 512 per strength neither rejected in simulation. This is one designed comparison, with the other cases descriptive. Failure to reject leaves the compatible laws within instrumental precision. Rejection alone cannot identify splitting as the cause.

## Reproduction and assessment

Run `python3 -B LocalExchange/doubleturn.py` in a disposable copy. Seed 74005. The linear programs optimize independently over phase grids with the actual two amplitude outputs. Across 48 interior cases, the maximum discrepancy fell from .0009033 at 64 subdivisions to .00000721 at 1,024. The 25,000 random-law checks covered five amplitude scales. The largest error in the three-term identity using the exact residual was below $4\times10^{-14}$. These numerical checks have no experimental sampling interpretation.

**Keep the conditional inverse.** One extra setting removes the need to guess the size or tune to the best angle first. It uses two real rates, a mean and the independently calibrated phase coupling. It does not predict that the mean will reach its minimum. Even exact joint saturation admits every $0<a\le\pi/\kappa$ across suitable sources and every destination bias. Continuous rescaling of all actions with reciprocal rescaling of the coupling preserves both rates. The open question is what physically supplies that ruler across sources and colors.
