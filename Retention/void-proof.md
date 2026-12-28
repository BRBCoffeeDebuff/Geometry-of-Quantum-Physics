# 31X · A half-interval gap theorem for distinct records

[Read the example](void.md) · [Protocol, references and searches](void-protocol.md) · [Reproduction record](README.md)

## The observation

Represent a launch by a finite random set of **distinct reported positions** on a circle of circumference 1. Let $K$ be its size. Times use the cumulative calibrated squared amplitude coordinate from [27F](../WaveHistory/halves-proof.md) and [31U](silent-proof.md), normalized by the prepared total. Zero-weight gaps may identify two clock times, another reason to specify the coordinate. No assumptions of independence, identical distributions, uniform positions, nonempty launches or bounded mean count. Multiplicity at a single position is invisible by definition.

Choose an independent uniform origin, and let $F(t)$ be the probability that the first fraction $1-t$ is empty. Equivalently, all positions are in the last arc of length $t$. Empty launches always contribute. Put $s=F(1/2)$. Test the unconditional identities

$$
F(t/2)=s F(t),\qquad 0\le t\le1.
$$

For $s>0$ this says that after a quiet half, the conditional probability of silence through the first $1-t$ of the remainder agrees with the original. It is a comparison of voids in nested windows. It need not imply a quantum state restart, arbitrary reshaping of the packet or even a restart for the full pattern. Without a physical symmetry this is a test of randomized cuts on completed records. For a claim about the actual start, require the void law to be invariant under moving the origin, or physically test the shifted preparations. We never condition away missed launches.

## The gap proof

On a nonempty realization let $g_i$ be its cyclic gaps, including a single gap 1 for one point. They are positive and sum to one. Sliding the forbidden interval through a gap gives allowed length $(g_i-1+t)_+$. Thus

$$
F(t)=p_0+\mathbb E\sum_{i=1}^K (g_i-1+t)_+,\qquad p_0=\Pr(K=0).
$$

This finite-circle forward-recurrence identity is elementary, related to [Daley–Vere-Jones Eq. (3.4.16)](void-protocol.md). Half-open endpoints affect a null set of origins. For $t\le1/2$ at most one summand can be positive. In particular $F$ is 1-Lipschitz there.

1. $F(0)=p_0$ and the restart test give $p_0=s p_0$. If $s=1$, all launches are empty since any one point has probability one half to fall in the forbidden arc. Otherwise $p_0=0$, so $s\le1/2$. If $s=0$, no gap can exceed one half almost surely, and the identity is vacuous. A pair of antipodal points suffices.
2. With no empty launches, $F(t)/t\to\Pr(K=1)$ as $t\downarrow0$. Each finite pattern with more than one distinct position eventually contributes zero and the ratio is bounded by one. The restart identity therefore gives $(1/2-s)\Pr(K=1)=0$. Moreover $s=1/2$ requires a gap of length one on every launch, hence $K=1$ almost surely.
3. For $0<s<1/2$ it follows that $K\ge2$ almost surely. Now use
   $$
   1-F(1-h)=\mathbb E\sum_i\min(h,g_i),\qquad
   s[1-F(1-h)]=F(1/2)-F((1-h)/2)\le h/2 .
   $$
   Divide by $h$ and let it decrease to zero. Monotone convergence gives $s\,\mathbb E K\le1/2$. The hypothesis itself has forced a finite mean. Thus $s\le1/4$ and $s=1/4$ forces $K=2$ almost surely.

This proves the gap and its sharp boundary. It also proves that a reported value .40 is inconsistent with exact restart, not a new one-record probability. A launch with one point fixed forever at the same source phase also gives $F(t)=t$ under random cuts. Only if the origin symmetry is physical does one distinct point then have the uniform law in the calibrated coordinate.

## What can inhabit the boundary?

For two points let $D\in(0,1/2]$ be the shorter separation. Then $F(t)=\mathbb E[(t-D)_++(t-1+D)_+]$, so $F(1-t)=1-2t+F(t)$. At $s=1/4$ the function $t^2$ satisfies both relations. The difference from it is symmetric about one half, and on the first half has supremum at most one quarter of its global supremum. Thus $F(t)=t^2$. Its right derivative for $t<1/2$ is $\Pr(D\le t)=2t$. With a uniform rotation the unordered pair therefore has the distribution of two independent uniform positions. Randomizing the cut does not specify their original joint orientation.

**Correlated pairs at every smaller positive half rate.** Take $\alpha=4s<1$. Choose level $k\ge0$ with probability $(1-\alpha)\alpha^k$. Put the first point uniformly around the circle. Add a uniformly chosen odd multiple of $1/2^{k+1}$ modulo 1 for the second. At level zero the points are opposite. At each positive level the chance both fall in a given half is $1/4$. In fact conditional on the first position in that half, exactly half the allowed offsets put the second there. Scaling the occupied half to the whole circle sends the allowed offsets bijectively to level $k-1$ and leaves the first position uniform. Conditioning on containment thus shifts the geometric level down by one, restoring its original law. This proves **full** restart of these pairs. Geometric weighting of inverse images is established in [Demers–Young, Eq. (2) and following construction](void-protocol.md). Here the uniform origin restricts the attainable half survival.

