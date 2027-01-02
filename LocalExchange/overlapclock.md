# 89Y · How a pair check can constrain an entire run

[Index](README.md) · [Prior work and test design](overlapclock-protocol.md) · [Program](overlapclock.py) · [Data](overlapclock-data.csv) · [Counts](overlapclock-kernel.csv) · [Tests](overlapclock-trials.csv) · [Controls](overlapclock-controls.csv) · [Broken band](overlapclock-hole.csv) · [Precision](overlapclock-budget.csv) · [Replay](README.md#replay)

Seven photons can have exactly the expected frequencies and yet be almost perfectly distinguishable from seven copies of the intended pulse with a shared unknown start. **Randomizing the phases of each photon separately preserves every frequency probability.** For three lines this changes the probability of passing a suitable collective interference check from 1 to just $15/2187$. The distance between these two preparations is 0.99314.

How much of that collective measurement can we avoid? Keep the total frequency on one set of runs. On other runs pick just two photons at random. Test whether the ways they could share their combined frequency interfere as expected. With a gapless band, the frequency totals and this pair test together bound every event probability accessible without the launch clock. Testing six of seven coherently gives a better tolerance for measurement error.

![Ceiling on passing an overlap test when the state is orthogonal to the desired pulse in a given total, and illustrative trace distance limits](overlapclock.png)

The left panel tests a tempting shortcut from [two frequencies](oneomitted.md). It fails for three. The right panel uses a weaker general inequality proved below. All counts used in the precision calculation are hypothetical.

## What is controlled

Assume one photon in each of $N\ge3$ labeled arms. Each has consecutive equally spaced modes numbered $0,\ldots,d-1$, with $d\ge2$ and the same spacing. Constant carrier offsets per arm add a fixed term to the total. There is no independence or permutation assumption on the source. Average the state over a common time shift through one beat period to obtain $\rho$. An invariant instrument sees exactly these probabilities. A receiver with a correlated external reference can see more.

In the sector of sum $s$, write $B_{N,s}$ for the normalized uniform superposition of the $c_{N,s}$ allowed strings. Define

$$
P_N=\sum_s |B_{N,s}\rangle\langle B_{N,s}|,\quad
u_s=c_{N,s}/d^N,\quad
\Omega_N=\sum_s u_s|B_{N,s}\rangle\langle B_{N,s}|.
$$

The last state is the [reference with a shared unknown start](randompair.md). Let $p_s$ be the actual sum law and $\ell=1-\operatorname{Tr}(P_N\rho)$. Write $V$ for total variation and $\mathcal D$ for half the trace norm of the difference. By the block argument of [89W](randompair.md),

$$
\mathcal D(\rho,\Omega_N)\le\min\{1,V(p,u)+\sqrt{\ell}\}.
$$

Indeed, first replace the conditional state in each occupied sector by its target ray. For a pure state the cost is the square root of its rejection probability. Convexity and Cauchy–Schwarz extend this to mixtures and the sum over sectors. Reweighting the resulting orthogonal states costs $V$. The left side is the largest possible change in an invariant event probability, since the positive part of the difference lies within the total sectors.

Let $Q_j$ apply $P_{N-1}$ to every arm except $j$ and the identity there. Write $\beta_j=1-\operatorname{Tr}(\rho Q_j)$ and $\beta=N^{-1}\sum_j\beta_j$. Let $\epsilon$ denote the rejection probability for $P_2$ applied to a uniformly random distinct pair. Choose the arms independently of the state. For any $i\ne j$,

$$
\boxed{\displaystyle
\ell\le\min\left\{1,\ \frac{N-1}{N-2}(\beta_i+\beta_j),\
\frac N{N-2}\beta,\ \binom N2\epsilon\right\}.}
$$

Any measured term alone suffices. The two fixed omissions have a sharp coefficient. The other coefficients are sufficient bounds. Their use with sampled data requires simultaneous coverage if selecting among them.

## A transport calculation on one coordinate

Fix a total other than the two singleton endpoints. Identify vectors in the sector with functions of a uniform string $X$ of that sum, rescaling amplitudes by $\sqrt{c_{N,s}}$. The uniform measure here is an inner product convention. It makes no assertion about the actual source. The target is the constant function. $Q_j$ is conditional averaging given $X_j$, an orthogonal projection onto functions of that site.

Consider the single-coordinate operator $Kf(x)=\mathbb E[f(X_2)\mid X_1=x]$. Exchange symmetry of the counting measure makes $K$ self-adjoint. Increasing $x$ makes the conditional law of $X_2$ stochastically smaller. This is the discrete [Efron monotonicity property](overlapclock-protocol.md). Here is a proof for this band.

The sequence $c_{m,t}$ extended by zero is log-concave with interval support. In fact the matrix with entries $\mathbf1_{\{0\le r-k<d\}}$ in row $r$ and column $k$ has nonnegative ordered two-by-two minors. When both off-diagonal entries are one, both diagonal entries are one. Matrix powers give the convolution counts $c_{m,r-k}$ and preserve these minors by Cauchy–Binet. Only finitely many paths contribute to each entry. Adjacent minors give log-concavity.

For remaining sum $t=s-x$, the mass at $y$ is proportional to $c_{N-2,t-y}$ on the band. For two ordered values of $t$, normalize the two rows and sum the nonnegative minors over columns $y\le b<y'$ for any threshold $b$. The resulting difference of cumulative probabilities is nonnegative. Larger remaining sum therefore shifts $X_2$ upward, including at the edges.

Symmetry fixes the conditional mean to $(s-x)/(N-1)$. Draw the conditional variables at $x,x'$ by using the same uniform quantile. Their order is fixed, so their mean absolute difference equals the absolute difference of their means. Thus

$$
\operatorname{Lip}(Kf)\le \frac{\operatorname{Lip}(f)}{N-1}.
$$

All functions on these finitely many feasible labels are Lipschitz. Every nonconstant eigenfunction therefore has eigenvalue $|\kappa|\le1/(N-1)$. The function $x-s/N$ attains the negative endpoint. This argument explains why the band width drops out of the bound.

## From overlaps to pair checks

Take an orthonormal eigenbasis of centered functions for $K$. For each eigenfunction $f$, its copies $f(X_j)$ at distinct sites have inner product $\kappa$. Different eigenfunctions give mutually orthogonal families, by conditional expectation. On the complement of constants the average of $r$ distinct omission projections has nonzero eigenvalues given by the nonzero eigenvalues of the corresponding Gram matrices divided by $r$. This is the [one-coordinate reduction used in collision models](overlapclock-protocol.md). The candidates are

$$
[1+(r-1)\kappa]/r,\qquad (1-\kappa)/r.
$$

Unused directions have eigenvalue zero. With two sites the maximum is $N/[2(N-1)]$ and is attained by the negative linear mode. With all sites the maximum is at most $2/N$. Subtract from one and take the expectation to obtain the first two omission estimates. The endpoint sectors have no complement to control.

Why did the binary shortcut fail? For $N=d=3,s=2$, the nonconstant eigenvalues are $-1/2$ and $1/3$. The positive one gives an average acceptance of $5/9$, greater than $1/(N-1)=1/2$. Using just one fixed omission fails even more directly. A normalized centered function of that site passes with certainty while having zero overlap with the target.

Let $H_N$ be the average of the pair rejection operators $I-P_2$ embedded in the full system. Each pair is contained in exactly $N-2$ of the $N$ subsets of size $N-1$. Hence $H_N$ is the average of the embedded $H_{N-1}$. Starting with $H_2=I-P_2$, induction gives

$$
H_N\ \ge\ g_{N-1}\left(I-\frac1N\sum_jQ_j\right)
\ \ge\ g_N(I-P_N),\qquad
g_N=\prod_{k=3}^N(1-2/k)=\frac{2}{N(N-1)}.
$$

This proves the final estimate. The operators conserve total frequency. No phase comparisons between distinct totals were used.

## Two ways to fool a receiver

* Independent complete dephasing gives $I/d^N$. Within each sum there is one accepting direction. Its total acceptance is $[N(d-1)+1]/d^N$. Subtracting the eigenvalues from the reference within each block gives distance one minus this number. Every frequency string remains equally probable.
* Remove line 2 from the set $\{0,1,2,3\}$. At total 3 the string $(1,1,1)$ passes every pair test. Any pair has just one allowed split of 2. The full uniform direction also contains the three permutations of $(3,0,0)$, so the squared overlap is only $1/4$. The conditional distance is $\sqrt3/2$. Replacing just this sector at its proper weight preserves the exact full histogram and gives zero pair rejections. A gap in the band can disconnect the allowed rearrangements.

## Instrument and numerical audit

For seven photons on three lines use three independently randomized groups of $n=100000$ identically prepared blocks each. Measure all frequency labels and retain the sum in one group. In the others measure the six-arm or the two-arm coherent pass flag respectively, with a fresh uniform choice of arms. The latter checks require a calibrated projection onto the uniform direction within each subtotal. Summing detector labels does not implement that interference measurement. Verify the preparation space, relative phases, rejected directions, efficiencies, extra photons, dark counts, window and recovery errors independently. Use a declared outcome for every failed trigger and include its possible effect in the bias bound. Unbounded losses or drift invalidate the design.

Assume a systematic allowance 0.0002 for each probability or histogram variation. Take $\alpha=0.01/3$. Add $\sqrt{(15\log2+\log(1/\alpha))/(2n)}+0.0002$ to the empirical variation by a one-sided Hoeffding bound over all subsets of 15 totals. With zero flags the corresponding one-sided binomial upper limit is $1-\alpha^{1/n}+0.0002$. With ideal total counts rounded to integers the simultaneous 99% limits on distance are **0.02817** for six arms and **0.08267** for a pair, rounded upward. Either would reject a discrepancy of 0.10 or larger under these assumptions. At 10,000 blocks per setting the pair limit exceeds 0.15. A poor upper bound is inconclusive. These are design calculations only.

Run **python3 -B LocalExchange/overlapclock.py** in the [pinned environment](README.md#replay), NumPy seed 89025. The simulator constructs conditional averaging matrices directly on strings in 83 nontrivial sectors of size at most 410 and checks seven random complex states per sector. A separate convolution calculation covers 323 totals including $N=17,d=13$, verifies ordered cumulative probabilities and predicted spectra, and agrees with the small matrix comparison at absolute tolerance $10^{-9}$. The reserved five-arm seven-line and seventeen-arm thirteen-line cases passed. The matrix tests check the proof numerically. They supply no experimental samples.

Ordinary quantum mechanics gives the probabilities immediately from the projectors. Classical Fourier intensities give a frequency distribution but need an additional model for the joint photon flags. Geometry helps identify how much shared timing information the apparatus actually tests. It leaves the photon, the detector readout and the action scale as premises.
