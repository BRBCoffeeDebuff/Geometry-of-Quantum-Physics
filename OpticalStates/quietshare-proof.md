# Minimum correlation of two local response records

[Plain language](quietshare.md) · [Literature and protocol](quietshare-protocol.md) · [Data and controls](quietshare-check.md)

## Domain

Take a fixed nonzero periodic wave primitive $f$, with action $A=2\pi\sum_{k\ne0}|k||f_k|^2$ in [36H's normalization](clock-proof.md). The three outgoing histories are scaled by $\sqrt{x},\sqrt{y},\sqrt{1-x-y}$ with phases and delays compensated, $x,y\ge0,\ x+y\le1$. Such a column extends to a passive orthogonal mixer. The sum of the three actions is $A$. The third port is discarded **optically**. All trials remain in the statistics. No local field feature encodes the partner's setting beyond the given fraction. These are strong preparation and apparatus assumptions.

Draw a pair of classical records $(S,T)$ independently of the settings. Side one receives $x,S$ and private randomness, side two receives $y,T$ and independent private randomness. This allows all measurable local binary response functions, with any correlation already included in the records. Define cost as $I(S;T)$, relative entropy of their joint law from the product of their marginals. Use nats in calculations and divide by $\ln 2$ to obtain bits. It is not the random seed entropy or a communication rate.

Imitate the one-photon probabilities
$$
 P_{10}=\eta x,\quad P_{01}=\eta y,\quad P_{11}=0,\quad P_{00}=1-\eta(x+y)
$$
with $0\le\eta\le1$. The target is a table of conditional frequencies. No photon or discrete amount is assumed in the simulator.

## First remove a false shortcut

If independent matching counters have blank response $b(u)$ at action $u$ and their joint blank is unchanged by any division at every total $u+v\le A$, then $b(u)b(v)=b(u+v)$, $b(0)=1$. As [previously established](../Receivers/pair.md), either every positive signal fires or $b(u)=\exp(-\kappa u)$, $\kappa\ge0$ in inverse action units. Indeed a zero propagates to its repeated halves and then upwards by monotonicity. Otherwise $-\log b$ is nonnegative additive, hence linear by rational approximation. This assumes the same factorization for the two parts of a common signal as for independently prepared inputs. A fixed total alone is weaker. For example $b(u)=\exp[-2u/A-.1\sin(2\pi u/A)]$ is monotone, gives constant product on $u+v=A$ and fails the general equation. At even one balanced setting two independent positive event probabilities already give a positive double.

## Exact grid theorem

Set $x=j/M$, $y=k/M$, $j+k\le M$. Write $h=1-\eta$, $a=\eta/M$, $d=h+a$. For $0<\eta<1$, $M\ge2$, the least cost in nats is
$$
 I_M=-\log d-(M-1)h\log(d/h).
$$
It is zero at $\eta=0$ and $\log M$ at $\eta=1$. The unattenuated single-port settings can be included.

**Reduction without monotonicity.** Enlarge each record with its own independent coins for all tested settings. This leaves mutual information unchanged. On a given side let $D$ be the smallest positive index below $M$ with a yes answer, or $M$ if none. For each $j<M$, $\Pr(D\le j)\ge\Pr(\text{yes at }j)\ge ja$. Let $p_i=a$ for $1\le i<M$ and $p_M=d$. By this stochastic ordering we can transform $D$ locally to $I\ge D$ with marginal $p$. Specifically choose a uniform rank inside the probability interval of $D$ in its own cumulative distribution and invert the target cumulative distribution. Use independent private ranks on the two sides.

The two first indices cannot sum to $M$ or less, since that very pair of settings was tested and has zero doubles. This uses finitely many almost-sure constraints. The new indices therefore satisfy $I+J>M$ almost surely. By data processing their mutual information is no larger than the original cost. This argument uses only the indicated marginal lower bounds. It does not require monotone response of either original station.

**Optimization.** Write $r=d/h$, $f_i=r^{(M+1)/2-i}/\sqrt d$. The probability matrix
$$
 Q_{ij}=p_i p_j f_i f_j\,{\bf1}_{i+j>M}
$$
has the required marginals. Indeed $\sum_{j=M+1-i}^M p_j f_j=f_M[d+a\sum_{l=1}^{i-1}r^l]=d f_M r^{i-1}=1/f_i$. For every feasible $P$,
$$
 D(P\Vert p\otimes p)=D(P\Vert Q)+2\sum_i p_i\log f_i .
$$
The last term is $I_M$ by summation, so $Q$ uniquely minimizes cost among the compressed tables. This is the ordinary entropy projection identity. At perfect efficiency the two uniform indices sum to at least $M+1$, with exactly that expectation. They must be reflections, and the cost is $\log M$.

**Attainment.** Use $Q$ for the two instructions. Answer yes at index $j<M$ if the instruction is at most $j$, and never at zero. At full power always accept indices below $M$ and accept the last with private probability $a/d$. The partner then gets zero power. These rules reproduce the whole table. Allowing unmeasured private outcomes or nonmonotone local circuits cannot lower the stated cost.

## All fractions

Every continuum solution must work on every grid. Taking $M\to\infty$ gives the lower bound
$$
 I_\infty=-\log(1-\eta)-\eta .
$$
For $0<\eta<1$, choose thresholds $U,V$ on $[0,1]$ with joint density
$$
 q(u,v)=h^{-1}\exp\!\left(\frac{(\eta-u)_++(\eta-v)_+-\eta}{h}\right){\bf1}_{u+v>\eta}.
$$
For $u<\eta$ the marginal integral up to $v=\eta$ is $1-e^{-u/h}$ and the remaining tail is $e^{-u/h}$. For $u\ge\eta$ replace $u$ by $\eta$ in these expressions. Both marginals are uniform. Fire for $U<\eta x$ or $V<\eta y$ on the respective sides. A double would require $U+V<\eta$, impossible. Integrating $\log q$ against $q$ gives $-\log h+(\eta^2-\eta)/h=I_\infty$. At efficiency one the grid bound diverges and $V=1-U$ works with infinite mutual information.

Reflecting $V$ gives $\eta-V\le U$ with fixed uniform marginals on shifted intervals, an instance of [Butucea et al., Theorem 5.4](quietshare-protocol.md). The extra step here is why a cost lower bound of this kind applies to arbitrary local response records on the optical setting triangle. Grid tests avoid any uncountable intersection of almost-sure statements.

## Imperfect exclusion

Assume lower bounds $ja$ at each local index $1\le j<M$ and double probabilities at most $\delta$ at all positive pairs with $j+k\le M$. Construct the same delayed indices as above. The probability of a forbidden pair is at most $B=\binom M2\delta$ by the union bound on the original response tables. A smaller bound is the sum of individual upper limits. Define $W=\binom M2 a^2$ and $F=f_1^2$. For $0<z\le F$ use the density ratio $f_i f_j$ on allowed pairs and $z$ on forbidden pairs. Its product-law integral is $1+Wz$. By normalizing this positive measure and dropping a relative entropy we obtain
$$
 I(S;T)\ \ge\ I_M-B\log(F/z)-\log(1+Wz).
$$
Indeed at most mass $B$ pays any reduction of the log ratio, at most $\log(F/z)$ each. Choose $z=\min(F,B/[(1-B)W])$ for $0<B<1$. At zero use the exact argument. A negative lower bound is replaced by zero. No near-perfect calibration at a continuum of settings is needed.

**Where the proof would fail.** With just complementary settings, two early yes answers need not be tested together. Also, a central sampler informed of both fractions can sample a categorical result and send the decision. It uses no pre-existing correlation between the local records, changing the assumed causal order. A device routing a particle upstream can do the same. The lower bound is not a Bell inequality or a statement about nonlocality.
