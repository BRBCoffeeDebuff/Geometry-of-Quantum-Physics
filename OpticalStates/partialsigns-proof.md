# Two axes with every missing position retained

[Reader](partialsigns.md) · [Checks](partialsigns-check.md) · [Prior work](partialsigns-protocol.md)

**Visibility convention.** For compatibility, visibility loss acts inside the target device after the trusted qubit is supplied. The earlier classical measurement has access to that qubit before the loss. If instead both devices receive the same already depolarized state, the common input attenuation multiplies both predictions. It cannot restore exact compatibility at any nonzero attenuation factor when all equatorial inputs are tested. See [the distinction in 49Z](onebound-proof.md).

Use [49V](unanimous-proof.md) with independent erasure probability $d=1-\eta$ per sign. Summing over the erased positions gives the following input measurement. A category $i$ has rate $r_i$ and a sign whose mean is $V c_i\,u\cdot n$ for unit input direction $u$, input visibility $V$ and choice $n=X$ or $Y$.

| Category | $r_i$ | $c_i$ |
|---|---:|---:|
| Three matching signs | $5\eta^3/8$ | $39/40$ |
| Exactly two, matching | $9\eta^2d/4$ | $5/6$ |
| Exactly one | $3\eta d^2$ | $5/8$ |
| Three split, use majority | $3\eta^3/8$ | $1/8$ |
| Two opposite or all missed | $d^3+3\eta^2d/4$ | 0 |

The last category may use a private fair sign. The omitted pattern details can be regenerated independently given the category and sign. In particular for an opposite pair both orders are equally likely. For any observed pair the sign product has mean $1/2$, so agreement has probability $3/4$. Its unconditional signed mean is $5V u\cdot n/8$ by averaging the two individual signs. Dividing gives the listed contrast $5/6$.

## General exact compatibility criterion

For any such list with the same categories at both perpendicular choices, a classical record of the unknown input made before the choice can reproduce the table if and only if there are nonnegative matrices $p,z$ with

$$p=p^T,\quad \sum_jp_{ij}=r_i,\quad
\sum_j z_{ij}=r_i V c_i,\quad
z_{ij}^2+z_{ji}^2\le p_{ij}^2.$$

Assume nonnegative contrasts by relabeling signs. Given any parent measurement, average with its axis swap and relabel the outputs accordingly. For each flag pair $(i,j)$ let $p_{ij}$ be its mass on the mixed state. Sum the signed first-axis Bloch components of the effects in this block to obtain $z_{ij}$. By the swap symmetry the corresponding second sum is $z_{ji}$. Their norm is at most the block mass, by the triangle inequality applied after the independent sign changes. If an entry of $z$ is negative, set negative entries in its row to zero and shrink the positive entries of that row to retain its required nonnegative sum. This only decreases absolute values. Necessity follows.

Conversely the four effects per block for signs $s,t=\pm1$ are
$$(p_{ij}I+s z_{ij}X+t z_{ji}Y)/4.$$
The disk condition gives positivity. Summing gives the required marginals and identity. No extra symmetry of an actual decoder has been assumed.

## Exact separation at 90% efficiency

First blank every incomplete launch. The strong, weak and blank probabilities are $h=5\eta^3/8$, $l=3\eta^3/8$, $1-h-l$. Whenever $h\le1/2$, couple strong with weak in both orders with mass $l$ per order. Couple strong with blank with mass $h-l$ per order and put $1-2h$ on double blank. Set $z_{ij}=p_{ij} V c_i$. This works since $(39/40)^2+(1/8)^2<1$. It covers every visibility at .90 efficiency, including the detailed complete split votes.

Instead keep the first two categories of the table as one signed record, scoring the others zero. At $\eta=.9$ their combined mass is .637875, with signed amplitude $.596109375 V$. Apply the perpendicular bound of [49V](unanimous-proof.md). At $V=1$ the excess is
$$ .596109375-(\sqrt2-1)\,.637875-(1-1/\sqrt2)>.03899.$$
It remains above .036 at $V=.995$. Thus the original 27 patterns cannot all come from an early measurement. At $\eta=.80,V=1$ the same comparison still has excess .00726, below the earlier combined calibration margins. These conclusions use complete denominators, including total loss. An erasure rate depending on a hidden setting could change the quantum forecast. The linear early-measurement bound needs no independence assumption about the decoder's losses.
