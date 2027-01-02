# Path calibration selects the fundamental representation up to conjugation

[Reader](pathmark.md) · [Checks](pathmark-check.md) · [Literature and protocol](pathmark-protocol.md)

## Operational hypotheses

Let $m\ge3$. Use any strongly continuous unitary representation of the universal cover of $U(m)$, the phase generators with convention $e^{isQ_i}$ and the [summed surface cost](zerocost-proof.md). For a source state $\rho$ define
$$C(g)=\sum_i\mathrm{tr}\left(U(g)\rho U(g)^*|Q_i|\right),\qquad B=\sup_g C(g).$$
Admit arbitrary multiplicities, mixed states and signed, possibly continuous central spectrum. No prescribed eigenvalue, blank mode, spectral gap or pre-existing particle number is needed.

A fixed POVM reports $i$ with certainty for **every** lifted permutation with arbitrary diagonal rephasing sending the first basis direction to the $i$th. The other directions may be permuted arbitrarily. The same apparatus is read for general coherent mixers. There is no setting-dependent side message to the receiver. This is stronger than testing one calibrated phase per path. We assume the Hilbert probability rule for that POVM.

**Theorem.** The minimum of $B$ is one. At equality, on the generated subspace the source uses only a fundamental wave and its conjugate with spectator multiplicities, initially along the first direction. Both signs may be coherently present. The reported probability after any lifted mixer with base matrix $V$ is $|V_{i1}|^2$. A simultaneous order measurement would find exactly one nonzero coordinate, of magnitude one.

## 1. Separate the possible hiding place

Purify the source and let the new ancillary space transform trivially. All costs and probabilities are unchanged. Write $v$ for the purified vector, $M_i$ for the effects extended by identity. The closed span $L_i$ of the calibrated vectors for label $i$ is a space on which $M_i$ is identity and every other effect is zero, by positivity and perfect identification. Thus the $L_i$ are mutually orthogonal. They are invariant under all diagonal turns and mapped into each other by permutations. This includes determinant-one representatives of every permutation.

Write $S=\sum_i Q_i$ and $R_i=Q_i-S/m$. The $R_i$ are the traceless diagonal generators with sum zero. [Relative closure](emptyarm-proof.md) makes all differences $Q_i-Q_j$ integral. The common unitary $Z=\exp(2\pi i R_i)$ is the action of a central element of $SU(m)$, of order dividing $m$. Indeed subtracting the mean rotation from a turn of one path yields the scalar matrix $e^{-2\pi i/m}I$ in $SU(m)$. Consequently the projection $P$ onto $Z=1$ commutes with every rotation and preserves each $L_i$. The cost splits into the weighted sum on normalized $Pv$ and $(I-P)v$ when present. The same is true at every orientation.

On the second subspace the joint orders cannot all be equal. The largest and smallest therefore differ by an integer at least one, so the sum of their absolute values is at least one. If the full sum of absolute values is exactly one, the range is one and all coordinates other than the chosen extreme pair must be zero. Since $m\ge3$, the orders then are integral, with only a single $+1$ or $-1$.

## 2. Rule out cheaper messages in the first subspace

On $P$ the $R_i$ are all integers. Let $u=Pv/\|Pv\|$. Its $m$ relabeled copies are orthogonal. Let $P_0$ project onto the simultaneous relative weight zero, and $P_{\rm inv}$ onto the vectors fixed by $SU(m)$. The projection $P_0$ is an average of diagonal relative rotations, so the projected copies are still mutually orthogonal and have the same norm. Their invariant components are identical since the representatives can be chosen in $SU(m)$. Projecting their sum onto the invariant subspace gives
$$p=\|P_{\rm inv}u\|^2\le \|P_0u\|^2/m\le1/m.$$

