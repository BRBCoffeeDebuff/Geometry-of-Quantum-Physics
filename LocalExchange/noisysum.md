# 82J · Two illuminated settings and a noisy sum

[Index](README.md) · [Prior work and test design](noisysum-protocol.md) · [Program](noisysum.py) · [Data](noisysum-data.csv) · [Checks](noisysum-checks.csv) · [Samples](noisysum-sample.csv) · [Trials](noisysum-trials.csv) · [Replay](README.md#replay)

Suppose you have two meters. Both see dim light, or both see bright light. Each gives a slightly uncertain reading. Add the readings, let the last digit wobble a little more, and discard the originals. **Did you lose any ability to tell which light was on?**

If you lost none, there is a strong conclusion under the assumptions below. Either nothing is recorded or the amounts before meter error follow an equal-step Poisson law. Even the smallest possible step is constrained by how much the readings can wobble. No one needs to tell us which individual pulses were empty.

For example, two payments of one and one payment of two can have the same total. If brightness changes how likely these two explanations are, the original readings can help. Even the trick of paying in two irrationally related sizes [fails at finite resolution](hiddencount.md). Different numbers of payments then give totals arbitrarily close together.

![A fixed payment loses information once the three error widths together exceed it. Two unequal payments can lose information much sooner.](noisysum.png)

## The two comparisons

Work at one carrier, with a real amplitude and its $\sqrt2$ multiple. Let $P$ be any probability law on finite nonnegative amounts with zero in its closed support. Arbitrarily small readings suffice, even without an atom there. Assume the brighter raw law is $Q=P*P$, as for two independent dim contributions. This distributional rule at two settings is weaker than [the full mixer rule](threescores.md).

The reported laws are $A=P*J$ and $B=Q*J$. Each reading has independent additive error $J$ with density positive almost everywhere on an interval of width $w>0$, zero off it. Subtract the known lower endpoint. Add two independently measured readings at the same setting and independent error $K$ of the same kind with width $v>0$. Only the total is kept. The additional error can be generated in software. Denote by $\rho$ the [unsquared Hellinger affinity](equalchange.md).

**Theorem.** The measured comparison
$$
 \rho(A*A*K,B*B*K)\ \ge\ \rho(A,B)^2
$$
is an equality exactly when $P=\delta_0$ or
$$
 P=\mathcal L(b\,\mathrm{Poisson}(\lambda)),\qquad \lambda>0,\quad b\ge 2w+v .
$$
All widths and $b$ are in the same action units. Neither the Poisson mean nor an event alphabet has been specified. For the nonzero solutions the right side is $\exp[-\lambda(\sqrt2-1)^2]$. The two brightness settings would also obey the measurable convolution identity $B*J=A*A$. With calibrated noise this identity conversely gives $Q=P*P$ by cancelling positive Laplace transforms.

## Proof

**1. Information and support.** Give the two hypotheses equal prior probability. Let $D$ be the posterior probability of dim given the pair and the independent random number. At the sum the posterior is its conditional expectation. Affinity is the mixture average of $2\sqrt{D(1-D)}$, a strictly concave function. Jensen gives the inequality, using the product formula for two independent readings. Equality requires $D$ to be a function of the noisy sum alone. This is [classical sufficiency](noisysum-protocol.md).

Write $S=\operatorname{supp} P$, $U=\operatorname{supp} Q$. A measure convolved with $J$ has density positive almost everywhere on its support points translated by $(0,w)$, and vanishes almost everywhere elsewhere. Indeed any interval strictly containing a support point has positive measure, and a density version positive throughout the open error interval can be used. Since $0\in S$, $S\subseteq U$, hence $A\ll B$.

In fact equality requires $B\ll A$ too. Otherwise take a positive $B$ probability of first readings in a set null for $A$, and second readings in $(0,w)$, which have positive $B$ probability. On this event $D=0$. Yet the processed sums lie almost surely in
$$
 U+(0,2w+v),
$$
where the dim sum $Q*J*J*K$ has positive density almost everywhere. The processed event has an absolutely continuous distribution, so its sum posterior cannot be zero almost surely. This is a contradiction. This argument still works for $v=0$ with no extra error.

**2. Recover a statement about the unobserved law.** Set $f=dB/dA$. It is positive and finite almost everywhere under both laws. Sufficiency gives
$$
 f(y)f(z)=H(y+z+k)\qquad A\otimes A\otimes K\text{-almost surely}.
$$
Fix an admissible $z$ by Fubini. In each interval $x+(0,w)$, $x\in S$, almost every $y$ fixes the value of $H$ almost everywhere on $y+z+(0,v)$. Any two such $y$ less than $v$ apart must give the same value. A finite chain through a full-measure subset of the interval connects any two. Thus $f$ is constant almost everywhere on that interval. Write $\ell(x)=\int f(x+j)J(dj)$ there as its measurable value.

Now $f(X+J)=\ell(X)$ almost surely for $X\sim P$, using the noise symbol also for a fresh draw. Integrating against test functions gives
$$
 Q*J=B=fA=(\ell P)*J .
$$
Cancel the Laplace transform of $J$ to obtain $Q=\ell P$. This is exact identification, with no stable deconvolution claimed. Substitution and averaging $H$ over the three errors gives $\ell(x)\ell(y)=H_0(x+y)$ for $P\otimes P$-almost every pair.

**3. Counts and spacing.** The [two-law classification in 82H](hiddencount.md) now gives the trivial case or a Poisson sum of positive payments with common law $F$. Its count $n$ determines the likelihood ratio $e^{-\lambda}2^n$ almost surely. At total count $n$ across the two dim readings, the processed sum therefore has likelihood ratio $e^{-2\lambda}2^n$. Its conditional law is $F^{*n}*J*J*K$. Distinct counts must have mutually singular conditional laws. The open intervals of length $2w+v$ above their support points before error cannot intersect for distinct counts.

If $u<t$ were two positive support points of $F$, there would be distinct positive integers $r,s$ with $|ru-st|<2w+v$. A rational ratio gives an exact match. Otherwise the pigeonhole principle applied to multiples of $t/u$ modulo one gives arbitrarily close matches with unbounded denominators. But $ru$ and $st$ lie in the respective supports. This contradiction leaves one size $b$, and comparison of counts zero and one gives $b\ge2w+v$. Conversely this spacing makes the total count readable from the noisy sum, even at equality since endpoints have probability zero. The joint likelihood depends only on that count. This proves both directions.

## Attempts to break it

* **Raise the lower edge.** Let $P$ pay 1 or 2 with equal probability. The hypotheses have just the value 2 in common before noise. For $w=v=0.2$ the only ambiguous pair is $(2,2)$ before noise. The only ambiguous true total is 4, which arises from this pair under either hypothesis. Both affinities are 0.125. This bounded non-Poisson law passes. Knowing the calibrated lower edge is a real premise.
* **Give the meter Gaussian tails.** With a strictly positive Gaussian density the chain in step 2 connects the entire line. Equality forces $A=B$. Cancelling its nonvanishing characteristic function gives $P=P*P$ and hence $P=\delta_0$. Treating a quoted standard deviation as a hard width would invalidate this theorem.
* **Use the same pulse twice.** Duplicates violate the product formula. An actual duplicated pair has affinity $\rho(A,B)$ instead of $\rho(A,B)^2$. Separate independent trials, common gain drift and shared background require checks.
* **Make unequal amounts very close.** At $w=v=0.2$, payments of 1 and $1+0.001\sqrt2$ give a numerically unresolved gap. For counts through 40 even the full range of accumulated changes in amount plus the three error widths is less than one. A tiny measured gap alone need not test the exact conclusion. No minimum loss for all alternative laws has been proved.

## What to measure

Use independent pulses from the same controlled source in each pair. Retain every result before forming the sum, including small readings. Randomize the two inputs and check brightness doubling, noise support and independence with known injections and isolated electronics. The table gives a 0.001916 increase in overlap for an equal mixture of payments 1 and 2 at $w=v=0.2$, versus zero for one size. The numbers are simulated. Estimating an overlap from binned records can itself increase it, so a direct finite diagnostic is useful.

At the dim setting give $+1/2$ for both readings in $[1,1.2]$, $-1/2$ for one in $[0,0.2]$ and one in $[2,2.2]$ in either order, and zero otherwise. The mean is $p_1^2/2-p_0p_2$ for raw integer probabilities $p_j$. It vanishes for one unit per Poisson event at any rate. For equally likely sizes 1 and 2 at dim rate one, it is $-e^{-2}/2=-0.067668$. At rate two the held-out mean is $-e^{-4}$. Reject the calibrated unit model below $-0.033834$ on **dim pairs only**. With absolute bias at most 0.005 the one-sided Hoeffding bound for range one gives 2,770 independent pairs for 1% size and at least 99% power against the specified alternative. Gain drift or noise tails crossing cell boundaries are leading sources of bias. The witness cannot reject all other steps or establish exact sufficiency.

Run `python3 LocalExchange/noisysum.py` with the [recorded environment](README.md#replay). The code mixes bounded noise densities over counts and allocations. Integration uses intervals between all knots, comparing 48 and 96 Gauss nodes for two errors and 24 and 48 for three. The omitted Poisson mass per law is below $3\times10^{-27}$, so the associated square-root error is below $6\times10^{-14}$. Integer probability recursion and direct convolution agree within $10^{-12}$ at width 0.2. Direct sampling uses 400,000 pairs per case and 30,000 repeated decision trials per model, seed 82010. A tiny negative gap at machine precision is numerical error.

This reduces the ideal comparison to two illuminated inputs and ordinary arithmetic. It adds a hard instrumental bound and exact preservation of brightness information. Standard coherent counting and a classical random pulse generator remain indistinguishable on these records. No physical principle yet requires the equality. Can the extra error be removed as well?
