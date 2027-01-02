# 75P · What spread of energies must a hidden clock allow?

[Index](README.md) · [Prior work and test design](rmsclock-protocol.md) · [Program](rmsclock.py) · [Data](rmsclock-data.csv) · [Minors](rmsclock-minors.csv) · [Frequencies](rmsclock-frequencies.csv) · [Generator](rmsclock-generator.csv) · [Search](checks/rmsclock_search.py) · [Trials](rmsclock-trials.csv) · [Replay](README.md#replay)

Suppose we hide a clock in the apparatus so that an unchanging law inside it produces the sequence of four rotations. How fast would that **whole apparatus** need to move?

Include the clock and every unseen mode. If the signal always starts and ends in the correct arms, a score of .6000 requires at least **1.394 times the variance** of the programmed wave, rounded to three decimals. Equivalently the root mean square energy spread must be at least **1.181 times as large**, to the same precision. This is a lower bound for any autonomous imitation of those readings. The number measures a spread in frequencies or energies. It does not measure dissipated heat or the energy paid by the external programmer.

![The margin in the all-frequency proof and the scores from two fixed drives and a switched one](rmsclock.png)

A few fast components matter. Giving just 1.63% of the weight to two higher frequencies produces .36384 while keeping unit variance. That defeats the previous .2925 ceiling when its hard cutoff is removed. The new ceiling for unit variance is **.381**. No cutoff is needed, even on the clock.

## Model and result

Use the three random interruptions of [75O](staticturn.md). The five scaled times, including endpoints, are

$$
 \tau=(-L,-h,0,h,L),\quad h=\tfrac12\arcsin(.30),\quad L=\pi/4+h,\quad k=\sqrt{.91}.
$$

Use a fixed visible two-arm subsystem. Write $X,Y$ for its Pauli analyzers, $M=(X+Y)/\sqrt2$. The signed averages $u,v,w$ at the three inner times use $X,M,Y$ respectively, with $S=u-\sqrt2 k v+w$. Let $p_-,p_+$ be the probabilities of the wrong arm at the beginning and end. Each launch uses a constant self-adjoint generator on all modes including any hidden system. Launches may mix different preparations and generators independently of the stop choice. Define $V$ as the average of the within-launch energy variances in units $(\hbar\Omega)^2$. Equivalently use squared frequency in units $\Omega^2$ for coherent modes. Assume $V$ finite.

The following bound is sufficient for the comparison. It is not claimed sharp.

$$
 \boxed{ S\ \le\ .556 V-.175+18(p_-+p_+) . }
$$

Thus .6000 with perfect endpoints requires $V\ge .775/.556=1.39388489\ldots$. Conversely $V\le1$ and $p_\pm\le10^{-4}$ suffice for $S\le.3846$. Unlike the path argument in [75M](thirdclock.md), this result permits **arbitrarily fast exceptional launches** within the mean variance budget. A bound on mean standard deviation alone does not give that budget.

## Proof by a five-time matrix

Purify any mixed input with an idle reference and subtract the mean generator separately on each launch. These steps preserve visible probabilities and variance. Denote the global vectors at the five times by $\psi_i$. The inner products are determined by one centered spectral probability measure $\mu$ with second moment equal to this launch's variance. In particular $\psi_i=\exp(-iG\tau_i)\psi_3$ in one-based indexing. It suffices to verify two small inequalities for a Hermitian matrix $Z$.

Use the following first three rows of $10^5 Z$. Obtain the remaining rows by reversing both indices.

~~~text
 29069          -88695+135262i     43184-272004i      14702+138632i   -9790
-88695-135262i  1384047          -1960503+192588i     658325           14702-138632i
 43184+272004i -1960503-192588i   3821588           -1960503-192588i   43184+272004i
~~~

First form the ten-dimensional block matrix

$$
 O=\operatorname{diag}(-18|1\rangle\langle1|,\ X,\ -k(X+Y),\ Y,\ -18|0\rangle\langle0|).
$$

The [integer check](rmsclock.py) proves $Z\otimes I_2-O\succeq0$. Apply this inequality to the stack of the five $\psi_i$ with identity on every other mode. The left side of the comparison is the launch's expected score less the two wrong-arm penalties. For the upper side, with $v_j(E)=\exp(-iE\tau_j)$, we get

$$
 \sum_{ij}Z_{ij}\langle\psi_i|\psi_j\rangle
 =\int v(E)^\dagger Z v(E)\,d\mu(E).
$$

Second, for **every real** $E$, the same program proves

$$
 v(E)^\dagger Z v(E)\le .556 E^2-.175 .
$$

Integrate and average over launches to finish. This argument uses the visible Pauli algebra in the first inequality and one unchanging generator in the second. The [general theory of timed measurements](rmsclock-protocol.md) already treats the broader question of compatibility with bounded variance. Here the short matrix exploits the known analyzer relations.

## How to check both inequalities

1. Replace $k$ by .95394 and reserve $10^{-5}I$ for its error. Squaring rational endpoints shows $\sqrt2|k-.95394|<10^{-5}$. Turn the resulting Hermitian matrix into a real symmetric matrix by stacking real and imaginary parts. All 20 [leading minors](rmsclock-minors.csv) after scaling are positive by exact integer elimination. Sylvester's criterion proves the first check.
2. Reversing both indices leaves $Z$ unchanged and negates the time labels. The imaginary part of $Z$ therefore cancels in the quadratic form, which is a real sum of cosines. Above $|E|=20$, the sum of absolute cosine coefficients is already below the quadratic at 20. On $[0,20]$ use spacing .01. Enclose $h,L$ to $10^{-12}$ by rational series, using Machin's identity for $\pi/4$. Evaluate each cosine with outward-rounded integers after dividing the angle by 256. The alternating series through degree 16 with a bound on the next term and eight double angles give the enclosures.
3. A uniform curvature bound on the gap is $1.112+\sum_{ij}|\Re Z_{ij}|(\tau_i-\tau_j)^2$. Linear interpolation loses at most this bound times $.01^2/8$. Include timing-constant rounding as well. The [smallest remaining margin](rmsclock-frequencies.csv) exceeds .00569. Checking the nodes alone would have left a hole. The frequencies are deterministic proof checks.

The [optional search](checks/rmsclock_search.py) finds candidate matrices by linear programming with new constraints from negative eigenvectors. An early search restricted to real matrices at penalty 10 returned about .422 before certification. The complex search at penalty 18 returned .372523 on a finite grid **with a negative eigenvalue**. Neither is a proof. Rounding, padding the diagonal by .00050 and loosening the quadratic gives the independent certificate above. Reproduce the exploratory search separately with **python3 -B LocalExchange/checks/rmsclock_search.py**. The main program checks fixed integers and does not run this search.

## A constant four-mode drive that nearly reaches the bound

Start in the first of four basis modes, ordered by arm and then by partner. Use frequencies $\pm d,\pm b$, with equal weights in each opposite pair. For $b=4.4$ set total weight $w=(1-d^2)/(b^2-d^2)$ on the high pair. This gives unit variance. Solve $(1-w)\cos(2Ld)+w\cos(2Lb)=0$ to make the endpoints orthogonal. The solution used is $d\simeq.834114$, $w\simeq.01630145$. Map these orthogonal vectors into the two arms, and choose the remaining orientation by the explicit basis in the program. The [four by four generator](rmsclock-generator.csv) suffices to reproduce the example.

The three signed means are approximately .144583, −.055349 and .144583. Their score is .363837. This is numerical evidence of attainability near the upper bound. The intermediate orientation was selected by a search and held fixed for the other frequencies. Direct matrix exponentiation agreed with energy phases to better than $10^{-8}$ through $b=1000$. The high-frequency example and the bound apply equally to conventional quantum propagation and classical mode intensities.

## Prospective rejection

Use a separate spectral calibration of the entire device including the clock. A bound on the second moment about one common energy covers the average of the within-launch variances. A finite detector band without a tail bound cannot establish that calibration. Independently bound the wrong-arm rates by $10^{-4}$ each, stop errors by .001 scaled time and residual probability bias by .003 per setting. Keep every launch, positive event, missing event and timestamp. The timing allowance for mean sign is .002 by the commutator uncertainty inequality and $\mathbb E\Delta G\le\sqrt V\le1$.

For $n=16384$ independent launches per setting and $c=(1,-\sqrt2 k,1)$, reject the stated static model only when

$$
 \hat S>.3846+.008\|c\|_1+\sqrt{2\|c\|_2^2\log(1000)/n}
 \simeq .468148 .
$$

The one-sided risk is at most .001 conditional on calibration. In 20,000 synthetic runs per case, seed 75016, the broad example with adverse bias never rejected. The switched example with adverse bias and an over-budget constant drive both always rejected. This prospective rule and [75O](staticturn.md) are alternatives. If using both on one data set, allocate risk across them before testing.

**Decision.** Internalizing the clock carries a measurable lower bound on variance. This result supplies no derivation of $\hbar$, no prediction of one discrete transfer and no distinction between the two wave theories. Can we establish the same obstacle from a few direct overlaps without measuring an unbounded spectral moment?
