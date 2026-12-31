# The information penalty for a fixed trine and for all its rotations

[Reader](extrarecord.md) · [Checks](extrarecord-check.md) · [Literature and protocol](extrarecord-protocol.md)

### Starting result

Use the assumptions of [44L](bias-proof.md) and [44M](lean-proof.md). The record includes every piece of side information available to the later reader. Every binary direction has exact pure qubit rates. The extra trine has visibility $v$ and its response may depend on the full analyzer. Use exact conditional rates and no postselection.

For uniform sphere input let $\epsilon=I(X;M)-(\ln4-1/2)$ in nats. Infinite information makes the lower bound automatic. Otherwise the posterior density $f_m(x)$ relative to uniform sphere probability exists almost surely. By the [posterior inequality of 44M](lean-proof.md), for some directions $u_m$ and $g_m(x)=4(u_m\cdot x)_+$,

$$
D=E_M\operatorname{TV}(f_m,g_m)\le B\sqrt\epsilon,\qquad B=2+1/\sqrt8.
$$

This is an explicit dependence on an earlier project proof. No uniformity of $u_m$ is assumed. The marginal record law times $f_m(x)$ gives the input-conditional record law for almost every $x$. We only evaluate densities at randomized inputs of bounded density.

### Three binary error comparisons

Apply a common rotation $R$ to the [57I inputs](sixtrine-proof.md). At one record put $p_{ij}=g_m(Rx_{ij})$. The **best** trine score summed over these six entries with those weights equals

$$
\sum_{k=1}^3\min(p_{ik},p_{jk}),\qquad \{i,j,k\}=\{1,2,3\}.
$$

Indeed sort the three projections $u_m\cdot R n_i$ as $H\ge A\ge L$. By the pointwise calculation in 57I the best total is $4(A-L)/\sqrt3$. Only the pair ending at the lowest label can have a positive minimum, and that minimum is exactly this number.

For each $k$ ask the binary question distinguishing $Rx_{ik}$ from $Rx_{jk}$ along their difference axis. Its two errors at the record weighted by the two entries sum to at least their minimum. Thus the achieved trine score minus the three binary error sums is nonpositive on the reference densities at each record. On the **actual** laws each pair of inputs is separated by 60 degrees, so its two quantum errors sum to $1-\sin(30^\circ)=1/2$. All three pairs together, divided by six, give $1/4$.

For each input its coefficient in the contrast lies in $[-2,1]$. Replacing the reference posterior by the actual one increases the averaged contrast by at most $3KD$ if the mixture of the six rotated inputs has density bounded by $K$ relative to uniform. Indeed the positive and negative parts of $f_m-g_m$ each integrate to the total variation and incur factors one and two. This argument permits the binary choices to depend on $R$.

### Just one trine

Keep the detector fixed. For $0<h\le(1-\sqrt3/2)/2$ choose a uniform rotation axis and an independent angle with $\sin^2(\theta/2)=hU$, $U\sim\operatorname{Beta}(3/2,1/2)$. Each rotated input is uniform on a cap of sphere area fraction $h$. In fact $(1-x\cdot Rx)/2=hU(1-Z^2)$ with $Z$ uniform on $[-1,1]$ independent of $U$. The factor $1-Z^2$ is $\operatorname{Beta}(1,1/2)$. Its product with $U$ is uniform since the integer moments multiply to $1/(k+1)$ and determine the law on the unit interval. Azimuthal symmetry proves the cap law. The cap radius is at most 30 degrees and the six interiors are disjoint, so $K=1/(6h)$.

Since $E[Rx]=(1-h)x$, the expected score of the fixed trine is $(1-h)v\sqrt3/6$. Hence

$$
\epsilon\ge \left(\frac{2h}{B}\left[(1-h)v\sqrt3/6-1/4\right]_+\right)^2.
$$

The best $h$ here is $(1-\sqrt3/(2v))/2$ for $v>\sqrt3/2$. At $v=1$ this bound divided by $\ln2$ gives $1.7481352\ldots\times10^{-6}$ bits.

### Every orientation

Use uniform rotations and rotate the trine too. Each input is now uniform. At each fixed record with reference posterior $g_m$, averaging the maximal score over rotations gives $1/4$ by [57I](sixtrine-proof.md), whatever $u_m$ is. Comparing the score alone in $[-1,1]$ gives

$$
\epsilon\ge\left(\frac{[v\sqrt3/6-1/4]_+}{2B}\right)^2.
$$

At $v=1$ this gives $9.73935\ldots\times10^{-5}$ bits. These weighted evaluations of a table can correlate the chosen settings with inputs. The prepared record kernel must be independent of the later choice conditional on the input. The axes in the binary-only information theorem are still independently available. For $v\le\sqrt3/2$ the cosine record with exact projective readers and the [random pair rule](sixtrine-proof.md) attains the original minimum. Thus the onset is sharp, even though the magnitude remains open.
