# 76E · What the sum reveals about the source

[Index](README.md) · [Prior work and test design](trainlaw-protocol.md) · [Program](trainlaw.py) · [Data](trainlaw-data.csv) · [Sampling cost](trainlaw-tails.csv) · [Rare trains](trainlaw-samples.csv) · [Trials](trainlaw-trials.csv) · [Replay](README.md#replay)

How do we know the incoming pulse always carries the same energy? We assumed this in the [borrowing experiment](borrowed.md). Try weighing a whole train of pulses. An auxiliary with room for one spare energy unit can change the **total** by at most one, whether the train contains four pulses or four hundred.

If the pulses are independently prepared, a variation that keeps growing in the totals can reveal variation already present at the source. The receiver can rearrange which pulse pays for which mark. It cannot hide an unlimited variation inside a finite store.

![The exact output variance constrains the input standard deviation. Recovering the whole law through an exponential average is much harder.](trainlaw.png)

For 64 simulated pulses and one reused store, the exact output variance places the input standard deviation between .381 and .631 energy units. The value used to generate the data was .5. Those limits reflect the finite store. Real estimates must also include sampling and systematic error.

**Simplest check.** If the inputs all have the same sharp energy and the store has width $W$, all totals of a given length must fit into an interval of width $2W$. Two readings farther apart, after allowing for measurement errors, already contradict this model. A bounded average is useful if rare large errors make a single extreme reading unreliable.

## Physical assumptions and exact variance bound

Prepare $n$ independent copies of a pulse with the same distribution of nonnegative energy $X$. Allow superpositions of different energies. Let $A_n$ be the sum of the incident energies as an observable. The complete initial and final energy sums $A_n+H_i$ and $R_n+H_f$ have the **same probability law**, with $R_n$ the total energy recorded and $0\le H_i,H_f\le W$ the energies of everything else above a common baseline. Assume the two terms at each end commute. This follows from closed evolution intertwining those additive energies, with complete absorption and no uncounted external work. The range bound must include all reused auxiliary parts. It cannot be renewed after each pulse. No distribution for hidden intermediate paths is assumed.

With finite variances,

$$
 |\operatorname{sd}(R_n)-\sqrt n\,\operatorname{sd}(X)|\le W.
$$

Indeed adding either auxiliary changes a standard deviation by at most its own standard deviation, at most $W/2$. This is the reverse triangle inequality for centered variables applied independently at each end. Independence of incident preparations gives the factor $\sqrt n$. Thus $\operatorname{Var}(R_n)/n$ converges to the single-input variance. No independence of output records is needed. If they are stationary and uncorrelated at every lag, the input and output variances coincide. Identical independent output records would give an even stronger statement below.

## A test using bounded scores

From the total energy histogram define $\chi_R(u)=\mathbb E e^{iuR_n}$ and from a single input $\chi_X(u)=\mathbb E e^{iuX}$. Here $u$ is an analysis parameter with **inverse energy units**. There is no physical time step or assumed action in this computation. Then

$$
 \left|\arccos|\chi_R(u)|-\arccos|\chi_X(u)|^n\right|
 \le |u| W ,
$$

where the second angle means $\arccos\!\left(|\chi_X(u)|^n\right)$. Within each endpoint's joint distribution use the unit vectors 1, $e^{iuA_n}$ and $e^{iu(A_n+H_i)}$ in the probability inner product, or the analogous final vectors. The last two have projective angle at most $|u|W/2$. To see this, center the auxiliary phase at $uW/2$ and bound the real part by $\cos(|u|W/2)$ for $|u|W\le\pi$. Beyond that the angle bound is automatic. Apply the triangle inequality at each end and cancel the identical angle for the complete total. The small-$u$ limit recovers the variance bound.

For two independent measured totals $R_n,R_n'$ of the same length, the cosine of $u(R_n-R_n')$ has mean $|\chi_R(u)|^2$. A sharp identical input implies a mean **at least** $\cos^2(|u|W)$ for $|u|W\le\pi/2$. The bound is tight if the auxiliary has equal probability at its two endpoints and flips once during the train. No knowledge of the common incident energy is needed.

