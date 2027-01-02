# Unequal internal dimensions remove the negative weight

[Reader](thirds.md) · [Checks](thirds-check.md) · [Literature and protocol](thirds-protocol.md)

Adopt [54N](smallerstep-proof.md) with a three-tick field excitation, pure returned reserve of five ticks, degenerate qubit, a consumed two-tick supply and a receiver initially empty outside its share. No side channel. The source level $k$ has receiver partner $5-k$. Use the following Schmidt data. Each row has probability $1/3$. At each level the indicated conditional mass is divided equally among its occupied labels.

| Residue $j$ | Lower, upper levels | Lower, upper masses | Dimensions | Next residue |
|---|---|---|---|---|
| 0 | 0,3 | $1/5,4/5$ | 2,4 | 2 |
| 2 | 2,5 | $4/5,1/5$ | 4,2 | 1 |
| 1 | 1,4 | $1/2,1/2$ | 3,3 | 0 |

We construct the normalized state on reference $R$, final source label $A$, incoming receiver label $B$ and field $M$ within each row. The $B$ labels below refer to the **paired initial source energies**. Require $RB$ and $RA$ marginals to be products of $I_2/2$ with the incoming and target row distributions. These two identities imply local isometries and full return by the column and row argument in [54N](smallerstep-proof.md). Distinct input residues have distinct receiver labels, and their final source residues are distinct. Thus cross terms disappear from both marginals while the full state retains their phases.

### The restriction that stopped the first attempt

For row 2, vacuum must take mass $v=3/10$ from the lower input to the upper output, since the lower mass drops from $4/5$ to $1/2$. Write $b$ for the lower input multiplicity, $a$ for the upper output multiplicity. The vacuum vector on $RAB$ contributes a positive $RB$ reduction of rank at most $a$, bounded by $0.8I/(2b)$ in its block. The analogous $RA$ contribution has rank at most $b$ and is bounded by $0.5I/(2a)$. Thus

$$
v\le\min\{0.4a/b,\ 0.25b/a\},\qquad 6/5\le b/a\le4/3.
$$

This rules out equal multiplicities for these uniform blocks independently of the chosen vacuum vector. With a two-level pair in each row, possible extra two-photon paths in row 0 are excluded by its energy equation. In row 2 the one-photon choice here is part of the construction. If a two-photon path moves upper to lower, its weight would only increase the required vacuum flow.

### Completing the marginals

For $a=3,b=4$ take the normalized $2,a,b$ tensor $Z$ from [Bryan et al., Eq. (2.10)](thirds-protocol.md). In zero-based indices its only nonzero entries are

$$
Z_{0,k,k}=\sqrt{\frac{a-k}{a(a+1)}},\qquad
Z_{1,k,k+1}=\sqrt{\frac{k+1}{a(a+1)}},\qquad 0\le k<a.
$$

Each individual marginal is maximally mixed by summation. Use $\sqrt v Z$ at vacuum. Its $RB$ and $RA$ reductions are $v/a$ and $v/b$ times projections of ranks $a,b$ respectively. Consequently the two deficits

$$
L=\frac{0.8}{2b}I_{RB}-v\,\operatorname{tr}_A|Z\rangle\langle Z|,
\qquad
H=\frac{0.5}{2a}I_{RA}-v\,\operatorname{tr}_B|Z\rangle\langle Z|
$$

are positive, have traces 0.5 and 0.2 and have scalar $R$ reductions. On the lower-to-lower one-photon edge purify $L\otimes I_{A,\rm low}/3$ in the photon modes. On the upper-to-upper one-photon edge purify $H\otimes I_{B,\rm high}/2$. They meet the opposite fixed marginal automatically. The purifications can reuse the mode list because the two edges differ in both $A$ and $B$. The ranks needed are $5\cdot3$ and $6\cdot2$. Vacuum cross terms vanish after tracing the field.

For row 1 swap the $A,B$ labels of row 2 **and exchange the low and high ends**. This reverses the marginals with complementary energies. Row 0 uses [54L's one-step solution](commonstore-proof.md) with a two-dimensional maximally entangled spectator label. It moves the lower mass from $1/5$ to $4/5$ using vacuum with probability $2/5$. All entries obey $k+2=k'+3N$. Reassembling equal-amplitude rows gives the same initial reserve with the input delivered. Every photon component has the same frequency. Vacuum probability is $(0.4+0.3+0.3)/3=1/3$ and the expected field energy equals the fixed two-tick receipt. This does not establish a global optimum.