In any nontrivial irreducible representation of $SU(m)$ the fraction of zero-weight vectors is at most $1/(m+1)$. Here is a short dimension argument. Map a zero-weight vector through all $m-1$ simple raising operators into the corresponding simple-root weight spaces. The combined map is injective. A vector killed by all of them would be highest weight zero, hence invariant. Equivalently the adjoint lowering operators then also annihilate it by the commutators on weight zero. Each of the $m(m-1)$ root spaces **in the representation**, meaning the weight spaces indexed by $e_i-e_j$, has the same dimension $r$ by permutation symmetry. If the zero multiplicity is $z$ we have $z\le(m-1)r$, so the dimension is at least $z+m(m-1)r\ge(m+1)z$. Types without a zero weight need no estimate.

In the nontrivial part, Haar mixing therefore places probability at least $m/(m+1)$ on nonzero relative weights. Each such integer vector sums to zero and has a positive and a negative coordinate. Whatever common offset is added, its largest and smallest differ by at least two. The Haar mean cost on $u$ consequently satisfies
$$\overline C_u\ge 2(1-p)\frac m{m+1}\ge\frac{2(m-1)}{m+1}.$$
For $m>3$ this already exceeds one.

For $m=3$, equality of the mean with one requires $p=1/3$ and hence $P_0u=u$. The common order on the invariant component must vanish since all terms omitted in the bound are nonnegative and its cost is $|S|$. The same holds on the entire vector. To see this, apply the orthogonal-copy inequality to each central spectral restriction of $u$ using the unnormalized version $m\|P_{\rm inv}u\|^2\le\|P_0u\|^2$. The two complementary inequalities for $S=0$ and $S\ne0$ must both saturate, since the sum saturates. Thus the $S\ne0$ part vanishes. At identity the cost on $u$ is now zero. Moreover equality of the Haar bound rules out all weights costing strictly more than two on the orbit, since their nonnegative excess would have positive average by continuity of bounded spectral projections. Hence the cost is continuous on the orbit, by truncating its operator at two. Its mean one and its zero at identity imply a value **above one** elsewhere. Since the other subspace costs at least one at every setting, no positive weight on $P$ is compatible with $B\le1$.

## 3. Identify the wave and the actual detector

At equality the second subspace must cost exactly one for every mixer. On the cyclic subspace the only allowed joint weights are therefore $\pm e_i$. Indeed the complementary projection annihilates each rotated input. The representation descends to $U(m)$ by integral turns. The only possible dominant highest weights are $e_1$ and $-e_m$, giving the fundamental and conjugate representations with arbitrary multiplicities by ordinary highest-weight classification. Thus inputs have components in these two copies of the path space tensored with spectators.

Diagonal phase averages isolate each signed coordinate of $v$ in $L_1$. Suppose a nonzero such component occupied $j\ne1$. A permutation fixing $j$ and moving path one exists since $m\ge3$. It leaves the component on the same ray but sends it into an orthogonal label space. This is impossible. Hence $v=e_1\otimes a\ \oplus\ \bar e_1\otimes b$ with $\|a\|^2+\|b\|^2=1$. The two corresponding signed components along path $i$ belong to $L_i$ by calibration and permutation. After a general mixer the component in $L_i$ is
$$V_{i1}e_i\otimes a\ \oplus\ \overline{V_{i1}}\,\bar e_i\otimes b.$$
These components exhaust the output. The POVM therefore predicts $|V_{i1}|^2$ by its given probability law. Conversely the fundamental wave with coordinate readout has cost one at every orientation and meets the requirement. The ordinary derivation starts with this wave and immediately squares the output coordinate. The longer argument earns the choice of representation under added optimization and calibration premises.

## 4. What still fails

The price does not distinguish the two signs. Neither is there a gap for **absolute point probabilities**. Twist the fundamental by a lifted determinant power $f$ with $0<f\ll1$. All path readings persist, the cost is $1+mf$, and each other coordinate has value $f$. No trial then has precisely one nonzero coordinate. A finite excess budget alone cannot certify an exact action unit.
