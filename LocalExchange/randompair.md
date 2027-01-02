# 89W · A hidden constraint on an entire run

[Index](README.md) · [Prior work and test design](randompair-protocol.md) · [Program](randompair.py) · [Data](randompair-data.csv) · [Proper subsets](randompair-marginals.csv) · [Remainder classes](randompair-classes.csv) · [Predictive law](randompair-prefix.csv) · [Checks](randompair-trials.csv) · [Block sizes](randompair-size.csv) · [Precision](randompair-budget.csv) · [Replay](README.md#replay)

Give seven photons three equally spaced frequencies, labeled 0, 1 and 2. In the first preparation each photon is the same equal-amplitude pulse with a common unknown start. In the second preparation coherently retain only strings whose total label is divisible by three. Randomize the common time origin in both cases.

**Every measurement on any six photons has exactly the same distribution in both preparations.** Yet all seven labels together distinguish the two sources with success probability $5/6$ for equal prior odds. Just add them up and take the remainder after division by three.

![Any six have identical histograms. Adding the seventh reveals a constraint on the total.](randompair.png)

In fact, under exact agreement on every proper subset and after the time average, the distribution of this remainder is the **only** remaining freedom. We also give a more modest experiment. A random pair can be checked against a common-clock model without assuming independent emissions. That certifies the pair's predictions, while the seven-photon example shows why it cannot reconstruct the entire source.

## The clock model and what is measurable

There are $N$ labeled systems, each with one photon and the same $d\ge2$ equally spaced frequency modes. Write $D=d-1$, $|t_\theta\rangle=d^{-1/2}\sum_{j=0}^D e^{ij\theta}|j\rangle$. Averaging a common timing displacement over a beat period removes coherences between different **total** indices, preserving coherences within a total. Write $\mathcal G$ for this operation and set

$$
\Omega_N=\mathcal G\!\left((|t_0\rangle\langle t_0|)^{\otimes N}\right).
$$

For each total $s$, let $c_{N,s}$ count the strings with that sum and $|B_{N,s}\rangle$ be their normalized equal superposition. Then $\Omega_N$ is the mixture of those directions with weights $u_{N,s}=c_{N,s}/d^N$. A time-averaged state predicts exactly the original probabilities for any effect invariant under common translation. Trace distance $\mathcal D(\rho,\tau)=\|\rho-\tau\|_1/2$ between averaged states gives the largest possible event-probability difference for such effects. The optimal sign projection is block diagonal too.

[Known reference-frame, marginal and thermalization results](randompair-protocol.md) motivate this comparison. In particular the equal superposition in each sum is different from the maximally mixed shell in [Singh and Cerf, Appendix E](https://arxiv.org/pdf/2604.09410#page=21). The modular example is a clock-averaged version of a familiar GHZ ambiguity. The argument below concerns the exact family compatible with this specific reference.

## Classification of the missing information

Let $N\ge3$ and let $\tau$ already be averaged over the common time. Suppose **every** $(N-1)$-system reduction is $\Omega_{N-1}$, with labels retained. This includes the case where all time-invariant tests on every such reduction agree, since reduction commutes with averaging. We require no prior permutation symmetry. For each remainder $a=0,\ldots,d-1$, define

$$
\Omega_N^{(a)}
=d\sum_{s\equiv a\pmod d} u_{N,s}\,|B_{N,s}\rangle\langle B_{N,s}|.
$$

Each is normalized because one independent uniform coordinate makes the sum uniform modulo $d$. Then exactly the following states are possible,

$$
\tau=\sum_a w_a\Omega_N^{(a)},\qquad w_a\ge0,\qquad\sum_a w_a=1 .
$$

**Proof.** Every two-system reduction passes the [89T projection](pairarrival.md) with probability one. Positivity forces each vector in the support of $\tau$ to pass every such projection. Holding the other coordinates fixed, its amplitudes agree on all pairs with equal sum. Any two strings with the same total are connected by moving one unit at a time from a coordinate in surplus to one in deficit, staying inside the band. Therefore each total has just one possible direction $|B_{N,s}\rangle$. Time averaging has already removed all cross-total terms.

Call the total weights $p_s$, and set $f_s=p_s/u_{N,s}$. Tracing out the last coordinate, the diagonal probability of each particular remaining string of sum $t$ is $d^{-N}\sum_{j=0}^{d-1} f_{t+j}$. Hence

$$
\sum_{j=0}^{d-1} f_{t+j}=d,\quad 0\le t\le(N-1)D.
$$

Subtract neighboring equations to get $f_{t+d}=f_t$ everywhere in range. The first window sums to $d$, so $w_a=f_a/d$ is a probability law. Conversely these periodic weights give exactly the desired diagonal **and** all equal-sum coherences by the same formula. The states are symmetric and any coordinate can be removed. Smaller reductions then agree by further tracing. This proves both directions.

The remainder sectors have disjoint supports. Therefore

$$
\mathcal D(\tau,\Omega_N)=\tfrac12\sum_a |w_a-1/d|\le1-1/d .
$$

A single occupied remainder attains the bound. The equal-prior optimal success probability is $1-1/(2d)$. One can read out this distinction using independent frequency measurements and classical addition. The short argument is a sliding sum identity. [Aloy, Fadel and Tura, Theorem 1](https://arxiv.org/pdf/2001.04440#page=3) treat general symmetric marginal compatibility. No uniqueness beyond exact hypotheses is asserted.

## A direct pair comparison with errors

Let $\rho$ denote the common-time average of a random ordered pair of distinct arms. Randomly permuting the labels first gives the same pair. Let $p_s$ be the observed sum distribution, $t_s=u_{2,s}$ the triangular target, and $e_s$ the joint probability of sum $s$ and rejection by the normalized coherent direction $|B_{2,s}\rangle$. These are compatible measurements. Put $\epsilon=\sum_s e_s$. For this pair even an arbitrary correlated source obeys

$$
\begin{aligned}
\tfrac12\sum_s\bigl(|p_s-e_s-t_s|+e_s\bigr)
&\le \mathcal D(\rho,\Omega_2)\\
&\le\tfrac12\sum_s\sqrt{(p_s-t_s)^2+4t_se_s}\\
&\le V(p,t)+\sqrt{\epsilon},
\end{aligned}
$$

where $V$ is total variation. The lower bound is the observed classical distance. For a pure block of mass $p_s$, diagonalizing its difference from the target on their two-dimensional span gives the middle expression exactly. For a mixed block decompose its normalized state into pure ones, retain the same weight $p_s$ in each comparison, and apply convexity of trace norm and concavity of square root. A zero-mass block contributes $t_s/2$. The last step uses Cauchy–Schwarz. Separating the accepted and rejected directions incoherently attains the lower bound. A coherent superposition with the same weights attains the upper one. These endpoints concern arbitrary pair states, with no promised longer extension.

### A finite instrument budget

At $d=3$ take one randomly chosen pair from each of 50,000 independent identically prepared blocks. Read its sum and the joint rejection flag. Zero flags and illustrative sum counts $(5556,11111,16667,11111,5555)$ give empirical variation 0.00001556 from the target. Assume the recorded joint law is within 0.0005 in total variation of the desired law. Missing or unreliable outcomes must be included by a fixed coding and a bound on their probability. Check detector losses, relative phase drift, mislabeling, multiple emissions and block independence separately. The test assumes an instrument resolving each total and its coherent direction. Frequency tags alone cannot implement it.

Use $n=50000$. A union bound over all $2^5$ subsets with one-sided Hoeffding gives a variation allowance $\sqrt{\log(32/0.005)/(2n)}$. Zero flags give a one-sided binomial upper limit $1-0.005^{1/n}$. Add 0.0005 to each allowance for bias. The resulting simultaneous 99% upper limit on pair trace distance is **0.03450** rounded up, excluding a difference of 0.10 or more. These counts illustrate a proposed experiment. No hardware data were collected. The test does not certify any named pair, any externally clocked measurement, or the underlying preparation.

## A dimension-independent alternative with just two numbers

If all we retain are rejection and the pooled mean of [89V](onecentroid.md), longer runs alone do not rescue the inference. Toss one fair coin for the **whole run**. Choose either an ascending or descending geometric amplitude sequence, with the two choices mirror images. Emit identical products conditional on that coin and on a shared origin. Every pair passes and the pooled spectrum is centered, at any $N$. With $d=3$ and amplitudes proportional to $\exp(\pm2z_j)$ for $z_j=j/D-1/2$, the averaged pair has trace distance 0.5294 from $\Omega_2$.

Instead measure the **raw product about the known band center** on a random distinct pair,

$$
C=\mathbb E\,z_{X_1} z_{X_2}.
$$

This retains fluctuations of the empirical mean across blocks. Centering each block at its own measured mean would erase part of the signal. The tilt example has $C=0.1810$. Random sampling makes the labels exchangeable even for an unsymmetrized block. Assume $N\ge4$. Set

$$
L=\lfloor N/2\rfloor,\quad \delta=\sqrt\epsilon,\quad
A=4\delta+1/\sqrt L+
\sqrt{\max(C,0)+1/(4(N-L))},\qquad b=2A+1/(2\sqrt L).
$$

For every $h>0$ the same pair obeys

$$
\boxed{\mathcal D(\rho,\Omega_2)\le
\min(1,\ 3\delta+4h^2+2b/h)} .
$$

Take $h=(b/4)^{1/3}$. The bound tends to zero as $N$ grows and $\epsilon,\max(C,0)$ tend to zero. It is uniform in the number of frequencies. It is **very conservative**. Even at zero error a block of 1,000 yields the trivial upper bound 1. At $10^8$ arms the bound drops below 0.030. Use the full sum histogram if possible. No practical advantage for the two-number limit is claimed.

### Proof by predicting the next label

Consider the classical distribution of all frequency labels if read. This is a mathematical distribution obtained from the same state. No labels of the chosen pair need be read before measuring its coherent flag. In the following argument $W$ denotes the cumulative distance in [89V](onecentroid.md), with index displacements divided by $D$. Let $U$ be the uniform law. Let $T$ split an input sum uniformly over the allowed pairs and return its first index.

Reveal a random ordering and condition on an initial segment of $m$ frequencies. Write $p_m$ for the predictive law of the next label. Choose $m$ uniformly in $1,\ldots,L$, independently. Subsequent expectations include this choice. By exchangeability each predictive CDF value is a bounded martingale as the prefix grows. At each threshold the expected sum of squared successive changes from steps 1 through $L$ is at most $1/4$ by orthogonality of increments and the variance bound for a variable in $[0,1]$. Averaging over the thresholds and over $m$ gives

$$
\mathbb E W(p_{m+1},p_m)\le1/(2\sqrt L).
$$

Given the prefix, let $B_m$ be the actual joint law of the next two frequencies. Its two marginals are $p_m$. Compare it to $p_m\otimes p_m$ by keeping the first label, then coupling the second conditional label to a fresh $p_m$ by quantiles. This independent comparison has expected displacement at most $1/(2\sqrt L)$ on the second label. It is a proof device, without a product-source assumption.

For any conditional quantum pair, at fixed sum the classical split probabilities have variation from uniform bounded by the square root of the conditional rejection fraction. This follows by trace distance to the pure uniform direction or the square-root comparison of [89V](onecentroid.md). Averaging conditional rejection over the revealed prefix returns $\epsilon$ because the discarded measurements act on other systems and we average **all** histories. Therefore $\mathbb E V(p_m,T(B_m))\le\delta$, using $T(B_m)$ for redistribution of the actual pair. A unit change of one input shifts the redistributed first output by $1/2$ in mean displacement, by monotonicity. Thus

$$
\mathbb E W(p_m,T(p_m,p_m))\le\delta+1/(4\sqrt L).
$$

The remaining block has length $N-m$. The conditional expected average of its centered indices is $\sum_j z_j p_m(j)$. Before conditioning, the second moment of that remaining average is at most
$1/(4(N-m))+(1-1/(N-m))C$. Jensen's inequality bounds the expected absolute predictive mean by the last term in $A$. The proof of the [finite redistribution estimate in 89V](onecentroid.md) gives
$W(p,U)\le4W(p,T(p,p))+|\sum z_j p(j)|$ for any $p$. It follows that $\mathbb E W(p_m,U)\le A$.

Couple the actual next two labels first to the product comparison and then to two independent uniforms. The expected total normalized displacement is at most $b$. As in 89V the uniform sum has fewer than $hd$ allowable splits with probability at most $2h^2$. Otherwise the total variation between its split and the actual resplit is at most the unnormalized sum displacement divided by $hd$. Consequently $\mathbb E V(p_m,U)\le\delta+2h^2+b/h$.

The one-label predictive law after a prefix of length one is the conditional expectation of the later predictive laws. By convexity this same bound holds for its expected variation and for the unconditional one-label law. Splitting the two-label distribution at its first label now bounds its variation from $U\otimes U$ by twice that quantity. Passing to sums can only reduce variation. Add $\delta$ by the direct trace bound to finish.

## Reproduction and verdict

Run **python3 -B LocalExchange/randompair.py** in the [pinned environment](README.md#replay), seed 89023. The program compares explicit wavefunctions, partial traces, two grids for the clock average and independent recursion for counts of strings at fixed total. It computes predictive CDF changes directly on all positive-probability histories of small blocks. The trace checks include pure and incoherently split blocks with the same outcome weights. The held-out seven-line case, odd block, connectivity checks and marginal constraint ranks all met the registered $10^{-9}$ tolerance. The small residuals near $10^{-8}$ in some upper bounds come from square roots of roundoff-scale rejection probabilities. Grids are deterministic, and the proposed counts are a precision calculation only.

A single common clock is an economical representation of the reference statistics. Conventional quantum mechanics already predicts the result by projecting onto conserved sums. A correlated source can reproduce all proper-subset records after time averaging while retaining a global constraint. The geometric comparison therefore cannot identify the physical source from those records. The exact classification assumes perfect agreement on every large reduction. Quantifying its robustness is a separate question from the finite pair theorem.
