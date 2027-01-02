# 87B · The price of a late setting

[Index](README.md) · [Prior work and test design](feedbackcost-protocol.md) · [Program](feedbackcost.py) · [Data](feedbackcost-data.csv) · [Independent minima](feedbackcost-trials.csv) · [Four bins](feedbackcost-example.csv) · [Replay](README.md#replay)

**Changing a splitter can save memory, even if its two clicks look perfectly independent.** Divide the hidden dial into four equal parts. At either end we need four different ways to move on, since one setting can single out that end. In each middle part we need just two. With a program chosen after the first reading, twelve starting states do the job of sixteen.

![The count grows more slowly than the fixed-motion cost, and the entropy approaches the one-reading cost to within a constant.](feedbackcost.png)

This comparison grants an ordered click rule and asks how much randomness to give it at the start. A deterministic controller, access to the first setting and arbitrary control complexity are free here. Preservation of the initial distribution is a separate physical question.

## Exact solution for two readings

Use first bin $k=1,\ldots,m$ and answer A at cut $i/m$ if $k\le i$. After the first setting $i$, a deterministic function of the original seed and $i$ supplies the next bin before the next setting $j$. All interior cuts are allowed. Require independent labels with probabilities $i/m,j/m$ for **every** pair of settings. As in [87A](howmanyseeds.md), this matches two independent one-excitation inputs with ideal projective port readouts and a conventional pair of fresh uniform random numbers.

Let $r_k=\min(k,m+1-k)$. The least support of a discrete seed with arbitrary positive weights is

$$
 K_m=\sum_{k=1}^m\left\lceil\frac{m}{r_k}\right\rceil
     =2m\ln m+O(m).
$$

In units of probability $1/m^2$, split each first bin into $\lfloor m/r_k\rfloor$ atoms of weight $r_k$ and, if needed, one of weight $m\bmod r_k$. These weights attain **both** minimum support and minimum Shannon entropy.

**Necessity.** Every first bin has mass $m$ by differencing the first marginals. Consider the prefix of length $i$ and its complement. Differencing in the second cut at fixed $i$ forces every next bin to collect exactly $i$ units from the prefix and $m-i$ from the complement. For first bin $k$, choose the shortest available such side containing it. An indivisible atom therefore has mass at most $r_k$. This holds for arbitrary real masses. Count the pieces. Within each bin filling as many atoms to the cap as possible maximizes each sorted prefix sum, hence minimizes entropy by concavity. The asymptotic count follows by summing the harmonic series on the two halves, with rounding error at most $m$.

**Sufficiency despite indivisibility.** For a given cut pack each side separately. A side containing $a$ bins has total mass $am$ and needs $m$ identical slots of capacity $a$. Sort its pieces largest first. When about to place weight $s$, one has $s\le a$. From the outer end of the side, its first $s-1$ bins have all pieces smaller than $s$, hence are still entirely unplaced. Including the current piece, at least $m(s-1)+s$ units of space remain. Some slot has integer space at least $s$. Repeating this fills every slot exactly. Its number is the next bin. Do this for each first setting independently. Nothing in the assignment uses the later choice.

The entropy is the entropy of the displayed weights divided into probabilities by $m^2$. It lies between $\log_2 m$ and $\log_2 m+O(1)$. Indeed, condition on the uniform first bin. The remaining entropy is at most the mean of $\log_2\lceil m/r_k\rceil\le 1+\log_2(m/r_k)$. The discrete mean of the latter is bounded by one plus twice the integral of $\log_2(1/x)$ from 0 to 1. Fixed evolution costs $2\log_2 m$ bits. In the four-bin example the costs are 3.5 and 4 bits. With 128 bins they are 9.468 and 14.

If every initial microstate is **equally likely**, AA for the smallest two cuts alone requires the count to be divisible by $m^2$. Fixed cyclic motion attains that count. The saving uses unequal preparation weights. This matters for interpreting the calculation as physics.

## Checks, including an attempt to beat the count

The [program](feedbackcost.py) first fits arbitrary nonnegative real seed masses across all $m^m$ possible response tables. A table specifies one first bin and one next bin for each first setting. Duplicate tables can be merged. A binary variable opens each table up to total mass $m^2$. Minimize their sum subject to just the binary probabilities. This independent numerical check returned 4, 8 and 12 at $m=2,3,4$, with zero solver gap and largest mass residual below $6\cdot10^{-15}$. The proof handles all menu sizes.

In a separate construction, exact integer sums reproduce all four outcomes at every setting pair through 40 and at 61, 97, 128. Reusing the low-cut update at every setting fails for every tested $m>2$. At $m=4$ its largest joint probability error is .125. The [example table](feedbackcost-example.csv) permits a direct check. These are enumerations, without trial sampling or time discretization.

## What could be rejected with binary readings

At $m=4$ test all nine programs and all four joint frequencies, counting any missing, ambiguous or misassigned events against an independently bounded .0005 per field including gain error. Require independent starts and randomly interleaved programs. The ranks must precede their settings. For $N=650{,}000$ starts per program the familywise 99% two-sided radius per field is $b=.0005+\sqrt{\ln(7200)/(2N)}<.00312$. Let $e$ be the largest absolute departure of an estimated field from the product target plus $b$.

A first-bin mass is at least $1/4-4e$ by subtracting two first marginals. In the shortest side every atom has mass at most $r_k/16+2e$ by differencing two cumulative probabilities along the second coordinate within that side. If $e<1/160$, the ratio of the lower mass to the upper atom cap exceeds 3 at either end and 1 in the middle. Reject at most eleven starting states in that case. Under the target, $2b<1/160$ gives at least 99% power. An uncertified ordering or extra noise source invalidates the support interpretation.

**Assessment.** These observations cost more to explain with a closed deterministic apparatus than with independent preparations. The optimization has removed an assumption about fixed motion. It has left a large table of controls and unequal weights. An irreversible merging update could conceal the price of retaining its old state. Next require a permutation that preserves the prepared distribution.
