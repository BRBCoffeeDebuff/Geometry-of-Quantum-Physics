# 87M · When the dials run backwards

[Index](README.md) · [Prior work and test design](sweepagain-protocol.md) · [Program](sweepagain.py) · [Data](sweepagain-data.csv) · [Checks](sweepagain-checks.csv) · [Trials](sweepagain-trials.csv) · [Scores](sweepagain-scores.csv) · [Replay](README.md#replay)

**The reset leaves a memory.** Imagine two mechanical dials whose turns register action. The first sweep starts with empty branches. The next one can start with more in a branch than it will have at the turn. Its dial then runs backwards even though a power meter would see positive intensity throughout.

At the 70/30 tie with $T=8$ and offsets .35 and 2.61 radians, the first changes are (.49847,.49847) in units of the initial wave action $N$. On the second sweep port 2 has .45904 at entry and .32360 at the turn. Its dial reads **−.13544**. Port 1 gives back .35753 as well. The source recovers .49297. All three numbers are simulated.

![Two signed changes over twelve cycles and an ensemble test of a shared recurrence](sweepagain.png)

## What to wire up

Keep the same three coherent amplitudes, gains, offsets and sweep program. After each phase-independent reverse leg feed the resulting wave into the next forward leg. Record both signed action increments, including all negative values. Use independent calibrated intensity taps at entry and turn to check each difference and a third to check balance. A simulator of the wave alone can emulate the dials by subtraction. That does not test the rotor coupling. Taps must have negligible disturbance within the error budget. There is no repeated strong projective measurement here.

## From the canonical equations to a record

Retain the equal free frequencies of [Note 12 §3](../PhaseRouting/README.md), so relative offsets are constant. Write $P_i=|i\rangle\langle i|$, $A=DUD^\dagger$ for the forward map and $F=U^\dagger A$ for one cycle. Take parallel rows $\sqrt N z_k v$, with $v$ a unit column, $\sum |z_k|^2=1$. The row term from differentiating the shares is a real scalar on each row. Thus all row norms stay fixed, $X_k=|z_k|^2$, and parallelism persists up to row phases. The propagator $U$ with angles removed is identical on each cycle.

Let $v_j=F^j v$ at entry, counting from zero. With $c_{ki}$ the wave entries, the forward torque on port $i$ equals $2\operatorname{Im}\sum_k\bar c_{ki}H_{i0}c_{k0}$, the derivative of that column's population. Both the scalar row terms and diagonal frequencies drop out. The reset exerts no torque since its generator has no dependence on the offsets. Hence

$$
 y_{j,i}=\frac{\Delta I_{j,i}}N
 =v_j^\dagger (A^\dagger P_i A-P_i)v_j.
$$

The central difference is the source change and all changes sum to zero. At zero offsets $F=I$, so the same deposit can repeat. The forward Hamiltonian still has a phase derivative there. A literal inverse couples to the rotors on **both** legs and cancels the deposit. With no links all changes vanish.

A uniform complex unit column conditional on any fixed shares gives a stationary sequence because $F$ is unitary. The mean of either reading is the trace of its matrix divided by three, hence zero. This preparation differs from a central launch. The stationarity claim concerns the readings. For $n$ cycles take every store initially above $nN$ if positive actions are required. There is no claim of an inexhaustible source. For two independent stationary records one can monitor closeness of their two readings within $\epsilon$ in maximum norm. If the one-step probability of closeness is $a>0$ and conditional exit probability is $b$, the probability of staying close for $n$ readings is at least $a[1-(n-1)b]$ by a union bound on exits as in [87L](nearstart.md). Independent fresh pairs instead give $a^n$.

## A shorter test that needs no stationary preparation

If the three eigenphases of $F$ are $\theta_a$, either record is a linear combination of powers of the ratios of eigenvalues. The same polynomial in the forward shift kills both records,

$$
 P(z)=(z-1)\prod_{a<b}(z^2-2\cos(\theta_a-\theta_b)z+1).
$$

This is the standard repeated-unitary span bound in the [prior screen](sweepagain-protocol.md). Repeated phases cause no difficulty. Since $z^7P(1/z)=-P(z)$, its first four coefficients are the negatives of its last four in reverse order. They form a nonzero null vector of the four by four matrix

$$
 H_{(s,i),k}=y_{s+k,i}-y_{s+7-k,i},\qquad
 s=0,1,\quad i=1,2,\quad k=0,1,2,3 .
$$

Nine pairs suffice. This is a necessary condition with no fitted coefficients. For absolute error at most $\epsilon$ per normalized change, each entry shifts by at most $2\epsilon$ and the Frobenius error is at most $8\epsilon$. Reject the specified common-unitary record on **one** complete window if its smallest singular value exceeds .008 for $\epsilon=.001$. A true value above .016 always clears that threshold within budget. Include gain calibration, offset drift, loss and back-action in the bound on discrepancies from an ideal record. For probabilistic coverage allocate .05 across all $18K$ readings of $K$ planned tests by a union bound. Flag gaps and saturations as inconclusive and count them. Never splice the surviving cycles.

## Checks and failures

* Direct integration of row phases and torques over 12 cycles agreed with the three-column calculation to $1.4\times10^{-10}$ on nine settings. Symmetric time slicing at 8 then 16 steps per unit of duration reduced the largest discrepancy from $7.40\times10^{-6}$ to $4.64\times10^{-7}$ or less. The 41 versus 81 node interpolation change was below $10^{-12}$ and 115 direct checks differed by less than $7\times10^{-14}$. These are numerical checks, separate from instrument resolution.
* In 2,000 simulated independent runs per preparation, neither stationary nor central retained waves crossed .008. Fresh central starts crossed in 943 cases, with 414 above .016. Switching offsets crossed in 1,907 cases, with 1,822 above .016. The largest binomial standard error per independent arm is 1.12 percentage points. The mixed neighboring pairs overlap, so their 267 crossings are descriptive only. For the fresh arm a conservative 99% one-sided Hoeffding lower bound on robust rejection probability is $.207-\sqrt{\log(100)/4000}>.173$. With this simulated law, 16 independent complete runs give over 95% chance to see one. This power estimate is conditional on the comparator and hard calibration bound.
* Passing is weak. Nearly complementary readings can hide redraws. Constant readings pass trivially. Phase averaging, a mixture of different propagators, or a changed reset can break the recurrence. The first development run stopped at a list conversion in the phase command. The corrected script converts offsets to arrays before exponentiation.

Run **python3 -B LocalExchange/sweepagain.py** in the [recorded environment](README.md#replay), seed 8713. The CSV gives cycles numbered from one. Linear waves and quantum expectation values for identical undisturbed columns give the same equation. The geometry compresses a test of coherent reuse. It supplies neither a new draw nor a fixed action increment. Next, try equal half-turns on all leaves.
