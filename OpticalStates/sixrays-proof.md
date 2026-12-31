# Two incompatible measurements of the incoming phase

[Picture](sixrays.md) · [Prior work](sixrays-protocol.md) · [Checks](sixrays-check.md)

**Visibility convention.** For compatibility, visibility loss acts inside the target device after the trusted qubit is supplied. The earlier classical measurement has access to that qubit before the loss. If instead both devices receive the same already depolarized state, the common input attenuation multiplies both predictions. It cannot restore exact compatibility at any nonzero attenuation factor when all equatorial inputs are tested. See [the distinction in 49Z](onebound-proof.md).

## Effective effects

Use [49C's channel](phaseprice-proof.md) with any incident equatorial Bloch vector $u$ of length at most one. Let $a_i$ be the three unit directions with angles $\alpha+(-\pi/3,0,\pi/3)$. Label signs $s_i$ by $b=\sum_i s_i a_i$. The triple term of [49T](allangles-proof.md) vanishes for these axes for every input, since $\sum_i e^{-2i\theta_i}=0$. The pair sum is $(|b|^2-3)/4$, and the singles contribute $5u\cdot b/8$ before dividing by eight. Thus

$$
 P(s|u,\alpha)=
 \begin{cases}
 (5/32)(1+u\cdot n),& b=2n,\\
 1/32,& b=0 .
 \end{cases}
$$

The two alternating sign strings give zero vector. The other six directions have angles $\alpha+k\pi/3$ for $0\le k<6$, one string each. In operator form each directional effect is $5(I+n\cdot\sigma)/32$. The two scalar effects are $I/32$. There is no $Z$ term since the two basis inputs give the same probabilities by bit reversal and complex conjugation of the symmetric channel. Equivalently, calculate $\sum_j K_j^\dagger(\bigotimes_i(I+s_iM_i)/2)K_j$.

## What a classical message would imply

Any measurement before the choice followed by classical processing would make the two input measurements jointly measurable. Given the message, privately generate a pair of hypothetical outcomes using the two decoders. This defines a positive joint measurement with the required marginals. Conversely one can measure such a joint observable and save both outcomes. This equivalence allows even a central decoder. It also holds on the disk if message probabilities are positive affine functions of $u$, since each function $a+b\cdot u$ corresponds to $aI+b\cdot\sigma$ with $a\ge|b|$. For general message spaces use this identity on measurable events. An affine representation is an extra restriction beyond locality at one fixed preparation.

A positive operator contributing to two rank-one effects must have range in both lines. The two rotated hexagons have no common lines. So directional records for the two choices must be disjoint in a parent. Each has total weight $15/16$, impossible. One choice alone always has a parent, itself. Keeping only any one reader also loses this test. A uniform angle $\phi$ measured with density $(I+M_\phi)/(2\pi)$ and reported by the sign of the projection gives contrast $2/\pi>5/8$ for every angle. Independent sign randomization reduces it to $5/8$.

## Exact threshold with noise

For each of the two hexagons consider effects $r(I+v n\cdot\sigma)/6$ and one null effect $(1-r)I$, $0\le v,r\le1$. Split scalar records by an independent draw if required. Define $c=\cos(\pi/12)$. A single earlier measurement suffices exactly when
$$rv\le r-(2r-1)_+(1-c).$$

To prove necessity, sample the parent according to its probability on the maximally mixed state. Each parent effect has a normalized Bloch vector $h$ of length at most one. Let $n_j$ be the reported direction for choice $j$, or zero for null. The mean of $h\cdot(n_0+n_1)/2$ is $rv$. If just one choice is directional, the contribution is at most $1/2$. If both are, it is at most $c$ by their angular separation. Both must occur with probability at least $(2r-1)_+$. This proves the bound. The same proof with the observed mean directional rate $A$ and mean directional correlation $Q$ gives $Q-(2c-1)A\le1-c$ without a symmetric loss assumption.

For sufficiency set $t=(2r-1)_+$. Place total mass $t$ uniformly on the 12 nearest pairs of directions, with $h$ their unit bisector. For each choice put mass $r-t$ uniformly on its six directions with the other choice null and $h$ the reported unit vector. Both null receive $1-2r+t$ with $h=0$. The weighted vectors sum to zero by rotation, giving a normalized parent measurement. On each directional marginal the two neighboring bisectors contribute mean projection $c$ with transverse parts canceling. Thus equality holds. Shrinking all vectors gives any smaller visibility. At $r=0$ the conclusion is trivial.

This is a specialization of the [overlap and loss argument](sixrays-protocol.md). For $r=15/16$ the threshold is $1-(14/15)(1-c)$. Independent erasure of any reader with a coarse null on incomplete triples changes $r$ to $(15/16)\eta^3$. The necessary test still applies if one stores the incomplete records. Sufficiency at that reduced rate concerns the coarse record alone.
