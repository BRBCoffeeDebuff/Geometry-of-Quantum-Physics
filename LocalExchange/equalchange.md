# 82I · Equal amplitude changes in darkness and bright light

[Index](README.md) · [Prior work and test design](equalchange-protocol.md) · [Program](equalchange.py) · [Data](equalchange-data.csv) · [Checks](equalchange-checks.csv) · [Exact](equalchange-exact.csv) · [Impostor](equalchange-impostor.csv) · [Trials](equalchange-trials.csv) · [Replay](README.md#replay)

Turn up a wave by one amplitude unit. How easy is it to tell the two settings apart if we start in darkness? How about on top of very bright light?

**With a reliable empty indicator, the two comparisons agree in the bright limit exactly when the random payments come in one size**, under the independent addition and noise assumptions below. Here “one size” means the total has the law of a fixed amount times a Poisson count. We can also bound how far the law is from that answer when the comparisons almost agree.

For example, one event on average at unit amplitude gives the same chance of an empty pulse whether it pays one unit or equally often half and one and a half. On bright light the second choice gives more noise at the same mean. It makes the settings harder to distinguish. With an ordinary noisy meter we also need to ask how we learned a pulse was truly empty.

![Overlaps at increasing amplitudes and the effect of giving the meter unlimited precision](equalchange.png)

## What we compare

Restrict to one carrier and a fixed phase. Amplitude $n$ is in units of a reference amplitude. Let $P$ be the distribution of finite nonnegative action at amplitude one, with mean $\mu>0$, variance $0<\sigma^2<\infty$ and $0<a=P(\{0\})<1$. Write $\lambda=-\log a$. Assume

* At amplitude $n=0,1,2,\ldots$ the law is that of a sum $S_{n^2}$ of $n^2$ independent copies of $P$. An empty sum is zero.
* For arbitrarily large integers $m$ we can write $P$ as the law of a sum of $m$ independent identically distributed nonnegative parts. The [mixer law](threescores.md) implies both assumptions on any fixed ray. They concern distributions.
* Each observation is $(1_{\{S=0\}},S+Z)$ where $Z$ has a fixed absolutely continuous law independent of the amount. The first component is a separate idealization. The noise need have no moments.

For the record laws $R_n$ put $\rho_n=\int\sqrt{dR_n\,dR_{n+1}}$, integrating the geometric mean of densities relative to any common dominating measure. Zero means perfect discrimination and one means identical distributions. The dimensionless overlap exponent is $-2\log\rho$. We obtain
$$
 -2\log\rho_0=\lambda,\qquad
 -2\log\rho_\infty=\mu^2/\sigma^2\le\lambda,\qquad
 \rho_\infty=\lim_{n\to\infty}\rho_n .
$$
Equality is equivalent to $P$ being the law of $b\,K$ for $b=\mu/\lambda$ and $K$ Poisson of mean $\lambda$. More generally the least mean squared difference over joint realizations satisfies
$$
 W_2^2(P,\mathcal L(bK))\le \sigma^2-\mu^2/\lambda .
$$
Both sides have units of action squared. For Poisson arrivals with positive random amounts $W$, the ratio of exponents is the [Swank factor](equalchange-protocol.md) $(E W)^2/E W^2$. The difference on the right is $\lambda\operatorname{Var}(W)$.

## Why the limit is a real measurement issue

At darkness only the empty part contributes to the overlap and the readout density there is identical, giving $\sqrt a$. At large $n$ dropping the empty flag changes the answer by a vanishing amount. Replace it by a constant nonempty flag in both laws. Each total variation change is at most $a^{n^2}$, and the squared $L^2$ distance between square roots is at most twice total variation. Use Cauchy–Schwarz for the resulting change of overlap.

Use common coordinates $(Y-n^2\mu)/(n\sigma)$ for the two noisy totals. Their weak limits are unit normals with means 0 and $2\mu/\sigma$. **Weak limits alone do not settle overlap.**

1. For nonlattice $P$ first take a continuous compactly supported density of $Z$. The [test-function local limit theorem, 1.81 II](https://arxiv.org/pdf/2208.02700#page=63) applied to its reflection gives convergence of the normalized densities to the normal densities pointwise. For the second law the scale ratio is $(n+1)/n$ and the shift is $(2n+1)\mu/(n\sigma)$. Scheffé's lemma gives $L^1$ convergence. Approximate an arbitrary density by such densities in $L^1$. Convolution and the coordinate changes do not increase the approximation error. This proves convergence of the overlap.
2. For a lattice of maximal span $h$, the atom at zero places both exact sums on the same $h\mathbb Z$. Independent uniform jitter over a cell of width $h$ preserves their exact affinity because the cells have disjoint interiors. The [lattice local limit theorem, 1.81 I](https://arxiv.org/pdf/2208.02700#page=63) gives pointwise normal density limits for the cell histograms, so the same $L^1$ argument applies. Any actual common noise can only increase affinity by Cauchy–Schwarz. Binning the actual normalized noisy readings increases it again. On any finite interval partition the bin probabilities converge by the ordinary central limit theorem. Refine the partition and send its outer boundaries to infinity. The binned normal affinities approach the continuous one by continuity on compact intervals and a vanishing tail bound. This squeezes the noisy answer between identical limits.

Completing the square gives $\exp(-d^2/8)$ for equal unit widths separated by $d=2\mu/\sigma$. These proofs require neither a universal convergence rate nor a Gaussian approximation at the first few amplitudes.

## Why equal visibility fixes the law

Let $X_m$ be one subdivision. Nonnegativity and independence give $r_m=\Pr(X_m>0)=1-a^{1/m}$ and $m r_m\to\lambda$. We have $m E X_m=\mu$, $m E X_m^2=\sigma^2+\mu^2/m$. Apply Cauchy–Schwarz to $X_m$ and its positive indicator to get
$$
 \mu^2\le m r_m(\sigma^2+\mu^2/m).
$$
For the quantitative version use the same parts and replace each by $b1_{\{X_m>0\}}$. The total replacement has law $b\,\mathrm{Binomial}(m,r_m)$ and converges in distribution to $bK$. The mean difference tends to zero. The variance of the difference is
$$
 \sigma^2+\mu^2/m-2b\mu+b^2m r_m-(\mu-bm r_m)^2/m .
$$
Take a weakly convergent subsequence of the joint laws, tight by their marginals. Lower semicontinuity of squared cost gives the claimed bound. Zero cost forces identical laws. Conversely the scaled Poisson law has exactly the stated moments, empty probability and independent roots.

## Where the argument breaks

* Exact readings of the two possible sizes $1/2$ and $\sqrt2$ determine both integer counts. Their independent Poisson affinities multiply to $e^{-1/2}$ for every unit displacement at rate one, even though two different sizes occur. This is the [hidden count](hiddencount.md) problem. With continuous noise the limiting affinity is 0.665554. At $n=32$ the calculation gives 0.665563.
* With no separate empty indication, even one size gives 0.643646 at darkness under Gaussian noise of standard deviation 0.25 instead of 0.606531. The true high limit is still 0.606531. Finite nonzero amplitudes can also differ from the limit with the flag.
* Drop the subdivision rule. Set $a=e^{-1}$, $u=1/(1-a)$ and, conditional on a nonempty pulse, pay $u\pm\sqrt{2u-u^2}$ equally often. This bounded law has $\mu=\sigma^2=\lambda=1$ and passes both endpoint comparisons. It cannot have arbitrary independent nonnegative roots. With a total bounded by $B$, each identical independent part is at most $B/m$ almost surely, making total variance at most $B^2/m$.
* If there are no fluctuations, a deterministic positive payment has zero overlap with darkness given the flag, and the bright settings also separate asymptotically. No Poisson conclusion follows. The theorem excludes zero variance and does not use a formula for shifted lattices with no vacuum atom.

## Reproduction and a finite rejection test

Run `python3 LocalExchange/equalchange.py` with the [recorded environment](README.md#replay). The table uses Fourier inversion of the noisy compound Poisson laws, halving the mesh from 1/32 to 1/64. A direct truncated independent Poisson mixture with Gaussian peaks checks amplitudes through 4, agreeing within $10^{-10}$ against a $10^{-6}$ tolerance. The high-amplitude refinement is a numerical check, without a rigorous bound on all periodic wrap errors. The exact-count control sums separate Poisson probabilities. Grid points carry no trial interpretation.

For a concrete analog experiment read the total from every pulse, including misses. Independently calibrate the rate to one per squared amplitude unit, the unit payment, the Gaussian response and the baseline with known injections. Randomize amplitudes 8 and 9. Compare the fractions above 72.5 action units, taking the second minus the first. The contrast is 0.682537 for one size and 0.628420 for the two rational sizes. Reject the first calibration below 0.655479. With absolute systematic error at most 0.005 in each predicted fraction, the margin is half the contrast gap less 0.010. For $N$ independent shots per arm, Hoeffding bounds either one-sided error by $\exp(-N\,\mathrm{margin}^2)$. Thus 15,826 per arm suffice for 1% size and at least 99% power against this one planned alternative. The 30,000 simulated trials per model use seed 82009 with adverse biases. A gain drift or dead time invalidating those bounds voids the test. This contrast does not need the blank flag and cannot establish the endpoint identity.

Ordinary coherent-state counting with a fixed conversion and an ordinary classical Poisson pulse generator have the same record laws here. This result exchanges an assumption about ordering for independent subdivision, a blank indicator and a limiting comparison. It fixes no universal conversion, individual outcome dynamics or spacetime path. Can we compare two illuminated settings with a finite-resolution meter alone?
