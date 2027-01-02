# 86S · The digit a phase meter missed

[Index](README.md) · [Prior work and test design](fineclock-protocol.md) · [Program](fineclock.py) · [Data](fineclock-data.csv) · [Likelihoods](fineclock-trials.csv) · [Counts](fineclock-gates.csv) · [Harmonics](fineclock-moments.csv) · [Replay](README.md#replay)

A beautifully smooth-looking phase histogram can miss the one detail a receiver actually uses. Suppose its acceptance pattern repeats thousands of times around the dial. Almost all the digits we usually record could look right while one much finer digit is constrained. Even a receiver using only a single shared phase can exploit this.

![Small cumulative errors can hide a large restriction on one digit. The statistical distinction shrinks when the possible digit positions are unlimited.](fineclock.png)

This defeats three proposed ways to justify the [continuous phase test](shakethehand.md) without a physical constraint on the generator or receiver. It leaves that test valid when its shift law is independently established. The constructions below are deliberately extreme. They test what the assumptions actually imply.

## 1. Any finite set of shifts

Suppose the private shift can take any of $L$ values $z_i$, with arbitrary probabilities. For any integer $Q>1$ there is an integer $1\le m\le Q^{L-1}$ with all $m(z_i-z_1)$ within $1/Q$ of integers. Divide the $(L-1)$-dimensional unit cube into boxes of side $1/Q$. Two of the $Q^{L-1}+1$ successive multiples starting at zero of the vector of differences fall into the same box modulo one. Subtract. For one shift take $m=1$.

On the first side use the hand $mU\bmod1$, on the second $m(V-z_1)\bmod1$, and accept opposite arcs of lengths $A,B$. The marginals are exact. If $A+B<1$, choose $1/Q<(1-A-B)/2$. Both reports then **never** occur for any shift. At $A+B=1$ the double probability is at most $1/Q$, so there is no positive uniform floor. With two incommensurate relative positions, exact exclusion at unit efficiency and nontrivial marginals would require complementary deterministic arcs or sets invariant under an irrational translation. Indeed saturation forces binary complementary responses at each possible shift almost everywhere. Invariance kills every nonconstant Fourier coefficient, impossible for a nontrivial indicator. This distinguishes a vanishing infimum from an attained zero.

For shifts $-.1,\sqrt2/50,\pi/40,-\sqrt3/32$ turns, the [direct search](fineclock-data.csv) finds $m=8676$ with maximum error .01145 turn. The 95% example has gap .025 and no doubles. At perfect efficiency this particular construction gives .00485 with equal choice probabilities.

## 2. Even exact expectations

Suppose we are given the true expectations of $d$ bounded measurable calibration functions of a shift. The [finite integration theorem](fineclock-protocol.md) represents those values by a probability law supported on at most $d+1$ positions in the allowed range. Apply part 1 to that law. Thus no finite list of moment or bin probabilities alone can give the desired floor over all shift distributions. This statement permits atomic alternatives. It does not apply to an independent engineering guarantee of a continuous noise source.

## 3. Even exact shift samples with counts

Here all alternative shift distributions have **densities**. Test the actual uniform perturbation $Z$ on $[-.1,.1]$ with the single-photon count table from [86R](shakethehand.md). Write $Y=5(Z+.1)$ and expand it in base 64. Under uniformity these digits are independent and uniform, up to a null set. Under alternative $j\ge1$ require digit $j$ to be 0 or 63, leaving all others independent and uniform. Each alternative has total variation distance $31/32$ from the target.

At frequency $m=5\cdot64^{j-1}$ the two local hands $mU$ and $m(V+.1)$ differ modulo one by at most $1/64$. Thus opposite arcs produce **exactly the same conditional four-record table for each allowed shift** when $A+B=.95$ and the target excludes doubles. This includes a .70/.30 split. For the balanced pair-and-dark benchmark use the actual marginal lengths $.4753018500625$ each. There is still a gap larger than $1/64$. With private probability $C/(AB)$ replace B's answer by an independent draw of mean $B$, reproducing $C=.0005462101245249$ as well. The full conditional records again agree. At perfect efficiency the construction fails exact exclusion. Its average overlap at a balanced split is $1/128$.

**Finite-sample impossibility.** Include every observation of the actual shift and both binary records in $n$ independent trials, plus any independent shift-only measurements in that same total. Take the benchmark with records independent of the shift. For one fixed alternative $j$ the likelihood ratio for the whole experiment equals $32^n$ if digit $j$ passes on all $n$ trials, zero otherwise. The ratios are independent over $j$ under the benchmark and have mean one. A uniform mixture over $M$ choices of one fixed hidden digit for the whole run therefore satisfies

$$
\chi^2(\overline P_n\Vert P_n)=\frac{32^n-1}{M},
\qquad
\operatorname{TV}(\overline P_n,P_n)\le\frac12\sqrt{\frac{32^n-1}{M}} .
$$

If a rule rejects the phase-only family with probability at most $\alpha$ for **every** fixed alternative, it rejects the benchmark with probability at most $\alpha$ plus this distance. Send $M$ to infinity for each finite $n$. The maximum power against that benchmark is only $\alpha$. This is a uniform guarantee across receivers of unlimited resolution. It says nothing about a fixed specified receiver being impossible to detect. If the digit is known, two independent samples already give false acceptance of that digit constraint under uniformity only $1/1024$. The required frequencies for the worst case grow enormously.

## Checks and decision

Run **python3 -B fineclock.py** in a disposable copy. Seed 8619. [Harmonic checks](fineclock-moments.csv) compare the Fourier sum with direct integration to $10^{-9}$. The first attempt put the two accepted subinterval centers too near the cell midpoint. Direct integration caught it. Their offsets from the midpoint are $\pm63/128$ of a cell. The fourth digit restriction changes each of the first four coefficients by less than $10^{-10}$. [Simulations](fineclock-gates.csv) use 150,000 independent trials per case and a joint 99% Hoeffding allowance across 48 cells. [Mixture tests](fineclock-trials.csv) compare the likelihood sum to a binomial CDF difference at the crossing. Under the benchmark the number of passing digits is binomial with parameters $M,32^{-n}$. Under the mixture it is one plus the corresponding binomial with $M-1$ trials.

The physical lesson is narrow. Finite scalar rotations can leave an arbitrarily fast hidden hand almost untouched. Counting more gates alone cannot certify a model with no resolution scale. Check whether rotations about different axes change this conclusion for a shared polarization direction.
