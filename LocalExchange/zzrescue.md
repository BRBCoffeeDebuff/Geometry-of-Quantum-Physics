# 88G · A lost photon and a shorter retry

[Index](README.md) · [Prior work and test design](zzrescue-protocol.md) · [Program](zzrescue.py) · [Data](zzrescue-data.csv) · [Survival](zzrescue-trials.csv) · [Sample](zzrescue-sample.csv) · [Replay](README.md#replay)

**After a lost photon, try a shorter journey.** A failed long trip need not spoil the whole trial. Keep some time in reserve and use a fresh photon for a shorter trip. Repeat with shorter trips until a photon arrives or the budget runs out. This helps most when the loss per visit is already small.

For the 70/30 device at duration 4, allow 512 visits. At loss probability $1/512$ per visit, trying the longest path once and guessing fairly on a miss gives 20.45% error. Shorter retries reduce this to 2.47%. But at loss .005 the retry scheme gives 5.45%, and using the whole budget for fresh array measurements gives 2.88%. Even a receiver with the best possible scaling need not be a good choice for a given experiment.

![Retry decisions and their scaling with the pass cap for four calibrated loss laws](zzrescue.png)

## What is proved

Use the [88F](zzpasses.md) binary experiment. Each scheduled call acts on one carrier, either forward or inverse, then erases **the entire carrier** with independent probability $\epsilon$. The erasure flag is visible. No record from the lost carrier is returned. An external memory can be protected and may be entangled with the carrier. The device acts on the carrier only. Any coherent control inside the queried transformation must itself be in the erasable input space. Known operations between calls, measurements, feedback and replacement carriers are free in the pass count. Each simultaneous carrier costs a separate use.

For fixed $0<p<1$ and $0<T\le4$, under the uniform prior, with a forced guess and a hard cap $n$ on calls, the optimum over these receivers satisfies, uniformly for $0\le\epsilon\le1/2$,

$$
 R^*_n(\epsilon)=\Theta_{p,T}\left(\max\left\{\frac1n,\sqrt{\frac{\epsilon}{n}}\right\}\right).
$$

Thus the inverse-pass rate survives if and only if $n\epsilon$ stays bounded along an asymptotic sequence. Fixed positive loss restores inverse-square-root behavior. The constants can depend strongly on the pulse and gains. The statement counts device uses, with no claim of optimal source cost or optical depth.

## A limit even with noiseless memory

The [ideal pass bound](zzpasses.md) still holds since erasure can be simulated after an ideal use. For positive loss the other bound uses the [known adaptive erasure bound, Eqs. (B18)–(B19)](zzrescue-protocol.md). Here is its local argument. Let $G=iU^\dagger\partial_x U$ for one chosen call and subtract the midpoint of its spectrum by choosing the unobservable overall phase at the operating point. Write $\Delta$ for the spectral width. The inverse has the same width. In a dilation, send the input through $U$ with amplitude $\sqrt{1-\epsilon}$ or into an inaccessible environment with amplitude $\sqrt\epsilon$, leaving an orthogonal flag. In the loss branch one may rotate the lost state arbitrarily in that environment. Choose its local derivative to be $+i(1-\epsilon)G/\epsilon$ at the identity there. This leaves the channel unchanged. The two branches give

$$
 V^\dagger V'=0,\qquad V'^\dagger V'=(1-\epsilon)G^2/\epsilon .
$$

Here $V$ is the one-use isometry and primes denote local derivatives. Differentiate the full purified circuit. The term from each use is orthogonal to each earlier term, because contracting at the later differentiated use gives $V^\dagger V'=0$. Measurement records can be stored coherently with classically selected calls in separate recorded branches, choosing gauges separately there. Each derivative term has squared norm at most $(1-\epsilon)\Delta^2/(4\epsilon)$. Thus the infinitesimal trace distance of accessible outputs is at most $\sqrt{n(1-\epsilon)/\epsilon}\,\Delta\,|dx|/2$, by pure-state distance and contraction. The argument is pointwise and permits a varying generator.

Take a finite upper bound $D$ on the widths near the tie. The two settings $p\pm d$ have output trace distance at most $dD\sqrt{n(1-\epsilon)/\epsilon}$. Paired error is at least $1/4$ for $d\le\sqrt{\epsilon/[n(1-\epsilon)]}/(2D)$. Integrate over both sides as in 88F. This lower bound requires no estimator, local unbiasedness or normal approximation.

## A constructive upper bound

**One surviving attempt.** For integer $j\ge2$ choose $M=2^j-1$ coherent paths in [88F's sine receiver](zzpasses.md), costing $b_j=2^{j+1}-3$ calls. Set $b_1=1$ and use the single array at that stage. Write $d=|x-p|$. Conditional on survival the wrong-answer probability $e_j$ obeys, with uniform positive constants,

$$
 1/2-e_j\ge c\min\{b_jd,1\},\qquad e_j\le C/(b_jd)^2 .
$$

To check the first bound, put $\theta=\pi/(M+1)$ and let $s=|\varphi-\pi/2|$. By [88B](zerotrace.md), $s\ge c_0d$. Summing the sine series gives the phase density

$$
 K(t)=\frac{\sin^2\theta}{2\pi(M+1)}
       \frac{1+\cos((M+1)t)}{(\cos t-\cos\theta)^2}
$$

with removable zeros in the denominator. The correct-answer margin starts at zero and has derivative $K(s)-K(\pi-s)$ for $0\le s\le\pi/2$. Because $M+1$ is even, the numerators agree and the derivative is nonnegative. On $0\le s\le\theta/2$ the numerator factor is at least 1, $\sin\theta\ge2\theta/\pi$, and $|\cos s-\cos\theta|\le\theta^2/2$. The ratio $K(\pi-s)/K(s)$ is at most $[(1-\cos\theta)/\cos\theta]^2<.18$ for $M\ge3$. Thus the derivative there is at least a constant times $M$. The second bound follows from the phase second moment in 88F since a mistake needs a phase slip of size at least $s$. For the one-call receiver use 88B and enlarge $C$.

**A list of decreasing attempts.** Choose the largest $a$ with $B_a=\sum_{j=1}^a b_j=2^{a+2}-4-3a\le n$ and $\epsilon b_a\le1$. Put $b=b_a$. It is within constant factors of $\min(n,1/\epsilon)$, interpreting the latter as $n$ at zero loss. Run $a,a-1,\ldots,1$ up to the first surviving attempt. Guess fairly if all die. The first attempt survives with probability at least $e^{-2}$, since $\log(1-\epsilon)\ge-2\epsilon$. All others have nonnegative margin. Hence the list has margin at least $c'\min(bd,1)$.

Each failure probability is at most $\epsilon b_j$ and $b_{j-1}<b_j/2$. Reaching attempt $a-r$ costs probability at most $2^{-r(r-1)/2}$. Since $b/b_{a-r}\le4\cdot2^r$, summing the second error bound over stages gives list error at most $C'/(bd)^2$. The probability of losing all $a$ attempts also satisfies this bound by the same product and $d\le1$. The constants are finite because the quadratic exponent beats the geometric growth.

**Repeat independent lists.** Fit $K=\lfloor n/B_a\rfloor$ lists and take a majority, breaking ties fairly. Thus $K$ is comparable to $n/b$. For $d\le1/b$ integrate the Hoeffding error $\exp(-c''K b^2d^2)$ to obtain $O(1/(b\sqrt K))$. For $d>1/b$ take the smaller of $\exp(-c''K)$ and $2C'/(bd)^2$, the latter by Markov on the number of wrong list answers. The integral of this minimum is $O(\exp(-c''K/2)/b)$ by splitting where the bounds coincide. This proves the claimed rate in all loss regimes. The shorter retries matter when a single long attempt still has substantial probability of failure.

## Tests, time and possible failure

Run **python3 -B LocalExchange/zzrescue.py**. For each fixed launch the algorithm combines [the independently checked phase probabilities](zzpasses-trials.csv) with the probability of first survival on each path, then evaluates the binomial majority tail. The cap includes idle scheduled uses after an erasure within a path. Costs drop when earlier attempts succeed. Doubling quadrature from 512 to 1,024 nodes per side changed the compared integrated probabilities by less than $4\times10^{-14}$. No independence of quadrature points is assumed.

At cap 512 and loss .005 the design uses two lists starting at 125 calls each. The mean is 314.36 scheduled calls and 3.21 photons, including the first. In a separate 60,000-block simulation with geometric loss times, seed 8807, the means were $314.30\pm.21$ and $3.210\pm.0044$, and error was $.05407\pm.00093$ (standard errors). The full list survival probabilities and all three pulse settings are retained.

For a lab comparison fix that case and contrast retries with 512 fresh array calls per block. Under the stated loss model fresh calls have an advantage of .02566. With 20,000 independent blocks per arm reject no advantage above .01224 plus the hard differential bias allowance, one-sided at .05. Time each scheduled use and the replacements independently. Measure path-dependent loss, flag reliability, inverse calibration, recovery and false counts. Include all missed carriers, deadline guesses and multiple counts in the record. A null tests the hardware model. An accessible environmental signal, a protected phase-carrying control inside the device or a bypass with different loss would require a new channel analysis.

The calculation prices the signal in visits. The initial photon, each replacement and any fuel for the controls remain independent physical inputs. A final question is how many separate photons a nearly optimal experiment really needs when the visits themselves are cheap.
