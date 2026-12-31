# 27S · One reference, two axes and a complete meter record

[Reader first](fringe.md) · [Literature](fringe-protocol.md) · [Numerics](fringe-test.md)

## A pairwise equivalence

Use two unit inputs $u,v$, with phases chosen so $\langle u,v\rangle=c\in[0,1]$. The meter laws on their rays are $P,Q$ on the same record space, including failures. Consider a binary reference with settings $Z$ (path) and $X$ (recombination). Signs have values $\pm1$. Demand the following operational properties for this pair.

1. At $Z$ the signed branches have joint measures $P/2,Q/2$. In particular their weights are equal, and conditional meter laws agree with those for direct preparation.
2. Both settings have the same meter law $M=(P+Q)/2$. The unconditional mean of $X$ is a given $C$. Its identification with $c$ is an extra calibration.
3. For every measurable group $E$ of positive $M$ mass, the conditional means of the two signs obey $Z_E^2+X_E^2\le1$. These are conditional means from two different settings. No simultaneous values are required.

**Claim.** An $X$ table satisfying these conditions exists if and only if
$$
|C|\le\mathcal A(P,Q)=\int\sqrt{p q}\,dM,\qquad p=dP/dM,\quad q=dQ/dM.
\tag{1}
$$

In fact the path bias density is $z=(p-q)/2$. Let $x$ be the Radon–Nikodym derivative against $M$ of the signed difference of $X$ cells. Then the third premise holds exactly when $z^2+x^2\le1$ almost everywhere. Sufficiency follows from convexity. For necessity take a countable dense set of directions on the circle. In each direction the projection is at most one almost everywhere, since a positive-measure set above one would contradict the group condition. Intersection of the countably many full-measure sets gives the disk.

Since $p+q=2$, one gets $|x|\le\sqrt{1-z^2}=\sqrt{pq}$. Integrate for necessity. Conversely put $x=C\sqrt{pq}/\mathcal A$ if $\mathcal A>0$, or zero if both vanish. The two joint $X$ measures $(1\pm x)dM/2$ work. At positive saturation $C=\mathcal A$ the aligned component is forced to be $\sqrt{pq}$ almost everywhere. This statement includes atoms and disjoint supports. A vanishing $C$ alone gives no constraint on $P,Q$.

