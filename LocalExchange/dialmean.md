# 65D · What if only the average wait matters?

[Index](README.md) · [Prior work and test design](dialmean-protocol.md) · [Program](dialmean.py) · [Data](dialmean-data.csv) · [Cutoffs and late reports](dialmean-tail.csv) · [Cuts](dialmean-cuts.csv) · [Trials](dialmean-trials.csv) · [Exact test](checks/mean_bound.py) · [Replay](README.md#replay)

Could a clock improve its results by making just a few people wait a very long time?

Allowing late reports helps, but there is a sharp price. For a four-position dial with a large mean delay of $\mu$ slots the best combined date and phase score falls short of 1.5 by about $1.578/\mu^2$. A clock optimized for a hard deadline of twice that mean has the larger leading cost $2.056/\mu^2$ when the deadline is a whole number of turns.

Measuring the mean presents a different problem. Move one report in a thousand from slot 512 to slot 32,768 in our [example](dialmean-tail.csv). Both scores stay exactly the same. The average wait rises from 49.34 slots to 81.60. Below we give a test that charges a fixed maximum penalty for late reports.

![The delay distribution of the finite test and the large-mean limit approached by two designs.](dialmean.png)

## The claim

Keep [65C's](dialdeadline.md) orthogonal slots and one normalized positive quadratic measurement. A pure input slot $j$ gives a timestamp $j+d$ with law $p_d$ on nonnegative integers independent of $j$. The dial reads the timestamp modulo $n$. There is also a phase estimate. Use [64Y's](datepairs.md) success fraction $P$ on uniform single dates and mean interference score $Q$ on pairs and four quarter turns. No relation between the phase label and actual absorbed energy is assumed.

Let $f_d=\sqrt{p_d}$ extended by zero on negative slots, $\mu=\sum d p_d$ in slots, $r=1/\sqrt n$ and $\delta=1+r-P-Q$. For fixed $n\ge2$ put
$$
 c_n=\frac{n^2-1}{12}\frac{1+2r}{2+2r},\qquad
 a=2.33810741\ldots,\qquad \mathrm{Ai}(-a)=0
$$
where $-a$ is the first negative Airy zero. For every sequence of such devices with finite means and $\delta\to0$ we have $\mu\to\infty$ and
$$
 \boxed{\liminf \mu^2\delta\ \ge\ B_n=c_n\,4a^3/27 .}
$$
Finite forward delay banks approach equality. Substitution at short waits can overestimate the required loss. The [half-line Airy constant](dialmean-protocol.md) is established. Here we justify its coefficient for a reward involving a periodic dial and interference at every intermediate separation.

## Why a tail cannot evade the bound

**1. Remove the periodic part.** The [65B histogram matrix](dialwidth.md) on all integer sites has convolution entries $K_d=(n-|d|)_+/n^2$ and extra diagonal one on multiples of $n$. Call it $H$. Let $w_j$ be proportional to $\mathbf1_{j\equiv0\bmod n}+r$, normalized to mean square one over a period. Since $Hw=(1+r)w$, substituting $u_j=f_j/w_j$ gives by expansion
$$
 \delta\ \ge\ 1+r-\langle f,Hf\rangle
 =\sum_{j\in\mathbb Z}\sum_{d=1}^{n-1}K_dw_jw_{j+d}(u_{j+d}-u_j)^2 . \tag{1}
$$
The zero extension includes the left boundary. If the means stayed bounded on a subsequence, $\sum_{j>J} f_j^2\le\mu/J$ would give a strongly convergent subsequence in square sum. At zero loss (1) forces $u$ constant by the positive nearest-neighbor terms and hence identically zero, contradicting normalization.

**2. Use only a first moment.** Consider a subsequence approaching a finite lower limit of $\mu^2\delta$. Set $h=1/\mu$, $U_j=u_j/\sqrt h$ and interpolate linearly at $x=jh$. The interpolants have bounded squared integral because $w$ is bounded below. Their derivatives have bounded squared integral by the nearest-neighbor terms in (1) divided by $h^2$. On compact intervals take a subsequence converging uniformly to $U$ with derivatives converging weakly in square integral, by the one-dimensional derivative bound and diagonal extraction. In particular $U=0$ on the negative axis and $U(0)=0$.

On compact intervals the weighted Riemann sums with weights $w_j^2$ converge to the ordinary integrals because the cell mean is one. The discrete mass beyond $x=R$ is at most $1/R$. Thus $\int U^2=1$. Taking limits on finite intervals before enlarging them gives $\int xU^2\le1$ on the positive half-line. Some mean can escape to very late dates. Equality of first moments is unnecessary.

**3. Check the coefficient.** Put $A_{jd}=K_dw_jw_{j+d}$ for positive $d<n$. The scaled sum in (1) is $\sum h A_{jd}G_{jd}^2$ with $G_{jd}=(U_{j+d}-U_j)/h$. For smooth compactly supported real $\phi$, bound each square below by $2G_{jd}d\phi(jh)-d^2\phi(jh)^2$. The mixed sum without the factor two is
$$
 \sum_j U_j\sum_d d[A_{j-d,d}\phi((j-d)h)-A_{jd}\phi(jh)] .
$$
The zeroth order term vanishes at every site since $dK_d=(n-d)K_{n-d}$ and $w$ is periodic. Taylor expansion leaves $-h\sum_j U_j\phi'(jh)\sum_d d^2 A_{j-d,d}+O(h)$ for fixed $n,\phi$ by the local uniform bound. The cell means of both incoming and outgoing sums of $d^2 A$ equal $c_n$, since the cell mean of $w_jw_{j+d}$ is $(1+2r)/(2+2r)$ for each of these shifts. The lower limit is therefore at least
$$
 c_n\left(2\int U'\phi-\int\phi^2\right).
$$
Take the supremum over $\phi$ to obtain $c_n\int |U'|^2$. The cancellation matters. Averaging a varying coefficient in a derivative energy without this check could give the wrong bound.

**4. The half-line cost.** For $b>0$ the lowest Dirichlet eigenvalue of $-\partial_x^2+bx$ on the positive half-line is $a b^{2/3}$. Rescale $x$ and solve the decaying equation. The first root gives a nodeless ground state. Consequently
$$
 \int |U'|^2\ge a b^{2/3}-b\int xU^2\ge a b^{2/3}-b .
$$
Optimizing gives $b=(2a/3)^3$ and $4a^3/27$. The normalized ground state proportional to $\mathrm{Ai}((2a/3)x-a)$ has mean one by differentiation of the eigenvalue in $b$.

**5. Attainment.** Cut off this positive profile smoothly at large $x$. Exponential decay makes the errors in norm, derivative norm and first moment tend to zero. Sample at $jh$ for $j\ge0$, multiply by $\sqrt h\, w_j$ and normalize. For each fixed cutoff Riemann sums give the norm and first moment limits and (1) divided by $h^2$ tends to the derivative energy times $c_n$. The finitely many differences crossing zero contribute $O_n(h)$ to the scaled energy because the profile vanishes there. Use the [finite Fourier mixer](dialdeadline.md) to make (1) an equality. Taking the mesh small and then the cutoff large gives a matching sequence. For a specified growing budget, first rescale the cutoff profile to have mean slightly below one, sample with reciprocal budget and finally let that slack vanish.

For $L$ a multiple of $n$ the optimal deadline matrix is invariant under reflection about $L/2$. Its positive principal vector is unique and symmetric so its mean delay is exactly $L/2$. By [65C](dialdeadline.md) that design gives $\mu^2\delta\to c_n\pi^2/4$. For four positions this is 2.05617 against 1.57800.

## A bounded test

A finite sample cannot certify an arbitrary unbounded mean. Instead score
$$
 S=P+Q-\mathbb E[\min(d,32)]/64,\qquad n=4 .
$$
Only single-date trials pay the penalty. Long delays are charged half a point even if we know only the dial reading and the fact that the delay exceeded 32. This measures a different statistic from the asymptotic product.

Subtract the diagonal price $\min(j,32)/64$ from the nonnegative-slot restriction of $H$. Its largest quadratic form on unit vectors is the supremum of $S$ by the histogram bound, taking absolute values and approximating by finite receivers. Cut just before slot 64. Restriction to the first block gives a lower bound. For an upper bound replace every term crossing the cut by $2K_d f_i f_{i+d}\le K_d(f_i^2+f_{i+d}^2)$. This adds the missing weights to each block's diagonal. The right block has upper bound $1.5-.5+6/16=1.375$ since at most three edges from any site cross the cut. Exact rational elimination on the two finite left matrices at cuts 64 and 80 gives
$$
 1.39316953806\le\sup S<1.39316953807 .
$$
Run **python3 -B checks/mean_bound.py** here. A [floating calculation](dialmean-cuts.csv) at 128 sites reversed the order by $2.2\times10^{-16}$ through rounding. Only the rational bounds set the decision line.

### Simulations and experiment

The shortest ordinary design calculation is to diagonalize the [histogram matrix](dialwidth.md) minus a linear price per slot. The [banded solve](dialmean-data.csv) uses price $c_n/s^3$ and $12s$ sites. At $s=128$ the four-position optimized product is 1.55352 and the periodically weighted Airy profile gives 1.55668. All five dial sizes agree with the asymptote within 3%. The unweighted profile gives a loss near .25 for four positions. At $s=32$, ending the weighted profile abruptly at $3s$ inflated the product to 3.992. Ending at $8s$ and $12s$ changed it by less than $4\times10^{-8}$. An isolated late tap beyond interference range changes the mean when moved by whole turns while leaving both scores unchanged.

For the capped experiment use the finite lower-bound splitter, a common Fourier mixer and all time and port bins. The simulation propagates waves for every single date, pair and input phase independently of the bound. Classical normalized power and standard one-excitation probabilities give the same means. They require different assumptions about individual events.

| Device | Mean delay on single dates | Expected capped score | Simulated score |
|---|---:|---:|---:|
| 64 paths | 3.62417 | 1.393170 | 1.392509 |
| 2% power on a new path at 64 | 4.83169 | 1.380306 | 1.382933 |
| Secret preparation flag | 0 | 2 | 2.005595 |

The flag selects direct detection for single dates and the phase analyzer on pairs. The individual phase score can exceed one, so even a simulated sum above two is possible. Run **python3 -B dialmean.py**, seed 65004. Keep overflow reports at the capped cost. For an unusable or absent output assign the minimum possible score, $-.5$ on a single date and $-1.25$ on a pair. Include their effect in the independent error budget. Calibrate slot origin, translation of the delay histogram, mode overlaps, phase, path loss, recovery, late arrivals, pulse purity and isolation from source controls.

Use 100,000 independent launches per family. Reject for $S>1.45316953807$ with total adverse bias at most .015. The two score ranges have lengths 1.5 and 3, so sampling risk is at most $\exp[-2(100000)(.045)^2/11.25]=e^{-36}$ plus calibration risk. For the flagged control the missed rejection bound replaces .045 by $2-1.45316953807-.015$ and is below $e^{-5000}$. These are prospective tests of a common measurement. No laboratory data or departure from quantum theory has been established.

**Decision.** The geometry reduces the optimization to the shape of one function. It still assumes a wave, clock, coherent coupling and rule for records. Stop optimizing clock scores for now. The outstanding question is how a clock can accompany a measured energy transfer to a definite receiver.
