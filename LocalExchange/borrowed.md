# 76D · How long a store can hide borrowing

[Index](README.md) · [Prior work and test design](borrowed-protocol.md) · [Program](borrowed.py) · [Data](borrowed-data.csv) · [Blocks](borrowed-blocks.csv) · [Controls](borrowed-controls.csv) · [Trials](borrowed-trials.csv) · [Replay](README.md#replay)

Send a train of identical pulses carrying two energy units apiece. The detector can keep one spare unit between arrivals. A mark that takes three units can use that spare unit, but the store cannot keep paying extra forever.

**How long could the borrowing escape a correlation test?** In the example, compare any two deposits separated by one to seven pulses. Their covariance is exactly zero. At separation eight an extra unit always has an opposite partner. Eight is the latest the first negative covariance can occur for this store width and this much variation.

![The first negative correlation occurs at lag eight. The variance of the train total stays bounded only when the same store is reused.](borrowed.png)

A fresh store on each launch gives exactly the same individual readings. The variance of the sum then grows with the length of the train. This is a way to tell two receiver designs apart. It needs neither a thermal preparation nor a guess about which hidden states the device visits.

## What must be true about the apparatus?

* Use a fixed sharp input energy $E$ each time, a fresh blank meter each time and **one** reused auxiliary with allowed energy in an interval of width $W$. Capture all the input energy. Count all other stores, any external work, any outgoing signal and the physical cost of moving the record. For the theorem none of these may supply an uncounted change.
* Jointly readable deposits $Q_i$ remain undisturbed after the write. The total over any $n$ consecutive launches, minus $nE$, lies in $[-W,W]$. This is the only physical balance used. Classically the residual is the starting auxiliary energy minus its ending energy. Quantum mechanically, the incoming train has total energy supported on $nE+[A,A+W]$. A closed operation preserving that additive energy leaves the same support. At readout the auxiliary spectrum lies in $[A,A+W]$ and the joint meter energies add. Subtract the two intervals. This argument requires no simultaneous values of the auxiliary energy at intermediate times.
* Assume the deposits have stationary means and covariances. The mean must be $E$ if trains of arbitrary length are possible, by dividing the balance by $n$. A stationary auxiliary marginal with no other changes already gives this for one step. For a finite experiment calibrate the baseline separately.

## A sharp horizon

Write $\sigma^2=\operatorname{Var}Q_i$ and $C_k=\operatorname{Cov}(Q_i,Q_{i+k})$. Since the total deviation has magnitude at most $W$,

$$
 n\sigma^2+2\sum_{k=1}^{n-1}(n-k) C_k
 =\operatorname{Var}\!\left(\sum_{i=1}^nQ_i\right)\le W^2 .
$$

This is the [ordinary variance expansion](borrowed-protocol.md). If $\sigma^2>0$, take $n=\lfloor W^2/\sigma^2\rfloor+1$. Some $C_k$ with $1\le k<n$ must be negative. If every pair has zero covariance at all separations, the deposits are **exactly $E$ almost surely**. Independence, a Markov model and a detailed reset law are unnecessary. If $C_k\ge-\epsilon$ is all that can be established through lag $n-1$, the finite implication is $\sigma^2\le W^2/n+(n-1)\epsilon$. A count of zero statistically significant lags gives no such simultaneous guarantee by itself.

Equivalently the centered deposits are vectors in the space of square-integrable random variables. Pairwise uncorrelated variations point in perpendicular directions. The squared length of their sum would grow by $\sigma^2$ at every step, while energy conservation bounds it by $W^2$. This is geometry of the records. The classical argument and the conventional quantum prediction have the same length.

## A receiver attaining the limit

For a positive integer $L$, let the auxiliary move cyclically through $2L$ internal states. The first $L$ have energy zero, the other $L$ have energy $W$. Start at a uniformly chosen position. Move one step per pulse, with the meter getting $E$ plus the decrease of auxiliary energy. Assume $E\ge W$. The sequence has one deficit $-W$ and one surplus $+W$ separated by $L$ in each period. Its individual variance is $W^2/L$. Two nonzero residuals cannot occur less than $L$ apart. At separation $L$ the residuals are opposite, giving $C_L=-W^2/L$. They are uncorrelated at the shorter lags but **dependent**. Observing a nonzero residual rules out another one nearby. The internal degeneracy stores timing information with no additional energy range.

For a specified variance between integer cases take $L=\lfloor W^2/\sigma^2\rfloor$ and use a step of size $\sqrt{L\sigma^2}\le W$ inside the allowed interval, provided the input can pay it. The same construction realizes that first lag. This is an extremum under an energy budget, with unrestricted internal dimension. A known memory size could impose a stronger condition.

The input with auxiliary at $j$ maps to an exhausted signal, meter at $E+e_j-e_{j+1}$, and auxiliary at $j+1$. The output columns are orthogonal and in the same total energy sectors as the corresponding input columns. The [constant generator of 76C](samebath.md) implements this isometry on each contact. The arrival sequence, blank meters and contact durations are supplied. The generator alone does not build the apparatus that replaces meters.

## What a test could report

Take $E=2,W=1,L=8$. Separate readings are 1,2,3 with probabilities $1/16,14/16,1/16$. Every 16-pulse total is 32 in the periodic model. To avoid choosing a favorable lag, draw a uniformly random **distinct** pair of positions independently of each train. Measure the product $(Q_i-E)(Q_j-E)/W^2$ including every position. The expected score on a train of length $n$ is

$$
 \frac{\operatorname{Var}\sum_i Q_i-n\sigma^2}{n(n-1)W^2}
 \le \frac{W^2-n\sigma^2}{n(n-1)W^2}.
$$

At length 16 the periodic expectation is $-1/120$ and the fresh-store expectation is zero. The general ceiling at this variance is $-1/240$. The registered comparison targets zero correlation. It does not guarantee power at every point below the general ceiling.

Use $N=2^{20}$ independent trains with independent starting states, one pair per train. Keep every trial, including failed records. An unmeasured or overflow event needs an independently justified bound on its contribution. Ignoring every low reading in the example leaves an artificial positive mean error $1/15$. Calibrate source energy, meter errors including common drift, completeness, store width and reset between trains. For scores bounded by one in magnitude and combined absolute bias .0005, reject a nonnegative pair mean below $-.0005-\sqrt{2\log(1000)/N}=-.004130$ at one-sided risk .001. Multiple individual lags are exploratory. Consecutive pairs in a train are not independent replicates.

The program exponentiates each contact and propagates the auxiliary density matrix, inserting the signed first reading and summing over all intermediate meter outcomes. It also computes complete periodic histories and checks every block variance through length 48 at $10^{-9}$ tolerance for six periods. The [two-level stochastic contact](samebath.md) has lag-one covariance $-.5$. In 20,000 synthetic repetitions (seed 76004), the periodic store and the two-level contact were detected every time even under adverse shifts. A constant deposit and the fresh-store control never rejected. This establishes performance only for those designs.

## Where the argument stops

If input energies vary independently, the output can also vary independently. For example store the new input bit and give the previous one to the meter. Take each input to be 1 plus a fair bit and preload an independent fair bit. The outputs have the identical independent distribution with a one-step delay. The program enumerates this law. The bounded balance now constrains **output minus input**. It cannot force the separate output to be constant. An external reset, missing light or a powered amplifier similarly changes the balance.

The conditional fixed amount follows from the sharp input, bounded storage, total accounting and absence of correlations. No value in joule seconds follows. The next question is whether measurements of the trains can test the assumption of a sharp input without already assuming identical single-pulse deposits.
