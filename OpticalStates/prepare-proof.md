# 36W · Approximating the full set of optical preparations

[Picture](prepare.md) · [Screen](prepare-protocol.md) · [Instrument and numerics](prepare-check.md)

## Claim

Under [36V](latent-proof.md#hypotheses), with fixed $0<a\le1$, arbitrary finite circuits, known displacement scale and conditioning on finite records of positive probability, the **trace-norm closure** of the pre-loss states available on any fixed finite number of modes is the full set of density operators. This is a density statement. It gives no uniform bound on circuit size, drive energy or inverse success probability. It concerns the unique representation inferred in 36V, before the common loss. Conditional states on unmeasured arms are computed by taking the corresponding lossy effects on measured arms: the displaced joint quiet probabilities identify this prescription by uniqueness of the remaining scan.

## Two blanks compare occupations

Combine a signal and a reference on the [balanced comparison of 36V](latent-check.md#an-adversarial-table), squeeze opposite components by amplitude gain $G\ge1$ and demand two quiet outputs. A final balanced recombination has no effect on joint silence under equal transmission. With this recombination the ideal transformation is a two-mode squeeze up to known phase rotations, as follows by adding and subtracting the two stretched components. The pulled-back effect commutes with the number difference. With a number-diagonal auxiliary its signal effect is therefore number-diagonal. This selection rule is needed to control superpositions.

Let $m=1-a$, $\tau=[(G-G^{-1})/(G+G^{-1})]^2$ and
$$
C=\frac{1-\tau}{1-\tau m^2},\quad b=mC,\quad c=\frac{\tau-m^2}{1-\tau m^2}.
$$
For occupations $i,j$ write the actual double-quiet probability as $C K_{ij}$. [Jabbour and Cerf, Eq. 6](https://arxiv.org/pdf/1803.10734#page=3) with output variables set to $m,m$ gives exactly
$$
\sum_{i,j\ge0} K_{ij} x^i y^j=\frac{1}{1-b(x+y)-cxy}. \tag{1}
$$
This is also the thermal calculation of 36V with both input normalization factors divided out. At $G=1$ the detector just misses each excitation with probability $m$. The matrix factors as $m^{i+j}$ and cannot compare occupations. For large $G$, $b\to0$, $c\to1$ and $C\sim 4/[a(2-a)G^2]$. Raw success goes to zero.

For sufficiently large $G$, $c\ge0$, $b\le1/2$, and $2b+c=1-a^2 C\le1$. The recurrence from (1) with $K_{00}=1$ gives $0\le K_{ij}\le1$ by induction. Two columns are
$$
K_{i0}=b^i,\qquad K_{i1}=b^{i+1}+i(c+b^2)b^{i-1}
$$
with zero second term at $i=0$. The effect with a blank auxiliary divided by $C$ differs in operator norm from the vacuum projection by $b$. With a perfect one in the reference, the analogous error from the one projection is at most
$$
\max\{b,|1-c-2b^2|,b^3+2b\}.
$$
Indeed $c+b^2\le1$ and $i b^{i-1}\le 2b$ for $i\ge2$. There is no cutoff in this estimate. With the actual heralded reference, [36V step 4](latent-proof.md#4-generate-the-missing-tests) gives single weight $w_1=(1-\lambda)(1-m\lambda)$. The error increases by at most $1-w_1$, by averaging entries in $[0,1]$. All bounds tend to zero at fixed positive $a$ as $G\to\infty$, $\lambda\downarrow0$.

## From single projections to an arbitrary finite direction

First work with ideal zero and one comparisons on the input side of loss. The [polynomial step of 36L](screen-proof.md#first-suppose-the-kernel-is-entire) gives for any finite direction $v$ a test proportional to $|v\rangle\langle v|$ on the *whole* input space. Its ingredients are passive rotations, ordinary waves, vacuum, finitely many one-excitation inputs and finitely many zero and one tests. The [prior construction](prepare-protocol.md) uses a homogeneous sum of powers and coefficient extraction. In the ideal test only finitely many signal coefficients contribute, since the accepted total output number is finite. The success scale $s_v>0$ may depend strongly on the target.

Replace each one input by a heralded pulse, and every zero or one comparison by the preceding two-blank test. Divide out the product of known herald probabilities and factors $C$, all positive at finite settings. For a fixed circuit the rescaled output effect converges in operator norm to $s_v|v\rangle\langle v|$. To see this, telescope the difference of products of output effects of norm at most one. Unitary conjugation preserves the bound. Taking an auxiliary expectation is contractive, and replacing an auxiliary state changes the result by at most its trace-norm error, here $2(1-w_1)$ for each imperfect one. The sum of finitely many such errors tends to zero. **The rescaling is mathematical.** Operationally each test is the stated joint event, and its small probability remains part of the resource cost.

## Remote preparation

For $d$ target modes use $d$ independent pairs with small fixed amplitude ratio $0<r<1$ accessible by weak stretches. Their joint pre-loss vector in the known basis is
$$
|\Omega\rangle=(1-r^2)^{d/2}\sum_\alpha r^{|\alpha|}|\alpha\rangle|\alpha\rangle.
$$
To prepare a unit vector $\psi$ of finite support, select on the second half the finite direction with components proportional to $\bar\psi_\alpha r^{-|\alpha|}$. The retained vector is proportional to $\psi$ by direct contraction. This is the usual remote-preparation identity. The ideal scaled success is strictly positive. The map from an effect $E$ to the unnormalized retained table is $D E^T D$ with $D_{\alpha\alpha}=(1-r^2)^{d/2} r^{|\alpha|}$. Its trace-norm error is at most $\|D\|_2^2\|\delta E\|=\|\delta E\|$ where $\|\cdot\|_2$ is Hilbert–Schmidt. Division by the converging positive trace therefore gives trace-norm convergence of the normalized state. Choosing sufficiently accurate **finite** operations ensures a positive actual success probability.

Finite density tables are finite mixtures of these unit vectors. Mix the successful recipes, choosing the launch fractions proportional to the desired mixture weights divided by their individual success probabilities. Finite tables approximate any trace-one positive operator in trace norm by truncation and normalization. This proves the claim. Conversely every such conditional state is already a positive state by 36V. At $a=0$ the calibrated drives simply relabel ordinary amplitudes, and the pair herald from blank never occurs.

## What survives at the measured plane?

For each target $\rho$ the measured states tend to $\mathcal L_a^{\otimes d}(\rho)$ by trace-norm contraction. At fixed $a>0$ this image is also closed in trace norm. Suppose a sequence of lossy outputs converges. Their total occupations are tight. For a pre-loss total of $n$ the output total is $\mathrm{Binomial}(n,a)$ by independent thinning, also for number coherences since total-number events pulled back are diagonal. The probability of exceeding any fixed bound tends to one with $n$. Hence for any small output tail, all sufficiently large input occupations have at least a half chance of contributing to it. The input tails are uniformly tight as well. Finite-dimensional number projections and the same trace-norm truncation estimate as [36L](screen-proof.md#remove-the-analytic-hypothesis) give a convergent input subsequence. Its image is the limiting output. Thus the closure at the measured plane is precisely the fixed-loss image, without a claim to reverse loss.
