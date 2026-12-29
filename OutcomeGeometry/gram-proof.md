# 35W · When a probability table must fit into one geometry

[Reader's version](gram.md) · [Search and predeclared test](gram-protocol.md) · [Finite checks](gram-check.md)

## A conditional theorem for a fixed energy level

At one frequency fix $n$ steps, $d$ paths. A preparation label has a matched yes/no test. For example, prepare given occupations, mix the paths, and use an inverse mixer followed by testing the original occupations. Call the probability of passing test $j$ on preparation $i$ $P_{ij}$. Require reciprocity $P_{ij}=P_{ji}$, $P_{ii}=1$ and $P_{ij}=0$ for distinct sharp occupations in the same basis. The tests of any one output basis constitute a normalized measurement. A hidden label or a lost port can invalidate these premises.

**Distance premise.** On every finite list used in the comparison, the distances $\sqrt{1-P_{ij}}$ fit in one real Euclidean space of unrestricted dimension. Equivalently,

$$
 c^{\mathsf T}P c\ge0\quad\text{for every real }c\text{ with }\sum_i c_i=0. \tag{1}
$$

This is the [classical criterion of negative type](gram-protocol.md#closest-work) for squared distances. For completeness let $H=I-\mathbf1\mathbf1^{\mathsf T}/m$ on $m$ labels. Centering a set of points with the proposed squared distances gives Gram matrix $HPH/2$. Conversely factor this positive semidefinite matrix to get the points. In particular $c^{\mathsf T}Pc=2\|\sum c_i u_i\|^2$ for these points $u_i$ and zero-sum coefficients. Coincident preparations may have zero distance. An equivalent operational condition compares any two distributions over matched tests. The sum of the two mean within-group pass probabilities must be at least twice the mean cross-group pass probability. Write $c$ as a positive multiple of the difference of two distributions. This is the [kernel mean identity](gram-protocol.md#closest-work).

Requiring $P$ itself to be a Gram matrix is sufficient. If the list contains a full basis of $L$ labels whose pass probabilities sum to one on every preparation, (1) also implies full positivity. For the uniform vector $b$ on those basis labels, $Pb=\mathbf1/L$. Write any coefficient vector as $c+tb$ with $\sum c_i=0$. Its quadratic form is $c^{\mathsf T}Pc+t^2/L$. No converse for incomplete lists is needed. In ordinary quantum theory $P_{ij}=\operatorname{tr}(\rho_i\rho_j)$ for matched pure preparations, a Gram matrix of projectors. Symmetry of an arbitrary finite table alone cannot invoke the stronger convex-state hypotheses of [Niestegge's Theorem 3](https://arxiv.org/pdf/2312.13213#page=13).

## The calculation with one populated input

Let $x$ denote input occupations and $y$ output occupations in the second basis. Use the notation of [35V](scramble-proof.md#two-preparations). A normalized amplitude $z$ specifies the divided preparation $C_z$ made with all $n$ units in one input and a controlled wave mixer. Suppose the following **one-input calibrations** hold for the complete networks, with $p_i=|z_i|^2$.

$$
 P(C_z,x)=w_x(p)=\frac{n!}{x!}p^x,\qquad
 P(C_z,y)=w_y(|Uz|^2),\qquad
 P(C_z,C_{z'})=|z'^\dagger z|^{2n}.
$$

The last expression is the all-into-one probability after reversing the preparation of $z'$. It uses a complex amplitude rule on classical waves and the one-input multinomial law. It presupposes no many-particle amplitude formula. Physical equivalence of recombining networks with the same one-input intensities remains crucial.

Compare two distributions $\alpha$ and $\beta$ on labels. The first puts mass $w_x(p)$ on each sharp input. The second fixes the powers $p$ and randomizes the phases in $z$ independently on the [finite phase grid](scramble-proof.md#finite-phases), keeping one overall phase fixed. A single populated path needs no relative phase. Let $h=\sum_x w_x(p)^2$.

1. $\alpha^{\mathsf T}P\alpha=h$ because distinct occupations of a given basis are distinguished.
2. $\alpha^{\mathsf T}P\beta=h$ by the calibrated probabilities of a divided input.
3. $\beta^{\mathsf T}P\beta=h$. For two independent draws, expand $|\sum_i p_i e^{i(\theta_i-\theta_i')}|^{2n}$. In the average only equal monomials survive. Each contributes $(n!/x!)^2p^{2x}$.

Thus $z_0=\alpha-\beta$ has $z_0^{\mathsf T}Pz_0=0$. By (1) the two centroids coincide. Algebraically, for any other zero-sum vector $a$ positivity of $(z_0+t a)^{\mathsf T}P(z_0+t a)$ for positive and negative $t$ implies $z_0^{\mathsf T}Pa=0$. Choosing differences of output labels shows that the two mean pass probabilities can differ only by a common offset. Normalization makes it zero. This proves [35V's preparation comparison](scramble-proof.md) for that experiment. A full basis is unnecessary for a single matched test if a reference sharp input with known zero difference can be subtracted.

Applying the comparison at sufficiently many power vectors gives, for every sharp input $x$ and output $y$,

$$
 T(y\mid x)=\frac{x!}{y!}\left|[z^x]\prod_j\left(\sum_iU_{ji}z_i\right)^{y_j}\right|^2.
$$

Indeed expanding the second calibrated probability and averaging cancels cross terms of different monomials. Equality with the sharp mixture fixes every coefficient by homogeneity. This is the usual squared permanent law. Neither deletion nor a tomography axiom nor literal equality of the preparations was assumed. There is also no selection of one actual outcome in this proof.

**Which part is physical?** The elementary averaging identity, interpolation and Euclidean criterion are prior mathematical tools. The new premise in this argument is (1) on *shared* families including the proposed input and output tests. Embedding individual bases or each pair separately would not do. It constrains the many-input probabilities being predicted. For a pair of ensembles with exact zero centroid separation and a single new contrast, imposing (1) just on their two-dimensional span is already equivalent to demanding the contrast agree, given its nonnegative self term. So the geometric formulation is useful for unification and independent tests across many ensembles. It gives no free derivation of the missing information in a single comparison.

## Imperfections

For any actual pair define $E=z_0^{\mathsf T}Pz_0$ and let $b_y$ be the differences in the mean pass probabilities of the output tests. With orthogonal output labels and normalization, $\sum b_y=0$ and
$$
 \sum_y b_y^2\le E,\qquad
 \left|\sum_y t_y b_y\right|\le
 \sqrt{E\sum_y(t_y-\bar t)^2}.
$$
To see the first bound, subtract the vector of output coefficients $b_y$ from $z_0$ and apply (1). The second follows by Cauchy–Schwarz. If the three within and cross expectations differ from their common ideal value by at most $\epsilon$, then $E\le4\epsilon$. If only a unit-diagonal approximation is available, use the observed output block in the quadratic form and propagate its errors instead. A missing or noisy trial must be included in the probability budgets.

The bound is useful for estimating how much calibration an inferred discrepancy would require. For the signed [35V](scramble-check.md) example a difference $2\sqrt3/81$ forces $E\ge2/6561$, about .000305. If the mismatch is inferred through just the three averages, errors of .0000763 per average could already obscure the ideal exclusion. Even when a small upper bound survives, inversion over many power settings can amplify it by the inverse of the smallest singular value. The conclusion concerns calibrated families, not arbitrary unobserved measurements.

## What fails with weaker geometry?

The [24-label example](gram-check.md) passes every ordinary triangle test and fails (1). Pairwise symmetry, correct diagonals and normalization can all hold. A different failure is to omit the physical matching condition. A detector that recognizes an extra polarization can distinguish the [hidden-label mixtures](scramble-label.csv) even in a perfectly ordinary Euclidean representation of the enlarged quantum states. Then the three mean similarities computed above no longer have to agree. Averaging too few phases can likewise make $E>0$ in the ordinary model.
