# 40X · A sharp two-direction limit including enhanced symmetries

[Reader](chargeplane.md) · [Prior work](chargeplane-protocol.md) · [Controls](chargeplane-check.md)

## Class and observable

Fix the unitary lattice vertex operator algebra $V_L$ of an even positive definite rank-two lattice $L$. The neutral Heisenberg currents form a real Euclidean plane $H$ of normalized Hermitian generators at conformal weight one. Write $v_j$ for the orthonormal states of two chosen directions, the same at input and output. We require a vacuum-fixing unitary automorphism $U$ of the whole algebra. This extra assumption is stronger than a passive operation specified solely on these two states. No extension of [40T](lightline-proof.md) to an arbitrary charged net is being presumed.

Define the real matrix $M_{ij}=\langle v_i,Uv_j\rangle$. The orthogonal projection to $H$ can lose norm. Let $R_\theta$ have first column $(\cos\theta,\sin\theta)$ and second $(-\sin\theta,\cos\theta)$. Prepare $\sum_j v_j\otimes |j\rangle/\sqrt2$ with a neutral external reference and project the output on the same expression with $v_j$ replaced by $R_\theta v_j$. The unconditional probability is
$$
 F_\theta=\left|\tfrac12\operatorname{Tr}(R_\theta^t M)\right|^2 .
$$
This is ordinary pure-state fidelity, with no normalization after projection. A common phase of the physical implementer cancels. The two axes and their relative phase are calibrated and held fixed. Passive changes of common orthonormal frame conjugate the problem and at most reverse the sense of rotation. An independent rotation of the output frame changes the question.

**Claim.** In this class $M$ belongs to the convex hull of the lattice isometries $O(L)$. Consequently
$$
 F_\theta\le \max_{\alpha\in\{0,\pi/3,\pi/2,2\pi/3\}}\cos^2(\theta-\alpha).
$$
The latter bound is sharp over lattices. At $30^\circ$ it equals $3/4$. For $\cos^2\theta=.7$ in the first quadrant it equals $(\sqrt{.7}/2+\sqrt{.3}\sqrt3/2)^2= .79686269\ldots$. At $45^\circ$ it is $(2+\sqrt3)/4$.

## Why the two columns share the same weights

If $U H=H$, the joint zero-mode spectrum of the two currents in the vacuum lattice algebra is precisely $L$. Conjugating those commuting observables transports the spectrum. The orthogonal action must preserve $L$ in both directions. This is [Dong and Nagatomo, Lemma 2.3 and Remark 2.4](chargeplane-protocol.md). In particular it holds automatically without length-squared-two lattice vectors.

In general the weight-one Lie algebra consists of the two Cartan directions and one complex root vector per $\alpha\in L$ of squared length two. The bracket is the zero-mode action. Use its compact real form, or Hermitian generators with bracket divided by $i$. The physical unitary automorphism preserves this form since adjoints of the fields transform along with the fields. The invariant inner product is the current two-point metric. The center is orthogonal to the derived algebra.

Conjugacy of maximal tori in a compact connected group allows composition with a compact inner action so that $H$ is preserved. These inner actions lift to the full algebra by exponentiating the weight-one zero modes. They act on each finite weight space by unitary matrices and preserve the field products by the derivation identity. This is the unitary version of the weight-one reduction in the [proof of Dong and Nagatomo's Theorem 2.1](chargeplane-protocol.md). Thus $M$ is an inner-action compression times a lattice isometry. It suffices to treat the former.

All roots have the same length. Their pairwise inner products for nonparallel roots are zero or $\pm1$ by integrality and strict Cauchy–Schwarz. Reflection in a root is $x\mapsto x-(x,\alpha)\alpha$, preserving $L$. Consequently the only possibilities are no roots, one perpendicular pair of axes with roots on one or both, or the six roots of $A_2$. Indeed any nonorthogonal pair at angle 60° or 120° generates the hexagon by reflection, and no further direction has an allowed angle to every root.

* In a simple $A_1$ factor the adjoint action is a three-dimensional rotation. Its compression to its Cartan axis is a scalar in $[-1,1]$, a convex mixture of the two signs. The center stays fixed. For two factors use the product of the two mixing weights. These signs are root reflections.
* In $A_2$ identify Cartan vectors with traceless real diagonal three-by-three matrices, with the trace metric up to common normalization. A compact inner action is conjugation by $V\in SU(3)$. Its diagonal on input $x$ is $Dx$ for $D_{ij}=|V_{ij}|^2$. Both row and column sums are one. **One and the same** doubly stochastic matrix acts on all $x$. By the Birkhoff theorem it is a convex mixture of permutations. To see this directly, each subset of rows meets at least as many columns in the positive support by the row and column sums. Hall's theorem supplies a permutation in the support. Subtract the smallest entry on it times that permutation and repeat with the common remaining row sum. At least one positive entry disappears each time. The resulting permutations on the traceless plane are the root reflection group, contained in $O(L)$.

This proves the convex-hull assertion without extending a single-vector orbit bound to multiple vectors by assumption. It gives a necessary condition only. We do not claim that every convex mixture is the projection of a symmetry.

## Angles and equality

Absolute linear functionals on a convex hull attain their maximum on the original finite set. A reflection has zero trace after left multiplication by any proper rotation. For a proper lattice rotation through $\alpha$, its trace $2\cos\alpha$ is an integer because it acts by an integral matrix in a lattice basis. This gives the angles displayed above modulo $\pi$, with the absolute value removing a sign. Square and hexagonal lattices together attain them. Take for example Gram matrices $4I$ and $\left(\begin{smallmatrix}4&-2\\-2&4\end{smallmatrix}\right)$, so even all pairings are even and the lattice group algebra can use trivial commutator cocycle. Their geometric rotations lift by rotating all oscillators and permuting the charge basis. At $30^\circ$ even the identity saturates the bound. Mixtures of devices, sampled independently of input and reference, obey the same probability bound by averaging.

The theorem constrains rotations of neutral current directions in the specified algebra. Compactification of a scalar alone need not supply precisely this lattice algebra. A translating device with a time scale, a charge reservoir, a general scattering operation or a different pair of input states requires its own analysis.
