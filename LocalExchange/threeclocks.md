# 84R · A common selection clock fails

[Index](README.md) · [Prior work and test design](threeclocks-protocol.md) · [Program](threeclocks.py) · [Data](threeclocks-data.csv) · [Intervals](threeclocks-trials.csv) · [Process controls](threeclocks-process.csv) · [Replay](README.md#replay)

**Can a longer sweep be the same choice seen a little later?** Imagine a dye spreading over a set of cells, with each cell copying the color of a neighbor until one color remains. If we group shades together the copying still works. Perhaps a detector chooses one record by a similar gradual competition among its possible labels.

There is a way to check that idea without knowing the speed of the process. Multiply two different meters' readings, then do the same for three. After accounting for the input weights, the second number must be a fixed power of the first for the class of processes below. The sweep has the right powers for one candidate, but **its numerical factors disagree**. The three-port and four-port sweeps differ by a factor of about 1.21 in a ratio that should be one.

![Left, a clock change moves the experiment along one curve of normalized pair and triple products. Right, a comparison between physical port counts remains different after removing the clock.](threeclocks.png)

This rules out one explanation of the sharing curves. It leaves room for instruments that distinguish individual branches, store phases, keep a hidden history or use their own changing controls. The actual star stores amplitudes and is driven externally.

## What the candidate has to do

Use a common family of Markov kernels $K_t$ on finite lists of nonnegative shares summing to one. For any surjective grouping of labels, grouping the outputs has exactly the law obtained by grouping the inputs first. This includes permutations. Empty labels stay empty. Require $K_0$ to leave shares unchanged, continuity at time zero in distribution, and composition $K_{t+u}=K_tK_u$. No continuity in the input shares is needed. There is no assumption about phases or interference. A state-dependent time change that affects subsequent rates can change the kernel class. The external clock mapping each duration $T$ to a stage $t$ may be arbitrary, including different readings for different preparations.

For different ports $i_1,\dots,i_k$ of positive weights define
$$
 R_k=\frac{E(Y_{i_1}\cdots Y_{i_k})}{p_{i_1}\cdots p_{i_k}},\qquad
 L=\frac{R_3}{R_2^2}.
$$
The observable on the star uses measured analog fractions $q_i$. For a simplex comparison one can assign the center back in proportions $p_i$, so $Y_i=q_i+p_iq_0$. We show below that this convention is irrelevant to the leading comparison. The [repeated-label interpretation](unthresholded.md) separately requires identical programming and a readout law.

## Why all clocks give the same curve

This is the distinct-sample part of the [exchangeable coalescent result](threeclocks-protocol.md). Here is a direct proof. For rational inputs split the unit into $N$ equal labels and group them to give counts $Np_i$. Symmetry makes the expected product for any $k$ distinct fine labels the same number. Expanding the product of the grouped shares gives exactly $N^k\prod p_{i_j}$ such terms. Hence $R_k$ depends only on $t,k$ and possibly $N$. Refining to a common multiple removes $N$.

For real inputs, work with the $k$ tested groups and one remainder. Choose rational lower approximations for each tested share. Use one common refined preparation including the positive differences. Group these differences either into the remainder or into their actual groups, omitting empty labels as needed. The lower product is pointwise no larger. Each extra piece has expected output equal to its input mass. Indeed for a single test share $x$ the corresponding mean is nondecreasing by the same grouping argument, and equals $x$ on rationals. The difference between the two products is bounded by the sum of the extra pieces. Its expectation tends to zero. This proves the product identity also for real inputs, including zero coordinates by absence.

Write the common ratio as $r_k(t)$. It is at most one by expanding the sum of all distinct ordered products of $N$ equal-input shares, at most the full power of their sum. This gives $r_k(t)(N)_k/N^k\le1$ for all $N$, with falling factorial $(N)_k$. Composition and conditioning now give $r_k(t+u)=r_k(t)r_k(u)$. Continuity at zero and $r_k(0)=1$ imply $r_k(t)=\exp(-\lambda_k t)$ for some $\lambda_k\ge0$. If $\lambda_2=0$ there is no loss of pair product. Otherwise
$$
 R_3=R_2^{\lambda_3/\lambda_2}.
$$
No choice of external clock changes that relation. A continuous neutral [Wright–Fisher diffusion](../RayGeometry/diffusion-proof.md) gives exponent three by applying its generator to the products. Copying a randomly drawn label over the whole population at one exponential time gives one. At Poisson rate four, copying a sampled label over **half** the population gives two. In general a copy of fraction $u$ multiplies the pair and triple moments per event by $1-u^2$ and $1-3u^2+2u^3$, by expansion. Thus the exponent two alone is fully possible.

## What the sweep says

Use the [84N product theorem](unthresholded.md) for fixed finite numbers $m$ of equally coupled physical branches, uniform input simplex, positive gains and prescribed detuning. Let $n=4$ for the original link or $2$ for the linear control, $b=1/(n+1)$ and $\epsilon=T^{-n/(n+1)}$. For $k=2,3$ the prediction is
$$
 R_k\sim k!B_{m,k,n} W_{k,n}\epsilon^{k-1}.
$$
Here $W_{k,n}>0$ is the integral of the reduced product, independent of $m$. In particular both leading terms require the process exponent to equal two and hence **$L=1$ at every stage**.

Central retention does not affect this argument. For $m\ge3$ apply the [84N ordered tail](unthresholded.md) to the third spacing. After scaling the first two gaps by $\epsilon$, the bound on $q_0$ is $C(1+z_3)^{-2(n+1)/n}$. Its integral on $0\le z_2\le z_3$ is finite. In the scaled three-way limit the center tends to zero by [84L](threemeters.md). The scaled density is bounded on the full domain including $m=3$, so dominated convergence gives $E q_0=o(\epsilon^2)$. Reallocating the center changes any product by at most the sum of the increments, at most $q_0$. This is an accounting convention, not a physical reset.

Set
$$
 g(a)=(1+a)^2\left(\frac{5(1+a)}{6+a}\right)^b,\quad
 E_d h=d\int_0^1(1-a)^{d-1}h(a)\,da\quad(d>0),\quad E_0 h=h(1).
$$
Inserting the [84L constants](threemeters.md) gives
$$
 \lim L_m=\frac{6 W_{3,n}}{4 W_{2,n}^2}
           (3/2)^{2b} F_m,\qquad
 F_m=\frac{m-2}{m-1}\frac{E_{m-3}(g^2)}{(E_{m-2}g)^2}.
$$
The factor $E_0$ matters when all three ports tie. The common timescale, link normalization, gains and both unknown profile integrals cancel in the quotient between dimensions.

| Taper | $F_3$ | $F_4$ | Rigorous enclosure of $\lim L_3/L_4$ |
|---|---:|---:|---:|
| Quadratic | 1.57515 | 1.30074 | [1.208468, 1.213470] |
| Linear | 1.64847 | 1.35080 | [1.217741, 1.223001] |

The contradiction already occurs with 32 cells. For a [checkable enclosure](threeclocks-trials.csv) partition $[0,1]$ into $M$ equal intervals. The mass in interval $i$ is $((M-i)^d-(M-i-1)^d)/M^d$. Use monotonicity of $g$ to bound each integrand by its endpoints. At $a=i/M$, bracket the root by adjacent multiples of $10^{-7}$ using integer powers against $(5M+5i)/(6M+i)$. All subsequent bounds use exact rational arithmetic rounded outward for reporting. The program independently checks floating-point quadrature and includes eight ports.

Thus these sweeps cannot both be successive stages of such a common process, even just to **leading relative accuracy** in the two products. This conclusion is stronger than a failure of a particular choice of diffusion speed. If both clocks are continuous and unbounded with $t(T)\to\infty$, there is an additional simple argument. Even without composition, grouping makes $R_2,R_3$ common at each stage. Both clocks cover every sufficiently late stage. Matching stages would force the same limit of $L$ in the two experiments. This argument needs the shared family at equal stages.

## Checks and a possible instrument

The [process controls](threeclocks-process.csv) exponentiate the finite ancestral block-count generator and separately simulate the probability of surviving the first copying event that joins any of the sampled lines. Seed 8418, 200,000 samples per time and model. The half-copy rule joins each pair at rate one and three samples at total rate two. A random hidden speed chosen once, either .5 or 1.5, yields a mixture of exponentials and breaks the share-only composition step. It does not evade the common-stage argument by itself. [Replay](README.md#replay).

Measure all port and center fractions in each apparatus. For each $k$ average the sum of all distinct unordered products per attempt and divide by the corresponding sum for $p$. This gives $R_k$ under grouping and the same leading answer for the sweep. Retain outages and ambiguous records. Use these bounded scores directly rather than ratios of tiny empirical numbers. For four independently estimated unnormalized means, $N$ independent trials per design give simultaneous absolute sampling error $\sqrt{\log(160)/(2N)}$ with at least 95% coverage by Hoeffding. Add independently bounded instrumental error before dividing. With one chosen duration per device one can reject the homogeneous class if no single exponent fits the resulting two boxes in $(R_2,R_3)$ space. If the pair value is unresolved, report an inconclusive test. No finite-duration error bound is supplied here for the sweep's asymptotic quotient.

**Assessment.** This rules out interpreting the variable-duration sweeps as one neutral grouping-invariant history. It does not rule out the driven star, an apparatus that acts differently on new physical modes, or a process with extra state. The elementary always-one jump already gives permanent abstract labels by inserting a random draw. It gives no explanation of an action packet. Next test the simpler physical alternative of letting a small frequency difference seed a powered detector before any large transfer.
