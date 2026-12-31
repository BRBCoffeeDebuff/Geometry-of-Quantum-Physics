# 68B · A half-unit reserve leaves a trace in the sequence

[Index](README.md) · [Prior work and test design](halfstore-protocol.md) · [Program](halfstore.py) · [Data](halfstore-data.csv) · [Checks](halfstore-grid.csv) · [Trials](halfstore-trials.csv) · [Risk](halfstore-risk.csv) · [Replay](README.md#replay)

**Half a unit saved between the two lamps can fake every ideal record when the source learns the last setting. It cannot do so when the entire pulse sequence is chosen in advance.** This holds even if the pulses have arbitrary correlations with one another and the initial receiver state.

Watch two patterns. Did four payments in a row often go to one lamp? Did a later group of three alternate, ABA or BAB? The isolated source needs more alternation than independent photons if it is to supply enough long runs. No hidden energy meter is needed to *score* the patterns. The proof still requires an independently guaranteed limit on the amount stored.

![Enumeration of alternating triples and simulated probabilities of repeated and alternating sequences](halfstore.png)

## Experiment and limits

Use the two analyzers of [68A](freshpulse.md), original modes and normalized sum and difference, fixed connections and a fresh fair choice on each gate. One unit of energy enters per gate. Exactly one lamp withdraws one unit immediately. No unobserved waste, transfers, re-use or other input. The remaining usable energy in both lamps together is a constant $b\le1/2$. Receiver memory and prearranged randomness are unrestricted. A complete program of fields and initial conditions is independent of the entire current block of settings. Every admitted mode sees the same optics.

An exact simulation of the target would have to pay once on every gate, for **every** possible setting word. Each word has positive probability and the block is finite, so we may fix a program for which all words are served, outside a set of programs of measure zero.

In 259 launches let $H$ indicate at least three homogeneous groups among the first 64 disjoint groups of four. Count both AAAA and BBBB. Let $L$ indicate ABA or BAB in the last three launches. Then
$$
 \boxed{\Pr(L)\ \ge\ (5/16)\Pr(H)} .
$$
For independent perfectly absorbed photons in $I/2$, every setting gives a fair payment. Thus $\Pr(H)=\Pr(\mathrm{Bin}(64,1/8)\ge3)=.9900342$ and $\Pr(L)=1/4$. The required lower bound would exceed .309. This excludes the ideal law already at a finite length. We make no claim that 259 is minimal.

## Why a store remembers the settings

For a fixed program let $x$ be A's remaining energy. B holds $b-x$. The two possible arrival fractions at A are $q_0,q_1$, fixed in advance on each gate. If A pays, subtract one. Otherwise subtract zero. The new balance is the unique representative
$$
 x'=(x+q_s)\bmod 1\quad\text{in }[0,b].
$$
If no such representative exists the program fails on that word. Thus even a complicated receiver cannot freely choose which lamp pays. Its accumulated fractional energy dictates the outcome.

Track the set of possible balances across **all** setting histories. It starts at a single point. While its width $w$ is strictly below a half, applying either fixed setting translates the whole set. Indeed any signed difference originally strictly between $-1/2$ and $1/2$ must keep the same representative after translation. The two translates are separated by
$$
 d=\min(|q_0-q_1|,1-|q_0-q_1|).
$$
Their union has width $w+d$. This follows by looking at the difference of their minima, which represents $q_0-q_1$ modulo one. At $d=1/2$ the two possible signs yield the same width.

**Before the width reaches a half.** Write $q_0=(1+y)/2$, $q_1=(1+z)/2$. The optical disk $y^2+z^2\le1$ bounds the average arrival at either lamp by $\alpha=(1+1/\sqrt2)/2$. On either setting the arrival is at most $\alpha+d/2$. For an ordinary difference at most a half use the average and half the difference. For a larger difference use $|q_0-q_1|\le1/\sqrt2$, so $\alpha+d/2\ge1$.

Four identical payments require at least $4-b\ge3.5$ from those launches. They therefore consume at least $2(3.5-4\alpha)=3-2\sqrt2$ of width. Three disjoint such groups consume more than a half. Hence any program capable of $H$ reaches width one half by launch 256. With less total storage it cannot do so, even with zero storage as a special case.

## What happens at one half?

The only reachable set of full width that can serve a further gate is $\{0,1/2\}$. To translate both endpoints into the interval, each setting's fraction must be 0, 1/2 or 1. A shift of 1/2 ejects every interior point. The optical disk forbids both settings having fractions at the extremes 0 or 1. Thus at least one setting shifts by 1/2 and there can be no interior point.

At the first such separation the previous set must be a singleton. Each translate preserves its prior width and is now a subset of the two endpoints. The two settings put the balance at opposite endpoints with equal probability. Thereafter a full arrival pays its own lamp and preserves the location. An equal split pays the loaded lamp and flips the location. These permutations keep it fair for the fixed program, averaging over settings. We **do not** condition that bit on seeing $H$.

## A count of three-letter words

Every remaining gate either splits for sure or gives a full arrival at a predetermined lamp on a fair coin and splits otherwise. The coins are independent across gates. Begin the last three with the fair location just proved.

* With at most one gate capable of a full arrival, three splits alone give alternation with probability at least $1/2$.
* With two capable gates, all splits contribute $1/4$. One capable gate is an endpoint of the triple. A full arrival there alone adds $1/8$ because the other two splits alternate and the initial location is fair.
* With three capable gates, all splits contribute $1/8$. A lone full arrival at either end contributes $1/16$ each. If two neighboring full targets differ, focus at both and split at the remaining end. Otherwise all targets agree, so focus at both ends and split in the middle. Either chosen pattern contributes another $1/16$.

This gives at least $5/16$ whenever the program has separated by gate 256. Programs that have not separated have zero chance of $H$. Averaging proves the inequality without dividing by an observed success rate.

## Attempts to break it

[All 125 three-launch programs](halfstore-data.csv) were propagated as complex fields for both initial locations and all eight setting strings. The minimum is exactly $5/16$. The bound can fail for a fixed starting location, so establishing fairness was essential. The [grid check](halfstore-grid.csv) enumerates all nonempty subsets of balances on grids up to 20 steps per unit, every disk-allowed fraction pair on each grid, and both setting branches. It confirms the width calculation and the absence of a successor for full-width sets with interior points.

[Simulations](halfstore-trials.csv), seed 68002 and 60,000 blocks per case, give mean score $Y=(5/16)H-L$ of .05874 for independent photons, .00076 for the frozen aim, and −.23205 for fresh random aims. The fixed aim is within one standard error of zero. Always splitting gives −1. The [feedback mechanism](bankswap.md) and a leaked setting give .06108 and .06093. They break the isolation hypothesis.

**Ideal decision rule.** With a fresh independent setting sequence and the assumptions above conditional on earlier blocks, the score has conditional mean at most zero and lies in $[-1,5/16]$. Reject above mean .034 in 6,000 blocks. The independent photon mean is .05938569. [Hoeffding bounds](halfstore-risk.csv) give false probability below .000319 and miss below .01124. A source meeting these exact conditions cannot reproduce the full target law at any larger horizon either.

**Limitation.** A single unserved branch invalidates the all-settings argument for its program. Observing no misses in a finite sample cannot certify that assumption. A real missed payment, inconsistent energy audit or ambiguity cannot be quietly dropped. The rule is an ideal comparison and does not yet give a laboratory tolerance. The geometry explains the interval restriction, while the exact one-unit payment is still an input.
