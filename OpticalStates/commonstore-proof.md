# Two fixed marginals constrain the energy of the connecting field

[Reader](commonstore.md) · [Checks](commonstore-check.md) · [Literature and protocol](commonstore-protocol.md)

Use the [protocol](commonstore-protocol.md). Total shared energy $L\ge1$ in units $\hbar\omega$ is sharp, the message is degenerate with dimension $d\ge2$, the source finishes with a fixed blank and the reader may consume its share. All resources are initially pure jointly, including a logical test pair with remote half $R$. Immediately after emission name the spent source $A$, untouched receiver share $B$ and field $M$. The global state on $RABM$ is pure. The absence of any prior message at $B$ and exact recovery from $BM$ imply

$$
\rho_{RB}=I_R/d\otimes\sigma_B,\qquad \rho_{RA}=I_R/d\otimes\sigma_A.
$$

The first follows by locality, the second by [decoupling](quietqubit-proof.md). The average number $\mu$ is input independent by energy conservation and the same fixed marginals. Let $p_k$ be the initial source energy law (receiver energy $L-k$) and $q_k$ the spent source law. Then $\mu=\sum k(p_k-q_k)$.

### Local bound on the vacuum

Diagonalize both store states within energy blocks. They commute with local energy by sharp total energy. At vacuum, write $x_{iab}$ for the amplitudes in reference and store bases and $C_{ab}=\sum_i|x_{iab}|^2$. Write $\alpha_a,\beta_b$ for positive eigenweights, omitting null columns. For fixed $b$, its vacuum column outer product is bounded by $\rho_{RA}$. Conjugating by its inverse square root on support gives $\sum_a C_{ab}/\alpha_a\le1/d$. Likewise $\sum_b C_{ab}/\beta_b\le1/d$.

Restrict to $a$ of energy $k$ and $b$ of energy $L-k$, the only possible vacuum partners. Cauchy–Schwarz gives

$$
v_k=\sum_{ab}C_{ab}
\le \sqrt{\sum_{ab}C_{ab}\beta_b/\alpha_a}
     \sqrt{\sum_{ab}C_{ab}\alpha_a/\beta_b}
\le \sqrt{p_k q_k}/d.
$$

With $f=\sum_k\sqrt{p_k q_k}$, $1-\mu\le P_{\rm vac}\le f/d$. Also $\mu\le L\,\mathrm{TV}(p,q)\le L\sqrt{1-f^2}$ by factoring $p-q$ into the difference and sum of square roots and using Cauchy–Schwarz. For $\mu\le1$ combine the two inequalities, giving $d^2(1-\mu)^2+(\mu/L)^2\le1$. The resulting lower bound is automatic for larger means as well.

$$
\boxed{\mu\ge\frac{d^2-\sqrt{d^2-(d^2-1)/L^2}}{d^2+1/L^2}>1-1/d.}
$$

This bound requires no restriction on the number of internal states at each energy beyond finiteness. At $L=1$ the right side is $(d^2-1)/(d^2+1)$.

### How to verify a proposed pure state

Conversely, for any sharp-total pure tensor satisfying both fixed marginals, start the stations in a purification of $\sigma_B$ with the matching source energies and sufficient local dimensions. Its $RB$ marginal with the input test pair agrees with the target. For each reference index and occupied receiver eigenstate, divide the corresponding target column in $AM$ by $\sqrt{\beta_b/d}$. The columns are orthonormal by the $RB$ constraint and lie at the correct energy. They define the local encoder with a fixed blank by energy-wise unitary extension. Similarly the $RA$ constraint gives orthonormal columns in $BM$ at totals $L-E_a$, which a receiver may invert to the logical state and an energy-matched auxiliary label. This is an invariant decoder. No projection on a successful branch is needed. This construction treats the store degeneracies and blank reader register as resources.

### Exact optimum for one shared step

Put $u=1/(d^2+1)$. At each station allow $d$ states at zero and one state at energy one, denoted by an excited symbol $e$. Write $\Phi$ for a normalized maximally entangled pair. The vacuum part of the target is

$$
\sqrt u\,\big(|\Phi\rangle_{RA}|e\rangle_B+|e\rangle_A|\Phi\rangle_{RB}\big)|v\rangle_M ,
$$

where each entangled pair uses the ground multiplet. For the one-photon part, purify the maximally mixed state on the common kernel of $\langle\Phi|_{RA}$ and $\langle\Phi|_{RB}$ in the all-ground internal space $RAB$, using a different one-photon mode for each basis vector. Its squared weight is $1-2u$. The two excluded subspaces have dimensions $d$ each and zero intersection because a pure entangled pair cannot simultaneously factor with both partners. Thus $d^3-2d$ modes suffice.

The normalized kernel projector has $RA$ marginal $(I-|\Phi\rangle\langle\Phi|)/(d^2-1)$, and likewise for $RB$. Indeed it is invariant under $U\otimes\bar U\otimes\bar U$, and the two-factor action splits into the scalar line and the irreducible traceless matrices under conjugation. Equivalently, diagonal phase averaging isolates each off-diagonal matrix unit in any invariant space containing it. Permutations and two-coordinate rotations generate all off-diagonal units and traceless diagonal differences. Any nonscalar diagonal matrix first develops an off-diagonal part under a rotation. Support excludes the scalar line. This proves the marginal formula.

Since $(1-2u)/(d^2-1)=u$, the ground block in either marginal is $u I_{d^2}$, and the excited block is $u I_d/d$. Cross terms vanish by orthogonality of field number or the other station's energy. Thus both fixed marginal conditions hold. The initial shared state has weight $u$ on source ground and receiver excitation, and $1-u$ uniformly across $d$ paired source excitations and receiver ground states. The source needs $d$ excited states initially even though only one remains occupied at the output. Pad local dimensions at either end as necessary. The mean $1-2u$ attains the lower bound.

### Approaching the limit on a longer ladder

For $L\ge2$, prepare equal amplitudes on $dL$ matching pairs of labels $(k,r)$ and $(L-k,r)$ at source and receiver, $1\le k\le L$, $0\le r<d$. In the source map a logical basis index $i$ by this table. Mode zero denotes vacuum. Let $h=(i-r)\bmod d$.

| Case | Residual source label | Field mode |
|---|---|---|
| $i=r,\ k<L$ | $(k,r)$ | $0$ |
| $i=r,\ k=L$ | $(L-1,d)$ | $d+i$ |
| $i\ne r,\ k=1$ | $(0,0)$ | $r(d-1)+h$ |
| $i\ne r,\ k>1$ | $(k-1,r)$ | $h$ |

The source images are distinct within each energy. At a regular residual label $(b,r)$ there is one term per logical input, vacuum from $k=b$ or a photon from $b+1$. The bottom label has $d-1$ terms per input and the extra top label has one. For fixed receiver index the modes distinguish all different logical and residual labels, so tracing $BM$ leaves no cross terms in $RA$. These are the required marginals. The mean is $1-(L-1)/(dL)$ and tends to $1-1/d$. The prepared entanglement is $\log_2(dL)$ bits. We have not optimized the finite gap for $L>1$.
