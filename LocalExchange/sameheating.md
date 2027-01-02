# 90O · One mean heat curve, three different kinds of release

[Index](README.md) · [Prior work and test design](sameheating-protocol.md) · [Program](sameheating.py) · [Data](sameheating-data.csv) · [Cuts](sameheating-cuts.csv) · [Laws](sameheating-law.csv) · [Trials](sameheating-trials.csv) · [Timing](sameheating-timing.csv) · [Energy constraint](sameheating-guard.csv) · [Test](sameheating-test.csv) · [Two flashes](sameheating-pair.csv) · [Replay](README.md#replay)

**The same mean heat can hide very different events.** Send one short pulse carrying exactly one layer-capacity of energy $Q$. A fractional absorber stores about $0.632Q$ every time. A second receiver either stores all $Q$ or none, with probability 0.632 of taking it all. Both are passive on these pulses. Repeating with several pulses and changing their separation does **not** distinguish the mean histories. Measuring the energy of each release can.

![The mean for two flashes is the same with three different release mechanisms. The variance separates them and includes recovery noise.](sameheating.png)

This comparison deliberately gives the second receiver an indivisible store. The average uptake equation does not demand one. An energy step observed in such a receiver might be a property of the receiver.

## Identical preparations and energy budgets

Take the short-pulse limit of [90N](resetcuts.md), with no recovery during a flash. Pulse $j$ has energy $e_jQ$ and the gaps $g_j$ are in recovery lifetimes. Set $p_j=1-e^{-e_j}$. Use $N$ identical sites of capacity $q=Q/N$ and split the incident energy equally. The sites start empty.

* **Smooth layer.** Each flash increases the filled fraction $x$ by $p_j(1-x)$ and between inputs $x$ decays exponentially.
* **Fractional site.** The same fractional update holds at a site. Instead of smooth decay the site empties its entire current contents at each tick of its own independent rate-one Poisson clock.
* **Full site.** If empty, take exactly $q$ with probability $p_j$ and take zero otherwise. A full site takes nothing. Use the same law of recovery times as for the fractional sites. The acceptance draws are independent across sites and pulses.

In all cases the unabsorbed energy is transmitted and a reset releases only what was in the site. For fractional uptake the increment never exceeds $qe_j$. For full uptake **require $e_j\ge1$** on every nonblank pulse. The decision is at completion of the short pulse, allowing temporary input storage. No claim about an unresolved earlier crossing is needed. At $e_j=0.1$ the same formal rule would sometimes demand ten times the available energy, even though its mean fits. The [failed extension](sameheating-guard.csv) cannot describe a passive site without extra resources.

The three models agree on the expected uptake at every flash. The update is affine in prior filling, and a site survives a gap with probability $e^{-g_j}$. Each also has the same mean release in any time interval, by subtracting the mean change of stored energy from the mean input captured. The ideal pulses are a restricted preparation. In particular, replacing one by many separately tested weak pieces changes the physical access to energy.

## What doubling the pulse energy predicts

For one site condition on all recovery times. They divide the pulses into groups $I$ with no intervening reset. Write $s_I=\sum_{j\in I} e_j$ and $a_I=1-e^{-s_I}$. The fractional site captures $q a_I$ in a group. The full site captures $q$ with probability $a_I$, independently across groups conditional on the cuts. Let $F(e)$ denote the mean total capture in units of $Q$ and let $R=\operatorname{Var}_{\rm cuts}(\sum_I a_I)$.

By [the classical occupied-box variance identity](sameheating-protocol.md) applied conditionally,
$$
 \sum_I a_I(1-a_I)=\sum_I[(1-e^{-2s_I})-(1-e^{-s_I})].
$$
Averaging and adding independent sites gives the variances of total measured energy including final release,
$$
 V_{\rm fractional}=\frac{Q^2}{N}R,\qquad
 V_{\rm full}=\frac{Q^2}{N}[R+F(2e)-F(e)].
$$
The smooth layer has zero variance at fixed input. If $M(e)=QF(e)$ is the measured mean, the extra variance is $q[M(2e)-M(e)]$. This is a **difference** of two model variances. Dividing the full variance alone by the mean increment overestimates $q$ when recovery fluctuates.

For two unit-energy flashes let $p=1-e^{-1}$ and $r=e^{-g}$. Then $F=2p-rp^2$ and $R=r(1-r)p^4$. At $g=\log2$ one site gives mean $1.06445Q$, fractional variance $0.03992Q^2$ and full variance $0.33097Q^2$. Omitting recovery inflates the inferred step by 13.7%. In the held-back five-pulse case the inferred value is **2.45 times** the true site capacity. Ignoring the uncertainty of a hidden clock is costly.

## Minimal comparison with a quantum measurement

At the one-pulse setting take one empty site and a calibrated incident energy $Q$. In quantum mechanics prepare one narrowband photon with $\hbar\omega=Q$, match the mode and use a single-photon absorber of independently calibrated probability $1-e^{-1}$. Assume energy is either fully collected or transmitted, with no unresolved losses. The standard output has weights $1-e^{-1}$ at $Q$ and $e^{-1}$ at zero. That matches the full-site law. This is a comparator for this one preparation, with a quantum of energy already supplied. It does not assert a single-photon input to every classical split site.

Measure **integrated captured energy** in an independently calibrated calorimeter including late heat, and record the complementary transmitted energy. Prepare 20 independent attempts. Count readings in $[0.2,0.8]Q$. With a combined good-attempt error at most $0.05Q$ and probability of a bad attempt at most 0.05, including source impurity, stray power, incomplete recovery, missed readings and noise, the full-site prediction is at most 5% in the middle and the fractional one at least 95%. Bound missing results adversarially in each direction. Reject the full-site model if at least ten readings are certainly in the middle. Reject the fractional model if at most ten could be there. Ten definite middle readings with no missing data can reject both. Each wrong-direction probability is at most $1.14\times10^{-8}$ under the stated independent error bounds. The sample calculation is conditional on strong calibration, with no experiment reported. A side discriminator or threshold counter alone cannot measure this statistic.

## Reproduction and decision

Run **python3 -B LocalExchange/sameheating.py** in the [pinned environment](README.md#replay), seed 90015. The program enumerates the possible recovery cuts and independently propagates the probabilities of an empty or full site indexed by the number of accepted pulses. The resulting count law and moment identities agreed within $10^{-9}$. For eight trains and one, four and sixteen sites, 50,000 independent simulations per case checked individual pulse means and total variances to six estimated standard errors plus 0.0001 in the corresponding capacity units.

**Decision.** The mean recovery law permits different individual deposits. The all-or-none alternative requires one new physical rule and fails on sufficiently small separately supplied pulses. A natural next question is how much individual variation can remain if every earlier part of a continuous pulse must obey energy balance on its own.