Taking $C=c$ for every pair gives precisely [27P's global premise](narrow-proof.md#domain-and-claim) at the level of **existence of individual tables**. No common dynamics or common measurement operator across pairs follows from this construction. If the joint $X$ cells were already measured, (1) alone is insufficient to check them. For example with identical laws and zero mean $X$, no disk violation is possible, but with disjoint laws and zero mean $X$ an assignment of $+1$ on one support and $-1$ on the other violates the disk everywhere. Without the disk one can always set $x=C$ and preserve both marginals. A shared random record drawn from $M$ followed by randomized signs conditional on that record realizes these tables. Thus no-signalling of the meter marginal alone supplies no bound.

## Price in standard theory

For the pure joint vector $(|0\rangle u+|1\rangle v)/\sqrt2$ the usual squared rule gives $Z$ branch weights $1/2$ and $X$ bias $c$ from $\|u\pm v\|^2/4$. For a meter effect $F_E$, the unnormalized conditional reference matrix has diagonal $\langle u,F_Eu\rangle/2,\langle v,F_Ev\rangle/2$ and off-diagonal $\langle v,F_Eu\rangle/2$ with its conjugate. Positivity gives the disk (and the third phase component). Equivalently $|\langle v,F_Eu\rangle|\le\sqrt{P(E)Q(E)}$. This is the familiar fidelity and coherence comparison. [Korotkov Eq. (11)](https://arxiv.org/pdf/0806.3614#page=4) gives the binary form. Treat this argument as prior work.

There is a second risk of circularity. If one assumes *also* that the $X$ branches prepare the normalized sum and difference with mean $c$, their weights are already $(1\pm c)/2$. These are the squared-norm weights for equal-length vectors. The table equivalence above imposes no conditional state law for $X$. [27Q](intersect-proof.md) requires another premise about conditional rays, with free weights, including unequal input magnitudes. These costs belong in any comparison of explanations.

## A full record versus every binary processing separately

Take $P_y=\mathcal N(y,\sigma^2)$ with $\sigma>0$. Demand contrast $c=\exp[-(y-z)^2/8]$. Write $a=|y-z|/2$, translate the midpoint to zero and let $t=a/\sigma$. Full affinity is $\exp(-t^2/2)$ by completing a square. Nonexpansion holds for all pairs exactly when $\sigma\ge1$.

For a common randomized binary channel $0\le k(x)\le1$, let $p,q$ be its two yes probabilities. The resulting affinity is $\sqrt{pq}+\sqrt{(1-p)(1-q)}$. **Over all these channels its minimum is**
$$
B(t)=2\sqrt{\Phi(t)\Phi(-t)},
$$
where $\Phi$ is the standard normal cumulative distribution function. The following steps assemble familiar threshold and probit results from [the screen](fringe-protocol.md).

* Choose the sign of the binary outcome so $q\ge p$. At fixed $p$, the affinity decreases with $q$ on this range. A threshold maximizes $q$ by the increasing likelihood ratio of the right-shifted distribution to the left. To see it, integrate the difference of the threshold and $k$ against the right density minus a multiple of the left density chosen to make the factor vanish at the threshold. The product is pointwise nonnegative and the left integral cancels. Constant channels give affinity one.
* Write $H(x)=\arcsin\sqrt{\Phi(x)}$. A threshold at $\sigma b$ yields angle $H(b+t)-H(b-t)$ between the two unit square-root vectors. This is largest at $b=0$. Indeed $H'=\phi/(2\sqrt{\Phi(1-\Phi)})$ is even and decreases away from zero. For standard density $\phi$ the reciprocal squared derivative divided by four is
$$
\frac{\Phi(x)\Phi(-x)}{\phi(x)^2}
=\int_0^\infty\int_0^\infty e^{-(r^2+s^2)/2}\cosh(x(r-s))\,dr\,ds,
$$
by shifting the two tail integrals and exchanging $r,s$. The right side increases in $|x|$. The integral of $H'$ over a fixed-length interval is therefore largest when centered. This yields the stated minimum.
* Pólya's inequality gives $B(t)\ge e^{-t^2/\pi}$. A direct proof uses two independent standard normals. The probability of being outside $[-t,t]^2$ is $B(t)^2$. In polar coordinates this is the angular mean of $\exp[-t^2/(2\max(\cos^2\theta,\sin^2\theta))]$. The mean of $1/\max(\cos^2\theta,\sin^2\theta)$ is $(4/\pi)\int_0^{\pi/4}\sec^2\theta\,d\theta=4/\pi$. Jensen proves the bound. Near zero, $B(t)=1-t^2/\pi+O(t^4)$.

Hence every binary processing permits the required unconditional contrast for every pair exactly when
$$
\sigma\ \ge\ \sqrt{2/\pi}\ \simeq\ 0.797885 .
$$
Sufficiency follows from the exponential bound and necessity from the expansion. This threshold is for the class of shifted normal records. It is not a characterization of arbitrary laws. The interval from $\sqrt{2/\pi}$ through values strictly below one separates the two tests. Once one agrees to a *single* signed $X$ measure covering every event, the disk argument at the start instead gives the full bound.

## Finite example and erasure

At $a=0.56,\sigma=0.8$, the minimum binary affinity 0.856545 exceeds $c=0.854875$. For a left-center-right partition at $\pm0.5$, put $l=\Phi((a-0.5)/\sigma)$ and $r=\Phi((-a-0.5)/\sigma)$. The left pulse probabilities are $(l,1-l-r,r)$, the right pulse has the reversed triple. The ceiling becomes $1-l-r+2\sqrt{lr}=0.820513$ to six decimals. Thus **three is the smallest number of groups for this pair** when only the path cells and unconditional $X$ bias are prescribed. The result is insensitive to numerical rounding. For example integrate the alternating Taylor expansion of $e^{-x^2/2}$ on $[0,1.325]$ through degree 20, bounding the integral error by $1.325^{23}/(23\cdot2^{11}11!)$ before dividing by $\sqrt{2\pi}$. This gives $0.52989<l<0.52990$ and $0.09258<r<0.09259$, so the three-bin ceiling is below 0.821. The binary side follows analytically for all pairs.

Independent erasure to a distinct missed-meter cell with probability $e$ changes any retained partition affinity $B$ to $e+(1-e)B$. Every binary processing of the resulting record is also a randomized binary processing of the original value. The missed cell is a fourth recorded category in the practical [test](fringe-test.md), not a discarded trial. The three-group minimality statement pertains to the ideal example.