**Test.** Use $n=64,W=1,u=.25$, with $N=2^{15}$ pairs of independent complete trains. Require .005 total absolute score bias after separate calibration of total energy, store width, source repeatability, resets between trains, background, losses and missing readings. Include every pulse and count every train. Reject the sharp-input and closed-store model for a mean below

$$
 \cos^2(.25)-.005-\sqrt{2\log(1000)/N}=.913258 .
$$

The bounded score lies in $[-1,1]$, giving one-sided risk .001 with no fitted frequency. In 20,000 synthetic repetitions (seed 76005), the coherent source with energies 1 and 2 equally likely gave mean .35773 and was detected every time, including with adverse bias. The worst sharp input scored .93879 and was never rejected. At $u=2\pi$ integer differences give perfect aliasing, so this other comparison is blind. It was exploratory.

## What unlimited data could recover

Define $L_X(s)=\mathbb E e^{-sX}$ at each fixed $s>0$. The auxiliary exponential is between $e^{-sW}$ and 1. Bounding the identical total Laplace transforms at both ends gives

$$
 \left|\frac{1}{n}\log\mathbb E e^{-sR_n}-\log L_X(s)\right|\le\frac{s W}{n}.
$$

The limit for all $s>0$ determines the whole nonnegative input energy law by Laplace uniqueness. In particular if the output is also independent and identically distributed across all train lengths then its single-pulse energy law equals the input law. It need not be the **same event**. A stationary store that delivers the preceding fair bit and takes the new one reproduces independent histograms while rearranging the payments. This is a specialization of [known invariance to bounded endpoint terms](trainlaw-protocol.md). It cannot reconstruct the incident spectral phases or show that a count was caused by a particular packet.

**Why we would not use this estimator by itself.** Even in the delayed fair-bit example, with $N$ independent totals the relative standard error of the empirical exponential average is

$$
 \sqrt{\big[(L_X(2s)/L_X(s)^2)^n-1\big]/N}.
$$

At $s=1$ it rises from .030 at 16 pulses to 2.70 at 64 and over $3\times10^8$ at 256. The latter sample missed the exact per-pulse log transform by more than $1/n$ in 19,919 of 20,000 repeats. The deterministic $sW/n$ is **not** a confidence allowance for sample error. An equally centered source with probabilities $1/8,3/4,1/8$ on .5, 1.5 and 2.5 has the same variance .25 but a distinct log transform, about $-1.37269$ versus $-1.37989$. Full recovery would require more than the finite variance check.

## Simulation and adversarial controls

At each contact take equal input amplitudes on energies 1 and 2 with relative phase $i$, and a retained two-state auxiliary initially balanced coherently over 0 and 1. Rotate the two states of total energy 2 by $\exp(-.63 i\sigma_x)$ and identify the outgoing signal coordinate with the fresh recorded meter. That identification assumes a perfect transfer to the meter. The program evolves the full wave through four and eight contacts, independently propagates a matrix for each cumulative energy through 256 contacts, and checks energy blocks, transform inequalities and agreement to $10^{-8}$. The error column reports the direct comparison where evaluated and zero otherwise. Totals are measured only at the end. Ordinary quantum mechanics uses these same matrices. Classical independent bits with delayed readout give mean cosine .36692.

* Pair a random 1 and 2 in opposite order for each two launches. Each pulse separately has the same fair energy law as before. Every even train can have a constant total. This defeats the independence inference and produced no rejection.
* Replenish an auxiliary on every launch so a sharp 1.5 pulse can deliver 1 or 2 independently. An external source or sink pays the difference. That broken control gives the same binomial totals as the delayed variable source, with rejection in all repeats. The closure assumption is indispensable.
* A closed meter can report total energy accurately without revealing a unique frequency for every emitted pulse, especially when the source has a finite bandwidth. Here neither the source spectrum nor a universal action was derived.

**Decision.** It is possible to test for incoming variation with a cumulative instrument. The next problem is to distinguish intrinsic bandwidth from variation in energy per spectral component while keeping the finite-store guarantee.