For $n=2^k$, $m=\lfloor nt+1/2\rfloor$, average over the offsets to get $F_k(t)=2mt/n-(m/n)^2$. For $k\ge1$, $F_k(t/2)=F_{k-1}(t)/4$. At $s=1/8$ the mixture gives $F(.75)=.515625$ while three independent positions give $.75^3=.421875$. Both pass restart. The [level check](void-dyadic.csv) explicitly sums all offsets through level 10. The [mixture](void-data.csv) uses 44 levels at $\alpha=.5$ with omitted probability $2^{-44}$.

## Removing assumptions

* **One fixed origin.** For uniform $U$, take positions $U,(1+U)/2$. The first report is always U, so every prefix void test from the fixed origin gives $F(t)=t$ with two distinct positions. The shorter separation is uniform on $[0,1/2]$. Moving the window gives $F(t)=t^2$. [Midpoint check](void-fixed.csv).
* **Loss and empty launches.** A perfect one-photon arrival law with independent efficiency $\eta$ gives $F(t)=1-\eta+\eta t$. A Poisson counter with mean one gives $e^{t-1}$, including its empty probability. Both fail exact restart at $t=0$ for nontrivial loss or rate. A missed launch is a real outcome.
* **Independent arrivals.** For one quantum pulse mode with exactly n photons and ideal time-resolved counting, expansion of the same creation operator over disjoint intervals gives ordinary multinomial occupation with squared mode weights. In that special model $F(t)=t^n$. For a number mixture it is $\mathbb E t^N$. A single equality $F(1/4)=F(1/2)^2$ then makes $\operatorname{Var}(2^{-N})=0$. This assumes the binomial splitting law. The correlated example shows why inferring three from $s=1/8$ fails without it.
* **Coincidences and saturation.** Perfectly coincident marks, or recording only one time in a gate with a long recovery time, can give $F(t)=t$ regardless of the number arriving. A classical device that chooses one threshold uniformly also passes. This argument does not yield an action spacing.

## What a finite time tagger can certify

For a window of width $0<h\le1/2$ chosen uniformly and independently, let A flag any report in the packet and B flag any in the window. Include both from each launch, including the possible zero pair. For a fixed record the mean score over origins is

$$
\mathbb E(2A-B/h\mid\text{record})=2\,1_{K>0}-\sum_i\min(1,g_i/h).
$$

It is zero on an empty launch and one on a single time. If all distinct recorded times have circular spacing at least h, the mean is $2-K$ for nonempty records, hence the overall score lower-bounds $\Pr(K=1)$. It is sharp on mixtures of zero, one and two locations at the stated resolution. A finite ring of equally spaced bins with a uniformly chosen bin as the window gives the same identity directly for the *number of occupied bins*. If the tagger already exposes every location reliably, simply counting occupied bins is easier.

Without the spacing premise, two positions separated by at least h in both directions have disjoint sets of window origins that would hit them. Thus that record's mean score is at most zero. In fact positive score requires the entire nonempty set to fit in an arc shorter than h. To see this, two gaps of length at least h already exhaust the allowed sum of two. If no gap reaches h, the sum is $1/h\ge2$. With just one such gap of length g the sum is $1+(1-g)/h$. Thus the score only lower-bounds the fraction of nonempty launches confined to a short arc. Two marks separated by $z<h$ give $1-z/h$. They can imitate a single time at any fixed resolution. See [spacing table](void-resolution.csv).

There is also a finite version of the gap inequality. With absolute restart discrepancy at most $\rho$ at $t=1-h$ and $s>0$, the mean score is at least $2(1-p_0)-1/(2s)-\rho/(hs)$. The error grows as the window shrinks. No finite scan of quiet intervals establishes the exact continuum theorem.

**Proposed record test.** Lock both flags on every independent trigger. Generate one private uniform origin per trigger, using a stored trace or independent gates that do not alter the report process. Verify timing, recovery, dark responses, window edges, the mapping to cumulative packet weight, launch independence and the circular boundary. With only 16 fixed bins the claim applies to occupied bins. To extend it to true event times needs separate resolution and spacing evidence. Constraining actual photons additionally requires an optical measurement model.

For $h=1/16$ the score lies in $[-14,2]$. The null is at most .80 single reported times under the spacing condition. The benchmark has probabilities .04 empty, .90 single and .06 double with separation $1/8$, so the mean is .90. At 524,288 launches, reject at mean at least .85 with absolute adverse systematic allowance .005. Hoeffding gives $\exp(-2N(.045)^2/16^2)<.000250$ for either false rejection or missing that alternative. The [simulated target](void-test.csv) gives .89402. The very close double gives .98676 despite having two distinct positions. The latter violates the spacing premise. The finite score is a mean, so a sample may exceed one.

[Direct window scans](void-origins.csv) refine 128 to 524,288 midpoint origins at fixed locations including wrapped gaps. These are integration points. The separate [launch simulation](void.py) uses 65,536 and 524,288 random records per scenario with seeds 3124001–2 and 99% simultaneous binomial intervals on 36 flag counts. Identities $10^{-9}$ and refined integration $10^{-5}$. [Power](void-design.csv) · [Plot](void_plot.py) · [Versions and commands](README.md).

**Decision.** A particular unobserved number of distinct timestamps can follow from a symmetry and restart law for voids. Real timestamps are themselves a physical premise. The smallest remaining gap is a bundle sharing one time. A splitter or controllable attenuation before detection can treat its members differently, provided it acts on them independently.
