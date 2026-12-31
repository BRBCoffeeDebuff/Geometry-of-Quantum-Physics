# 32Z · An infinite input ladder with a finite receiver calibration

[Picture and instrument](finiteband.md) · [Prespecified comparison and references](finiteband-protocol.md) · [Previous envelope](ramp-proof.md)

## What needs to be bounded

Use [the free chiral ladder](orbital-proof.md) with equally spaced levels and one electron added to a filled sea without vacancies. Grade $n\ge0$ means energy $n\hbar\Omega$ above the charged ground state. Allow arbitrary normalized coherent orbitals and mixtures. The frequency-preserving, linear, independent vacuum couplers collect each harmonic $j\ge1$ with probability $\eta_j$. A number herald preserves the state within the sector of exactly one collected excitation. Put $p$ for its probability and $U$ for the purity of that conditional state.

Set $M=384$, $d_j=\min(1,\max(0,(j-60)/8))$. Require only

$$
D_M=\sum_{j=1}^M|\eta_j-d_j|/j\le D=.001,\qquad 0\le\eta_j\le1\quad(j>M).
$$

**Claim.** If $p\ge.820$ then $U<.64436$. Send two independent identical copies to the [balanced interference test](purity-proof.md) with .9 equal efficiencies on every admitted mode. Then $C=.9^2 p^2(1-U)/2>.09685$ per attempted pair. There is no hypothesis on the input mean grade. To keep *all* spectral calibration finite one may physically dump everything beyond the band before the herald. Unknown transmission into the interferometer still requires the downstream efficiency and mode matching hypotheses wherever there is transmission.

## Why averaging energy first is unsafe

With a **supplied** mean $\mu_E$ in grade units, Markov gives $\Pr(n>M)\le\mu_E/(M+1)$. For a pure state with tail mass $a<1$, the normalized cutoff has overlap $\sqrt{1-a}$, hence trace distance $\sqrt a$. A diagonal count approximation alone misses that distinction.

A finite calibration cannot supply an unrestricted upper confidence limit on the mean with high probability. Replace any law of finite mean by its mixture with grade $L$ of weight $\delta$. The probability of no substitution in $s$ probes is $(1-\delta)^s$. On that event the sample law is exactly the original one. For fixed $\delta$ the contaminated mean grows unboundedly with $L$. Thus if a uniformly valid upper limit were finite with probability greater than its allowed error on the original law, choose $\delta$ sufficiently small, then $L$ sufficiently large to contradict coverage. The [explicit example](finiteband-outlier.csv) has 524,288 probes, grade 169, and $\delta=10^{-8}$. More than 99.47% of runs miss every substitution. This is a discrete version of the [known obstruction](finiteband-protocol.md).

## Count where the apparatus is known

At fixed grade $n>M$ let $Y$ count **only** collected quanta with $j\le M$. By the [cycle law](filter-proof.md), a length $j$ cycle in a uniform permutation of $n$ is marked with probability $\eta_j$. The mean number of such cycles is $1/j$. The mean number of ordered pairs of distinct cycles of lengths $j,k$ is $1/(jk)$ if $j+k\le n$ and zero otherwise. Indeed the disjoint ordered cycles can be chosen in $n!/(j k (n-j-k)!)$ ways, each permitting $(n-j-k)!$ completions. This includes $j=k$ with the falling factorial. Independent marks give

$$
\lambda=E Y=\sum_{j\le M}\eta_j/j,\qquad
E[Y(Y-1)]=\sum_{\substack{j,k\le M\\j+k\le n}}\frac{\eta_j\eta_k}{jk}\le\lambda^2 .
$$

In particular $\operatorname{Var}(Y)\le\lambda$. Exactly one quantum in all modes requires $Y\le1$. Write $B_n$ for its all-mode probability. Cantelli's one-sided inequality at distance $\lambda-1>0$ yields

$$
B_n\le\Pr(Y\le1)\le\frac{\lambda}{\lambda+(\lambda-1)^2}
\le\frac{\lambda_*}{\lambda_*+(\lambda_*-1)^2}<.74046,\qquad
\lambda_*=\sum_{j\le M}d_j/j-D>1.79269 .
$$

The rational function decreases above one since the numerator of its derivative is $1-\lambda^2$. The count outside the band cannot cancel a count inside. This part uses no independence between *numbers* of different cycle lengths. Coherent frequency conversion would invalidate the premise.

## Why coherence between low and high grades cannot evade the comparison

This final step matters. A diagonal probability estimate alone does not bound the purity of a superposition. Let $A_r$ denote the zero-collected probability. For grade $n$, the [single-branch vector](ramp-proof.md) $V_n$ has squared entries $\eta_j A_{n-j}/j$ along the diagonal $j+r=n$ in collected frequency and lost grade, with norm squared $B_n$. Put $h_n=|\langle u\otimes v,V_n\rangle|^2$ for any unit product and $z_n=h_n/B_n$ for $B_n>0$, zero otherwise. The normalized diagonals are orthonormal, hence $\sum z_n\le1$. For $n\le M$ all contributing modes have known bounds. The [coupling argument](ramp-proof.md) gives

$$
B_n\le\bar B_n=\min(1,B_n^0+D),\qquad
z_n\le\min\left(1,\frac{c_n^0+62D/61}{B_n^0-D}\right)
$$

when $B_n^0>D$, otherwise use $z_n\le1$. Superscript zero denotes the ramp, and $c_n^0$ is the largest squared entry there. Above $M$ take the Cantelli ceiling and $z_n\le1$. Let $b=\sup_n\bar B_n$. The [weighted Cauchy inequality](ratepurity-proof.md) for the largest conditional eigenvalue $H$ reads

$$
pH\le(t+b-p)\max_z\sum_n z_n\frac{\bar B_n}{t+b-\bar B_n}.
$$

For each pure orbital this follows by weighting its coefficients by $\sqrt{t+b-B_n}$ and the overlaps by the reciprocal. The bound extends to mixtures by convexity of the unnormalized operator norm. Positive $t$ and Bessel's bound justify the countable sums.

Fill the unit allocation in descending order of $\bar B_n$ up to the caps. The [exact comparison](finiteband.py) exhausts it on 78 finite grades, the last at .749351… . Every higher grade beyond 384 has a strictly worse score even with unrestricted allocation. Grades below 61 have ceiling .001. Thus no tail term can improve this relaxed optimum. The earlier nominal-tail assertion in the shared sorting routine is redundant here. The new strict comparison uses the **actual** allowed high-grade ceiling. At $t=1/64$ and $p\ge.820$ the [certificate](finiteband-certificate.csv) gives $H\le.768656$ and $U\le h^2+(1-h)^2$ with $h$ the unrounded bound on $H$. The last inequality maximizes squared eigenvalues at fixed trace one and cap $h>1/2$. The rational lower bound on $C$ exceeds .09685 before rounding. This establishes the claim.

## Limits of the test

Only the initial collection profile was relaxed. The derivation presumes the free ladder at all populated grades, even when a finite physical band or interactions would spoil the cycle law. It also presumes true number resolution, independent copies and vacuum inputs. This establishes a conditional quantum prediction and removes an engineering premise. It neither derives quantization nor tests a separate law of nature.
