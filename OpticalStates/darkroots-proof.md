# The product zeros are determined by one cubic

[Reader](darkroots.md) · [Literature](darkroots-protocol.md) · [Tests](darkroots-check.md)

## All projective analyzers, any source phase

Use the specific three Kraus operators in [49C](phaseprice-proof.md) at an equatorial input phase $t$. Write the normalized bra of each selected outcome as $(a_i,b_i)$ in the computational basis. Form

$$
\prod_{i=1}^3(a_i+e^{it} b_i z)=B_0+B_1 z+B_2 z^2+B_3 z^3 .
$$

Each coefficient, after removing the source phase, is the overlap with the corresponding **unnormalized** sum of bit strings of that weight. The three Kraus vectors are added incoherently. Accounting for the binomial normalizations of the Dicke vectors gives the joint probability

$$
p=\big(|2B_0+B_1|^2+3|B_1+B_2|^2+|B_2+2B_3|^2\big)/32.
$$

The middle and last amplitudes each have an irrelevant overall phase omitted. Every term is nonnegative, so a zero requires coefficients proportional to $(1,-2,2,-1)$. The polynomial cannot vanish identically because each factor is nonzero. Thus $B_0 B_3\ne0$ at a zero, and

$$
\prod_i(a_i+e^{it}b_i z)=B_0(1-z)(1-z+z^2).
$$

All three roots have unit modulus. Hence $|a_i|=|b_i|=1/\sqrt2$ for every site, excluding tilted and polar projectors. Absorb each irrelevant bra phase, then express the outcome as a **minus** projector at angle $u_i$ so that $b_i/a_i=-e^{-iu_i}$. Its root is $e^{i(u_i-t)}$. Consequently the three relative angles must be a permutation of $0,\pi/3,-\pi/3$ modulo $2\pi$, and these suffice. An equatorial plus at $\phi$ is a minus at $\phi+\pi$. This gives six zero triples per fixed sign string, 48 labeled configurations and outcomes per source phase. No smaller subset event can vanish, since the last omitted analyzer could be set to a pole.

This is the [standard spinor polynomial construction](darkroots-protocol.md) applied to the unique kernel direction in the symmetric sector of a rank-three mixed output. The detector bra phases and projective antipodes do not introduce additional independent zeros. For source phase zero, [49N](threeregions-proof.md) already covers a neighborhood of every zero on the equator with a common law. It does not cover the angular gaps.

## The difficulty with extrapolation

At the triple $(\pi/3,-\pi/3,0)$ take three minus events. For each of the first two analyzer vectors replace $e(u)$ by $e(u)+h_i e'(u)$ in the affine effect $(I-e_x X-e_y Y)/2$. The extrapolated probability is exactly $h_1 h_2/64$. Multiaffinity leaves only constant, individual and mixed terms. The first three vanish at the minimum and the last coefficient is [49F's mixed derivative](localdial-proof.md). Opposite displacements $h,-h$ thus produce a **negative** number for every nonzero $h$.

The physical vectors with the same bearings lie on the circle. Normalization gives angle changes $\pm\arctan h$ and the actual rate is $(\sqrt3\sin(\arctan h)+1-\cos(\arctan h))^2/128$ by [49J](darkturn-proof.md). The formal effect has eigenvalue $(1-\sqrt{1+h^2})/2<0$. A polygon containing the circle and touching the first two axes along tangent edges with these points in their interiors would interpolate them from its vertices. It cannot have all nonnegative extrapolated probabilities, even if the third axis is interpolated as well. This failure concerns the artificial table, not an experiment on the unit circle.

## Counterexample and scope

Keeping only the central isometry from [49B](thirdreader.md) eliminates the first and last amplitude constraints. The directions $0,\pm2\pi/3$ then have $B_1=B_2=0$ and are dark. The specified three-Kraus channel gives $1/32$ there. Thus the cubic depends on the physical channel, and the geometric phase operation alone does not determine the forbidden records.
