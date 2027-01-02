# 89B · How many waits are enough?

[Index](README.md) · [Prior work and test design](finitewait-protocol.md) · [Program](finitewait.py) · [Data](finitewait-data.csv) · [Settings](finitewait-settings.csv) · [LP checks](finitewait-lp.csv) · [Count scan](finitewait-scan.csv) · [Broken control](finitewait-trials.csv) · [Replay](README.md#replay)

**How many waiting times would you put on the dial?** Suppose you know that at most seven excitations can enter a device. Choose either a quarter or three quarters of a half-cycle, equally often. Every occupied input now gives a warning at least half the time. Four excitations warn every time. That difference matters if you want to use the number of warnings to estimate the number of nonempty launches.

With four waits at the odd eighths of a half-cycle you get exactly one warning in two on average, for **every** positive count up to seven. Four suitably reweighted settings can even give four warnings in seven. The two designs behave very differently at count eight.

![Minimum delay settings by count cap and the first failure for the seven-count designs](finitewait.png)

A half-cycle here means $\pi/\Omega$, set by a calibrated angular frequency increase $\Omega$. The measured event is a dark-port warning of the **control** interferometer. It is not a count of absorbed photons. The result uses the [two-order comparison](delaylift.md), not the separate test in that note.

## Three distinct tasks

Let the largest possible occupation be $M\ge1$ and let $q$ denote the probability of positive occupation. The delay angle $\theta=\Omega t\ge0$ is drawn independently of the incoming state. Set $c_n=\mathbb E\cos(n\theta)$. For occupation n the two branch amplitudes differ by a factor $e^{-in\theta}$. Their minus port has mean probability $w_n=(1-c_n)/2$. Different occupation sectors remain orthogonal, so the overall probability is the mixture of these values, even with coherence. In particular $w_0=0$. The shortest conventional calculation is the squared distance of the two branch vectors divided by four. A single frequency translation of a classical wave gives the one-cycle phase. The multiple $n$ is an additional physical input.

| What the apparatus must achieve | Minimum number of settings | Construction |
|---|---:|---|
| Overall warning probability exactly $q/2$ | $\lceil(M+1)/2\rceil$ | Fold a rotated regular polygon with $M+1$ vertices |
| Overall warning probability at least $q/2$ | $\lceil(M+1)/4\rceil$ | Use the odd multiples of $\pi/(2K)$ up to $\pi$ with equal weights, K the indicated count |
| Largest worst-case warning, equal to $q(M+1)/(2M)$ at the optimum | $\lceil M/2\rceil$ | Fold the nontrivial $(M+1)$th roots of unity |

Folding means that equal cosines from angles $\theta$ and $2\pi-\theta$ use the same physical wait, with their probabilities added. Zero delay counts as a setting. The best worst-case design above happens to be calibrated on every occupied sector. For $M=7$ its angles in units of $\pi$ are $1/4,1/2,3/4,1$ with respective probabilities $2/7,2/7,2/7,1/7$. A higher minimum rate here requires waiting longer than the exact-half construction.

## Deadline and proof

**Exactly one half.** The minimum possible latest delay is
$$
         T_{\rm last}=\frac{\pi}{\Omega}\frac{M}{M+1}.
$$
This is an application of the [Gilbert–Smyth extremum and quadrature](finitewait-protocol.md). Here is a short proof. For $j=0,\ldots,M$ choose angles $(2j-M)\pi/(M+1)$ with equal probability and take absolute values. The geometric sum of each power from 1 through M is zero. This gives the deadline and the first row of the table.

Conversely symmetrize any candidate angles about zero. The moments $\mathbb E e^{ik\theta}$ now vanish for $1\le |k|\le M$. Form $P=\sum_{j=0}^{M-1} v_j e^{ij\theta}$ with $v_j=(-1)^j\sin((j+1)\pi/(M+1))$. Orthogonality gives $\mathbb E|P|^2=\sum v_j^2$ and $\mathbb E[\cos\theta\,|P|^2]=\sum_{j=0}^{M-2}v_jv_{j+1}$. Their ratio is $-\cos(\pi/(M+1))$, by the sine addition formula with zero boundary values. A shorter window would have every cosine strictly larger than this average. Without an occupation cap let M grow. A uniform angle in $[0,\pi]$ reaches the limiting deadline, and no finite menu suffices.

**How many delays?** For K settings with probabilities $p_j$ form $M+1$ real unit vectors indexed by $l=0,\ldots,M$, concatenating the pairs
$$
      \sqrt{p_j}\,(\cos(l\theta_j),\sin(l\theta_j)).
$$
Their Gram matrix G has entries $c_{|l-l'|}$ and rank at most $2K$. At exact half they are orthogonal, so $2K\ge M+1$. For the weaker floor, off-diagonal entries lie in $[-1,0]$. Their squared sum is at most minus their sum, hence at most $M+1$ by positivity on the all-ones vector. Therefore $\mathrm{Tr}(G^2)\le2(M+1)$. Cauchy–Schwarz on the eigenvalues gives rank at least $(M+1)/2$. This is the familiar [Rankin bound](finitewait-protocol.md). It proves the second minimum. With the stated K odd-angle nodes, averaging the $2K$ roots of $z^{2K}=-1$ before folding gives zero through order $4K-1$ except $c_{2K}=-1$, which is allowed. At $4K$ a signal is invisible.

**Best minimum.** Positivity gives
$$
 0\le\mathbb E\left|\sum_{j=0}^M e^{ij\theta}\right|^2
    =(M+1)+2\sum_{n=1}^M(M+1-n)c_n .
$$
Thus some $c_n\ge-1/M$. Equality in this worst-case bound requires all $c_n=-1/M$, attained by choosing uniformly among the M nonidentity roots of order $M+1$. The Gram matrix then has one zero eigenvalue and M equal positive eigenvalues, so $K\ge\lceil M/2\rceil$. Folding attains that count. The displayed squared sum also forces every optimal node to be a nonidentity root. The moments fix the folded weights by finite Fourier inversion. This gives a latest angle of $\pi$ for odd M, $\pi M/(M+1)$ for even M.

**A nuance about time.** The exact-half deadline is not a lower bound for the floor alone. At $M=3$ one angle $\pi/2$ gives $(1/2,1,1/2)$, earlier than $3\pi/4$. For unbounded integer occupation even the weaker half guarantee needs the full half-cycle. To see this, fold and symmetrize as before. If every $c_n\le0$, the squared sum inequality for every M implies $\sum_{n\ge1}|c_n|\le1/2$ by monotone convergence. The measure has continuous density $(1+2\sum c_n\cos(n\theta))/(2\pi)$ by absolute convergence and uniqueness of Fourier coefficients. It cannot vanish on an open arc. A zero requires equality in the bound and $\cos(n\theta)=1$ for every strictly negative coefficient. Thus its support reaches $\pi$. We make no general optimal-duration claim for the finite floor menu.

## Attacks and experimental precision

* The first blind count for the seven-count exact-half schedule is 16. Count eight gives certainty instead of one half. The best-minimum schedule misses eight entirely. With a certified tail $\Pr(n>M)\le\tau$, a calibrated design with occupied response $s$ has $|\Pr(-)-s q|\le\max(s,1-s)\tau$. A mean limit alone gives only the conservative $\tau\le\mathbb E n/(M+1)$. It cannot certify a hard cutoff.
* If the source knows the setting, it can send one excitation at $\pi/4$ and three at $3\pi/4$. Both marginals look fair and the three-count exact-half schedule warns only .146447 of the time. Randomize independently after preparation and keep full gate, loss and timing records.
* An angle error bounded by $\epsilon$ adds at most $M\epsilon/2$ systematic warning error below the cap. A total variation error in the setting weights adds its own size. Calibrate the delay, lift, control-path visibility, occupation tail, pump and background independently. For a fixed seven-count experiment compare the three schedules on the same preparation with $q$ independently calibrated. With $q=1$ the exact-half and best-minimum rates differ by $1/14$. On 50,000 independent launches per design, three simultaneous two-sided Hoeffding margins at family error .05 are $\sqrt{\log(120)/100000}=.00692$ each. Add the calibration costs, including uncertainty in $q$, before rejecting either predicted equality or the one-sided floor. Count missing control readings adversarially. A null checks the specified receiver with its cap. It cannot establish an integer spectrum.
* A directly programmable number-selective phase could change all occupied components by $\pi$ in one comparison. The menu bounds apply only to the two-order apparatus with its linear phase law. That law assumes the integer dependence whose physical origin we want to explain.

Run **python3 -B LocalExchange/finitewait.py**. Seed 89002. The separate branch calculation shifts wave amplitudes on a positive frequency grid and keeps every new output bin. The maximum discrepancy from the cosine model was below $3.1\times10^{-15}$ over the tested settings and counts. A linear program on grids of spacing $\pi/[16(M+1)]$ reproduced the minimax rates within $3.2\times10^{-14}$ for 18 caps through 24. All exact-half grids at the deadline were feasible, and all grids truncated by one step failed. Only the proof establishes the continuous optimum.

**Decision.** The half-cycle is necessary without a cap. A finite cap permits an exact, shorter digital comparison. For a fixed cap the strongest design can be simpler than the conventional half-rate menu. The assumption about occupation is doing crucial work. The next question is what this same experiment can say if the phase shift is allowed to vary continuously.
