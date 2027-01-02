# One reference, calibrated examples and the chord minimum

[Reader](rankread.md) · [Checks](rankread-check.md) · [Literature and protocol](rankread-protocol.md)

### Assumptions

Use a unit vector $v$ and a strongly continuous unitary representation $U$ of $SU(m)$, $m\ge3$, with arbitrary multiplicities. The vector can include fixed spectators. If a purification is used, it is part of the specified geometric preparation. Do not vary purifications to fit data. Let $K_i$ consist of the determinant-one monomial matrices sending path one to path $i$ up to phase. Each $U(k)v$ with $k\in K_i$ is a certain example for label $i$. Write
$$a_i(g)=\max_{k\in K_i}|\langle U(k)v,U(g)v\rangle|.$$
Compactness ensures a maximum. Larger $a$ means smaller ray angle. This definition optimizes only over the known preparations of a given label. The reader assigns ordinary probabilities $q_i(g)$ to an exhaustive list of mutually exclusive labels. No effects, additivity on Hilbert subspaces, angle contraction or continuity of these probabilities are assumed.

Fix one reference label and setting with overlap $0<r<1$ and unknown success probability $0<b<1$. For every $a=a_i(g)$, $q=q_i(g)$ and positive integers $n,k$, require
$$a^n>r^k\Longrightarrow q^n\ge b^k,\qquad
a^n<r^k\Longrightarrow q^n\le b^k.$$
Equal geometric matches impose no condition. The left uses multiplicative overlap for independent strings (equivalently tensor-product geometry with separate calibrated examples). The right uses independent records. Deterministic filler trials can equalize lengths. The assumption compares distinct recipes on the same reader. It does not follow from independence alone.

Finally minimize **only** the geometric expense $W=(m/2)\mathbb E_g\|(U(R)-I)U(g)v\|^2$ of [53D](sixthturn-proof.md), using the same sixth turn and Haar measure. No identification of $W$ with a count rate enters.

### 1. The ranking is equivalent to a power

If $a=0$, letting $k$ grow at $n=1$ gives $q=0$. If $a=1$, taking $k=1$ and growing $n$ gives $q=1$. For $0<a<1$, comparisons on both sides give $0<q<1$. The positive rationals $k/n$ bracket $\log a/\log r$ arbitrarily closely. Taking logs and respecting the negative denominator, the same cuts must bracket $\log q/\log b$. Thus
$$q=a^\gamma,\qquad \gamma=\log b/\log r>0.$$
Conversely any such power satisfies the comparisons. The rational separation is the familiar [two-slope argument](rankread-protocol.md). This equivalence measures the content of the postulate.

### 2. The wave is selected before fixing the exponent

Two examples of different labels have zero overlap. Otherwise their cross-response would be positive by Step 1. Their closed linear spans $L_i$ are therefore mutually orthogonal. For each permutation representative sending the marked path to $i$, its uniform vector average over powers of the center lies in $L_i$. Its norm is $\sqrt{x}$ where $x$ is the center-trivial weight of $v$. All $m$ such vectors have the same invariant component of squared norm $p$. Their mean has squared norm $x/m$, hence $p\le x/m$.

This is the entire reader input needed for the geometric proof of [53D](sixthturn-proof.md). The trace calculation there is a norm calculation. With $\delta$ outside the fundamental and conjugate types it gives $W\ge1+\kappa\delta$. The ordinary defining representation with coordinate squared probabilities satisfies every condition, including existence of an interior reference, and costs one. Thus $W=1$ and $\delta=0$ at a minimum.

The two signs have different center characters. Projecting a calibrated vector onto either sign by a finite center sum preserves $L_i$. Averaging against the individual torus characters isolates every initial coordinate in $L_1$. Any coordinate other than the first can be fixed up to phase by a determinant-one permutation moving the first to another path. Its isolated vector would belong to two orthogonal spans. Thus
$$v=e_1\otimes u\ \oplus\ \bar e_1\otimes w,\qquad \|u\|^2+\|w\|^2=1.$$
For each $i$ a calibrated path phase $\phi$ gives overlap magnitude
$$\left|\|u\|^2 e^{-i\phi}g_{i1}+\|w\|^2 e^{i\phi}\overline{g_{i1}}\right|.$$
The triangle bound $|g_{i1}|$ is attained at $\phi=\arg g_{i1}$, or any phase at zero. A spare path compensates the determinant. This explains the use of all calibrated phases.

### 3. The exponent

A balanced column $(1,1,0,\ldots)/\sqrt2$ now requires $2(1/\sqrt2)^\gamma=1$. Hence $\gamma=2$ and $q_i(g)=|g_{i1}|^2$ for every setting, even though no numerical reference probability was specified. One nontrivial lossless column would suffice. In standard quantum theory the column and projective rule are given at the outset.

### 4. Separate failures

* Allow an unranked miss. The assignment $q_i=|g_{i1}|^4$, with the rest missing, preserves calibrated certainties and every order comparison, and costs one. Knowing one nontrivial setting is lossless would exclude it.
* Drop the ranking. Normalized fourth powers are calibrated, continuous and permutation symmetric, with no loss. They give the wrong ordering in the reader example.
* Drop the geometric minimum. In $s$ identical tensor copies of a coordinate mark, $a_i=|g_{i1}|^s$ and $\gamma=2/s$ works. For $s>1$ this costs more by 53D. Single path statistics alone cannot tell these models apart.
* Drop independence of successes. Use the stationary process in the [checks](rankread-check.md). Even the unbounded list of strict comparisons admits a different marginal law.

The formulation lives on the relative orbit of one specified preparation. It supplies neither a rule for all mixed states nor a joint rule for arbitrary entangled systems. Geometric minimization, product geometry, operational ordering and existence of an exhaustive record are distinct premises.
