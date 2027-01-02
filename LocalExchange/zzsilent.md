# 88I · The cost of keeping only silence

[Index](README.md) · [Prior work and test design](zzsilent-protocol.md) · [Program](zzsilent.py) · [Data](zzsilent-data.csv) · [Stages](zzsilent-trials.csv) · [Paths](zzsilent-paths.csv) · [Sample](zzsilent-sample.csv) · [Replay](README.md#replay)

**A receiver can send clear answers to counters early and keep the rest of the wave circulating.** If the photon disappears before reaching either counter, the receiver knows how long it waited. In our 70/30 example the best guess on a loss is the same at every stage. The improvement over a coin flip comes from the prior odds alone.

At loss probability $1/n$ per visit with cap $n$, a single photon with [a surviving intermediate record](zzstores.md) pays a logarithm in its error rate. With only destructive exits and a silent history it pays **two powers of the logarithm**. The extra cost has a simple origin. Declaring an early answer makes it final. Avoiding almost all early mistakes forces the receiver to keep many uncertain waves alive for longer, exposed to loss.

![Mean error for a staged destructive decision and the visits saved by allowing early exits](zzsilent.png)

## Resource model and results

Keep the binary uniform source and the reversible optical sweep at fixed $0<p<1$, $0<T\le4$. Count each forward or inverse visit. All surviving path degrees of freedom travel with one carrier and can be mixed arbitrarily by known, lossless optics. After a visit the whole remaining carrier is erased with independent probability $\epsilon$, before any further operation. At a destructive exit the procedure ends. Before that there is only one external history, silence. Grant the exact time of an erasure and allow an optimal guess. No information from an inaccessible output, reference path or intermediate readout survives it. External randomization independent of the setting can be conditioned on. Assume a finite cap $n$ for the loss experiment.

1. With no loss the smallest **mean** number of visits to attain prior-averaged error at most $\delta$ is $\Theta_{p,T}(\log^2(1/\delta))$ as $\delta\downarrow0$. The worst-case depth of our construction is $O(1/\delta)$.
2. With loss $0<\epsilon\le1/2$, the minimum forced-decision error is
$$
 \Theta_{p,T}\left(\frac1n+\epsilon\log^2(1/\epsilon)\right).
$$
This is a rate statement with constants depending on the fixed device. The second term describes the small-loss regime. The proof counts every label, including guesses on erasures.

## Why very reliable decisions must leave a band of silence

**A local estimate.** First ignore erasures in the propagation. Let $F_t^+(x)$ be the probability of a final positive declaration by $t$ visits, meaning the answer $x>p$. Define $F_t^-$ analogously. Stopping paths can be routed to orthogonal idle outputs, so each cumulative probability is the squared norm of an output projection after $t$ padded operations.

Each programmed unitary and its inverse extend holomorphically into a fixed disk about $p$. The detunings have poles outside some such disk, and the ordered matrix series and inverse converge there on compact subsets. At $p$ the norm is one, so on radius $s$ small enough the norm is at most $1+Bs$ for fixed $B$, independent of added idle modes. A controlled direct sum has the same bound. Known intervening contractions do not increase it. For an amplitude vector $a(z)$, the analytic extension of the probability is $a(\bar z)^\dagger a(z)$. Thus each cumulative probability extends with modulus at most $\exp(2Bts)$, with no factor for the number of paths. This also applies to a lossless experiment storing intermediate results via a unitary dilation.

Suppose the integrated wrong declaration by $t$ on each side is at most $2\delta$. Put $H=\log(1/\delta)$. For all sufficiently small $\delta$ and
$$
 \lceil H\rceil\le t\le\lfloor\delta^{-1/2}\rfloor,\qquad r=cH/t ,
$$
both cumulative probabilities are below $1/4$ on $[p-r,p+r]$, for a sufficiently small constant $c>0$ depending on the pulse.

Here are details of the [polynomial growth argument](zzsilent-protocol.md). Choose $c$ so the disk of radius $256r$ is admissible, the interval is inside the prior, and $512Bc\le1/16$. Taylor approximation of degree $D=\lfloor H/(8\log16)\rfloor$ on the smaller interval has error at most $2e^{H/16}256^{-(D+1)}$ by Cauchy's estimate. On at least half the wrong half-interval the probability is at most $4\delta/r$, by integration. The standard Remez inequality on a subset of relative length at least $1/4$ bounds the maximum of the real polynomial by $T_D(7)\le14^D$ times its supremum there, where $T_D$ is the Chebyshev polynomial. This factor times $4\delta/r$ tends to zero because $r\ge cH\sqrt\delta$. It also sends the Taylor error to zero since $\log(256/14)/(8\log16)>1/16$. Apply to each label. In particular the probability of remaining silent through $t$ is at least $1/2$ at **every** point of the band. No assumption of a uniform conditional error was used.

**Mean visits.** Without loss the wrong-prefix hypothesis follows from the total error. The average survival probability is at least $r$. Sum $cH/t$ over this range to obtain the lower bound of order $H^2$. Randomized protocols are covered as well by averaging their analytic cumulative probabilities or by purifying their controls.

**Erasures.** For a fixed design with error $\delta$, first $\delta\ge\epsilon\min(p,1-p)$ since even a first-use erasure carries no setting information. Also $\delta\ge c_1/n$ by [88F](zzpasses.md). Thus the range of $t$ above is available for small $\delta$, and $(1-\epsilon)^t\ge1/2$ there. A wrong declaration by $t$ in the lossless network survives with at least this probability. Hence its wrong integral is at most $2\delta$ as required. At the next visit the erasure flag has probability density in the prior at least $\epsilon(1-\epsilon)^t/2$ throughout the silent band. Either possible guess is wrong on at least one half. Summing these disjoint loss events gives $\delta\ge c_2\epsilon\log^2(1/\delta)$. If $\delta\le\sqrt\epsilon$ this implies the stated loss term directly. Otherwise $\sqrt\epsilon$ itself dominates that order for small $\epsilon$. The bound holds for each deterministic design, hence for any independent random mixture. A measurement of an intermediate setting-dependent bit would invalidate the single silent history premise.

## A passive construction

Use $L$ stages. Stage $j$ uses $r_j=8(L-j)+1$ independent [88G binary comparisons](zzrescue.md) of length $b_j=2^{j+1}-3$ each. Route the wave to a final counter if at least three quarters of the votes agree. Otherwise proceed to the next stage. The last comparison is decisive.

The votes are encoded in **paths**. A single photon can occupy a tensor product of path labels realized as one large direct sum of optical modes. Apply the known preparation and its programmed calls to a fresh index, identically across all past indices. At fixed $x$ the amplitudes factor, so squared norms of the vote groups agree with independent binomial probabilities. No classical vote is available while the carrier is alive. A loss erases every unfinished index. This construction is expensive in modes.

For a given $x$, let $d=|x-p|$ and $e_j$ be the error of one comparison, bounded by $\min(1/2,C/(b_jd)^2)$ from 88G. For $k\ge3r_j/4$ wrong votes, the likelihood ratio against fair votes is $(2e_j)^k(2-2e_j)^{r_j-k}\le 2e_j$, by pairing factors and leaving at least one wrong vote. Hoeffding for the fair tail bounds the wrong stage probability by $2e_j\exp(-r_j/8)$. Its integral is $O(\exp(-r_j/8)/b_j)$, so summation gives $O(2^{-L})$. Deferral requires more than a quarter wrong votes. By Markov its integrated probability is $O(1/b_j)$. The mean visits are therefore $O(\sum_j r_j)=O(L^2)$ and the cap is $\sum_j r_j b_j=O(2^L)$.

For lossy operation the probability of any erasure is at most $\epsilon$ times the lossless mean visits by a union bound conditional on the lossless stopping path. Choose $2^L$ within constant factors of $\min(n,1/\epsilon)$ and small enough to fit the cap. This proves the upper rate even with crude loss guesses. Small budgets can use a fixed guess.

## Numerical controls and a test

Run **python3 -B LocalExchange/zzsilent.py**. In the two-stage control the first nine votes occupy $4^9=262,144$ paths. Explicit amplitudes and the second direct phase comparison agree with the binomial calculation to $5\times10^{-14}$. Larger runs sum the probabilities without building that optical network. At six stages the primary cap is 1,698. The lossless mean is 667.88 and error 2.26%. With inverse-cap loss the mean is 492.48, erasure probability 29.00%, error 11.91% and fair-guess error 15.38%. A separate simulation of 50,000 blocks, seed 8809, gave 11.86% error with standard error .145 percentage points. Doubling launch quadrature from 512 to 1,024 nodes per side changed reported values by under $2\times10^{-12}$ relatively.

The best guess on every loss stage in the primary test was label 1. The [stage table](zzsilent-trials.csv) exposes this. No benefit specific to the time tag is established by the fair-guess comparison. Fixing nine votes at every early stage also failed. Its early wrong exits persist as the cap grows. At eleven stages the fixed-confidence lossless error was 5.17%, compared with .071% for the increasing initial confidence.

As a test of the calculation, compare the primary six-stage loss record with the calibrated predictions, retaining all missed carriers. For 20,000 independent blocks the simultaneous two-sided 95% Hoeffding margins for error and loss probability are .01047 each. Reject the calibrated model on either discrepancy beyond that and verified systematic allowances. Confirm equal loss on **all** paths, independence of flags, complete absence of memory leaks, phase stability and source purity. The path expansion is far too large to presume this is an economical laboratory design. A phase-filter realization with a bounded number of live paths would make the result more useful.
