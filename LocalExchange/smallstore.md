# 81T · When half a step of storage changes the conclusion

[Index](README.md) · [Prior work and test design](smallstore-protocol.md) · [Program](smallstore.py) · [Data](smallstore-data.csv) · [Inventory](smallstore-stocks.csv) · [Horizon](smallstore-length.csv) · [Costs](smallstore-angles.csv) · [Late choice](smallstore-late.csv) · [Pairs](smallstore-trials.csv) · [Replay](README.md#replay)

Suppose a splitter and its two pads are as efficient as possible in a specific comparison between two measurements. One measures how fast the **whole record** changes as we turn one splitter. The other measures fluctuations in the division of the payment. Their ratio sets a candidate action step.

There is a sharp distinction between a detector that can save **less than half a step** and one that can save exactly half. In the first case, a constant supply over arbitrarily many launches must be a whole number of steps. The amount is the same on every launch. If later settings cannot change earlier records, the number of steps going left has the ordinary binomial distribution and different launches give independent allocations at fixed settings. With one step the entire payment goes to one pad, with the usual squared-amplitude probability.

At half a step of storage, a supply of 1.5 steps can pay out one, then two, then one, then two. The instrument can still attain the same angular efficiency. **An angular optimum alone cannot identify a whole incident pulse.**

![Minimum storage needed to sustain integer payments for several supplies and the alternating schedule at a half-step of storage](smallstore.png)

This is a conditional theorem. We have replaced the earlier assumption of an angle-independent total histogram with a physical storage limit and whole-record comparisons. The equality of two statistical costs still needs an explanation. It has not been established in nature. The step is inferred from the comparison. No value of Planck's constant follows.

## What is assumed

Take $n$ launches, each supplying the same positive real action $s$ in a common calibrated unit. For narrow lines of angular frequency $\omega$ this is energy divided by $\omega$. Include both nonnegative pad deposits $X_i,Y_i$ in the retained record. Let $S_i=X_i+Y_i$. At every tested setting require

$$
 \left|\sum_{i=j}^k(S_i-s)\right|\le W\qquad(1\le j\le k\le n).
$$

This is the [settled inventory test](runningmiddle.md). Include work, propagation losses, controls, blank registers, all hidden inventories and outputs. The bound is on every contiguous block. It implies $S_i\le s+W$ and does not imply the same distribution on each slot. The continuous supply is a premise. Even a perfect proof cannot show that a source with jitter supplies exactly $s$.

Fix any target vector of splitter fractions. In experiment $i$ vary only fraction $p$ of launch $i$ through $[0,1]$, keeping the other settings at target. Use the **same record law at the common target** in all experiments. Let $f_{i,p}$ be the square root of the full record density relative to a dominating measure on that sweep. Assume continuity in square-root norm on the closed interval, local absolute continuity inside, and zero action at the forbidden pad at each endpoint. For the joint allocation claim also require that the probability of every recorded prefix before slot $i$ is independent of its later setting $p$. Independent late choice is essential to that interpretation. The fraction $p=\sin^2\theta$ is measured using the wave splitter. It has not yet been identified with an event probability. Write $q=1-p$, $Z_i=X_i-p S_i$. Use brackets for averaging uniformly over $i$ and integrating in $p$ from zero to one. Assume finite costs and positive mean

$$
 C=\left[4pq\|\partial_p f_{i,p}\|^2\right],\quad
 D=\left[\frac{\mathbb E_{i,p} Z_i^2}{pq}\right],\quad
 \mu=[\mathbb E_{i,p}S_i]>0 .
$$

The first is mean squared statistical speed per radian of wave rotation. The second has units of squared action and measures deviation about the prescribed wave division, including bias. We require the **single equality** $CD=\mu^2$. This is a strong condition on continuous families of distributions. It is a property of the whole set of sweeps, not a fit to one probability.

## From the angular equality to a lattice

Use [44E, Eqs. 1–2](../OpticalStates/divider-proof.md) on the whole-record density and sum. Differentiating $\mathbb E Z_i$ contributes $-\mathbb E S_i+2\langle \partial_p f,Z_i f\rangle$. The endpoint terms vanish. Bounded deposits and finite costs justify the integrated identity. For every trial scale $a>0$,

$$
 aC+D/a-2\mu=
 a\left[\left\|2\sqrt{pq}\,\partial_p f_{i,p}-
 \frac{Z_i f_{i,p}}{a\sqrt{pq}}\right\|^2\right]\ge0.
$$

Thus $CD\ge\mu^2$. Equality selects a common step $a=\mu/C=D/\mu$. Each nonnegative square must vanish almost everywhere on **each** sweep. Integrating on compact interior subintervals, where the multipliers and inverses are bounded, gives

$$
 dP_{i,p}=(2p)^{X_i/a}(2q)^{Y_i/a}\,dP_{i,1/2}.
$$

The multiplier reweights the **whole** record. We have not assumed that the other launches have fixed distributions when $p$ changes.

Here the [44F bounded-support lemma](../OpticalStates/changing-proof.md) applies. In brief, write $x=X_i/a,y=Y_i/a$ and integrate out everything else. Normalization gives $\int p^x(1-p)^y\,d\rho=1$ for a positive bounded-support finite measure $\rho=2^{x+y}P_{1/2}^{x,y}$. Induct on nonnegative integer $j$. If lower open gaps in $x$ have been removed, subtract all slices $x=0,\ldots,j$ from one. This remainder is analytic at zero and equals the integral over $x>j$. It is $o(p^j)$ by dominated convergence, so it is $O(p^{j+1})$. Any mass with $j<x<j+1$ contradicts this by positivity after dividing by $p^{j+1}$. Repeat at the other endpoint for $y$. Continuity gives the result at the poles too. Thus **both deposits** are integer multiples of the inferred step. This part needs finite capacity, with no smallness condition.

## The step that fixes the joint probabilities

Let $\lambda=s/a$ and $w=W/a$. Every total in step units lies in $[\lambda-w,\lambda+w]$. For $w<1/2$ this interval contains at most one integer $m$, which must exist and be positive since $\mu>0$. Every gate on every sweep therefore pays exactly $ma$. The full train gives

$$
 |\lambda-m|\le w/n.
$$

Passing to unbounded lengths requires one common $s,W,a$ and the assumptions at all those lengths. Then $\lambda=m$. Even at one finite length a noninteger supply can be excluded if the measured interval misses every integer. If the supply is independently known to be integer in step units, $w<1$ already fixes the payment.

For a gate write $K_i=X_i/a$. On a sweep the probabilities of each $K_i=k$ have the form $c_k p^k q^{m-k}$. Normalization and independence of these polynomials as functions of $p$ give $c_k=\binom mk$ by dividing by $q^m$ and comparing powers of $p/q$. **This proves a marginal binomial law.** It does not by itself prove independence of the gates.

**Correction to the first attempt.** Let $F$ be any event in the recorded past before gate $i$. Its intersection with $K_i=k$ has the form $c_{k,F}p^k q^{m-k}$ by the same whole-record reweighting. Now use the separate late-choice hypothesis. Summing over $k$ must give the constant $P(F)$ throughout this sweep. The same polynomial argument forces $c_{k,F}=P(F)\binom mk$. At the common target the binomial allocation is therefore independent of the recorded past at each gate. Induction gives the full product allocation. It suffices to use the joint log **through** the varied gate in the speed test. Unmeasured internal records and additional tags need not be independent. The [control added after the first derivation](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/85225844) shows what goes wrong without late choice.

## Exact storage threshold

Given $n$ and $\lambda$, can a store support **some** efficient integer-valued schedule? In step units plot the residues $0,\lambda,2\lambda,\ldots,n\lambda$ modulo one on a circle of circumference one. If $G$ is the largest circular gap including wraparound, the least width for integer payments is $1-G$.

The cumulative difference between supplied and paid amounts must project to those residues, since the payments are integers. Any interval containing all differences must cover their shortest circular arc. Conversely choose initial fill $b$ so that the residues of $b+j\lambda$ lie in $[0,1-G]$, putting the point after a largest gap at zero. The nonnegative payments

$$
 m_j=\lfloor b+j\lambda\rfloor-\lfloor b+(j-1)\lambda\rfloor
$$

leave precisely those residues in the store. Randomly route the $m_j$ units with independent binomial laws at the selected angles. This realizes the angular equality, since each gate has speed cost $m_j$, imbalance cost $a^2m_j$ and mean $am_j$. If all payments are zero the construction is only an accounting solution and fails the positive mean requirement. A supply sequence repeating indefinitely with $\lambda>0$ must eventually pay.

For $\lambda$ rational in lowest terms with denominator $d$, the infinite-run minimum is $1-1/d$, including zero at integer values. For irrational $\lambda$ the rotations are dense and the infimum width is one, attained using the ordinary floor construction. If $w=1/2$ and $\lambda=1.5$, the inventory alternates between zero and a half. Randomizing its initial phase gives a mean of 1.5 every time. For $w<1/2$ no noninteger $\lambda$ survives arbitrarily long. This is a limit across lengths. A finite train never identifies irrationality.

## Testing the premises separately

* **Ordinary photons.** A known $m$-photon number state incident on one splitter input with vacuum on the other gives binomial counts at ideal number-resolving pads with step $\hbar$ in action. Independent pulses give the product table immediately. Independent classical packets of the prescribed size and a stochastic router do as well. This calculation assumes neither output establishes the physical origin of the step.
* **Continuous wave.** An exact division $X_i=p S_i$ with fixed positive $S_i$ costs zero imbalance. Its changing point masses fail square-root continuity. Finite resolution changes the measured law and needs a detector model. An unbooked amplifier can pay commands regardless of the incoming amount, bypassing the store argument.
* **Measuring the speed of just one slot.** For two one-unit launches let $k,l$ be zero or one. Multiply the independent Bernoulli table with parameters $p,r$ by $1+\beta(k-p)(l-r)$, $|\beta|\le1$. This is nonnegative, normalized and has the same two marginals. A causal controller can draw $k$ first, then give $l=1$ with probability $r[1+\beta(k-p)(1-r)]$. The separate costs are ideal, although $P(1,1)$ at $(.7,.3)$ for $\beta=1$ is .2541 instead of .21. The full speed cost when varying the first setting with the second at .3 is about 1.03815, revealing the dependence.
* **Letting the future change the past.** Keep that correlated table at the common target. On a sweep of one setting reweight it by the new marginal probability divided by the old marginal of the varied bit. Both whole-record sweeps saturate. Yet varying the second setting from zero to one changes the chance of the earlier plus from **.637 to .847**. Those are unconditional earlier rates. This construction violates the stated chronology. In the laboratory check the setting generator, information leaks, losses, recovery and the time windows first. Never remove the dependence by keeping only successful coincidences.

## Measurements, limits and replay

Use closed trains with known supply and independent late choices, continuous two-pad calorimetry in common action units and separately characterized storage width. Include the empty outcomes. In the one-step case fix the primary two-gate comparison at $(.7,.3)$ with 200,000 independent pairs. Test the joint probability that each first pad receives the step. The ordinary prediction is .21. The two-sided .01 Hoeffding radius is $\sqrt{\log(200)/(400000)}\simeq.00364$. Propagate the two calibrated splitter intervals through their product, include detector errors, and assign uncertain or missed events both ways to form a conservative interval. Reject only when the expanded intervals do not meet. Allocate risk separately if calibrations are estimated. The predicted discrepancy .0441 survives modest uncertainty. Without a trustworthy number readout this is a test of calibrated amount windows. A binary click alone does not establish a step. The test challenges the complete one-step assumptions, never establishes equality of continuous costs.

Simulated pairs gave .21042 for the product and .25320 for the positive correlation. The alternating 1.5-step control also gives .21 for two first-pad readings of exactly one step, so that pair statistic alone cannot certify the supply. Its totals distinguish it. A separate integer program agreed with the circular construction within $10^{-8}$ in all 49 finite cases. The cost checks use independent finite differences and Gauss quadrature at three resolutions each, separated from random trials. Run `python3 -B LocalExchange/smallstore.py` in the [recorded environment](README.md#replay), seed 81020.

**Decision.** A compact conditional bridge reaches both the discrete amount and its path statistics. The customary photon calculation is shorter given photon states, while the geometric proof identifies which efficiency and inventory assumptions would imply their statistics. The actual source, absolute value of $a$, physical origin of saturation, registration of one result and stability under small errors remain open.
