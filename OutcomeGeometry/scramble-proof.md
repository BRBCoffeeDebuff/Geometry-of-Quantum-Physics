# 35V · A phase comparison for the missing joint law

[Short account](scramble.md) · [References and preselected comparison](scramble-protocol.md) · [Measurement and controls](scramble-check.md)

## Two preparations

Keep a fixed total $n$ in one frequency and $d$ input paths. The output record $y$ lists whole energy steps, $\sum y_i=n$. Write $x!=\prod_i x_i!$, $p^x=\prod_i p_i^{x_i}$, with $0^0=1$. Let
$$
 w_x(p)=\frac{n!}{x!}p^x,\qquad p_i\ge0,\quad\sum_i p_i=1.
$$
Use the calibrated complex amplitude matrix $U$ of a lossless linear mixer. The one-input assumption from [35U](reverse-proof.md#physical-inputs-and-their-price) applies to **the complete device**, even when waves recombine. This requires equivalence of networks with the same one-input powers and control of every relative phase. A proof for a tree without recombination would not suffice.

* **Divided pulse.** Use one populated source of $n$ units. Divide into amplitudes $z_i=\sqrt{p_i}\exp(i\theta_i)$ and mix through $U$. The one-input law gives $w_y(|Uz|^2)$ at each phase. The squared modulus here is entrywise. Randomize relative phases and forget their settings for the output law.
* **Sharp mixture.** First draw $x$ with probabilities $w_x(p)$. Prepare those occupations in matched modes and send them through the same $U$. Write the unknown sharp transition table as $T(y\mid x)$.

**Additional physical premise.** For this measurement the two preparations have identical output probabilities,
$$
 \sum_x T(y\mid x)w_x(p)=g_y(p),\qquad
 g_y(p)=\mathbb E_\theta w_y(|Uz|^2). \tag{1}
$$
It suffices to assume (1) at the specified settings and outputs. Forgetting a phase in a computer log need not erase physical information elsewhere. Agreement of the intermediate occupation histograms does not give (1). In ordinary quantum theory phase averaging kills all off-diagonal entries in the occupation basis at this fixed total, proving (1) for every subsequent measurement on the modes. That justification already uses a state and mixture rule. We use (1) directly and count it as a new assumption.

## What it buys

The classical polynomial $\prod_j(\sum_i U_{ji} z_i)^{y_j}$ has coefficient $c_{yx}$ at $z^x$. Products of two different monomials disappear in the average of its squared modulus, since their phase exponents differ in at least one relative phase. Thus

$$
 g_y(p)=\frac{n!}{y!}\sum_{|x|=n}|c_{yx}|^2p^x.
$$

The degree $n$ monomials are linearly independent on the simplex in the homogeneous representation. Extend by scaling to the positive orthant, where a polynomial that vanishes everywhere has zero coefficients. Therefore (1) at all $p$ forces
$$
 \boxed{T(y\mid x)=\frac{x!}{y!}|c_{yx}|^2
 =\frac{|\operatorname{per} U[y,x]|^2}{x!\,y!}.}
$$
The repeated-row, repeated-column matrix has $y_j$ copies of row $j$ and $x_i$ copies of column $i$. Each monomial assignment is counted $x!$ times in the permanent, the sum over permutations with all signs positive. This is the standard bosonic probability. No transpose reciprocity or deletion hypothesis is needed in this version. Normalization follows from summing (1) over $y$ and the coefficient identity, or from the ordinary quantum solution. [Related optical tomography](scramble-protocol.md#prior-results) already uses the underlying mixture and amplitude techniques.

As a check at two units, first divide equally into two paths, apply a uniform random relative angle and mix at balance again. At each angle the single-step output fractions are $(1\pm\cos\theta)/2$, so the split probability averages to $\mathbb E[\sin^2\theta/2]=1/4$. The sharp mixture uses $20,11,02$ with weights $1/4,1/2,1/4$. The two extreme inputs each split half the time, already supplying $1/4$. Thus the middle input cannot split at all. This argument for the known Hong–Ou–Mandel result avoids assuming symmetry of the reversed probability. With one hidden distinguishing label on input $11$ alone the sharp split probability rises to $1/2$, giving $1/2$ for the whole mixture. All intermediate occupation weights still agree.

### Finite phases

With $l$ occupied paths fix one overall phase. For each other angle use the $n+1$ evenly spaced roots of unity, independently. Every phase exponent has magnitude at most $n$, so this finite grid gives precisely the same probabilities as continuous averaging. For two occupied paths $n+1$ is minimal for a positive rule annihilating **all** harmonics 1 through $n$. Indeed the moment matrix of $1,z,\ldots,z^n$ on the unit circle must be the identity, with rank at most the number of nodes. Special observables or symmetries can need fewer. Larger designs are related to [projective toric designs](scramble-protocol.md#prior-results). The number of power vectors and number of phase settings are different costs.

### Finite power settings without the earlier checks

Let $L=\binom{n+d-1}{d-1}$, the number of occupations. For $n>0$, evaluating at the $L$ points $p=x/n$ suffices to solve (1). To check interpolation, use the cardinal polynomials $\prod_i\binom{np_i}{x_i}$, with generalized binomial polynomials. They are one at their own point and zero at the rest. They have degree at most $n$ and can be made homogeneous on the simplex using powers of $\sum p_i=1$. The $L$ weight vectors therefore span. A general unknown linear map on this input space cannot be recovered from fewer inputs. For stochastic tables, a missing input direction permits a small perturbation of a strictly positive table with zero output sum. Known columns, positivity at a special boundary or further measurements can reduce that cost. Vacuum has only one possible record.

## With the earlier checks, one dark input is enough

Use the [35U setting](reverse-proof.md#how-many-joint-constraints-are-missing) at a fixed top level. Assume smaller tables calibrated, single-input laws, deletion in both directions and full reciprocity. Differences between two remaining tables have the form $H=W C W^{\mathsf T}$ where columns of $W$ are an orthonormal basis for the $r$-dimensional space of vectors that vanish on the extreme occupations and under deletion. $C$ can be required symmetric for a symmetric table. Each new power setting constrains $C W^{\mathsf T}w(p)$ through the full output histogram.

**Exactly $r$ distinct power settings suffice in the remaining linear problem**, all with a fixed path, say $d$, dark. For $v$ in this space suppose $v^{\mathsf T}w(p)=0$ everywhere on $p_d=0$. Then $v_x=0$ when $x_d=0$ by polynomial independence and positivity of the combinatorial factors. Recall the unweighted polynomial $P(z)=\sum v_x z^x$. Deletion means it is invariant under a common shift. It vanishes at $z_d=0$, hence at every $z$ by shifting by $-z_d$. This proves the span of the projected vectors. The interpolation grid on that face suffices to choose $r$ of them.

If fewer than $r$ vectors are used, take a nonzero $u$ perpendicular to their projections. The change $Wuu^{\mathsf T}W^{\mathsf T}$ survives every tested power vector and respects the linear constraints even with symmetry. This proves the lower bound within the linear problem, realized with small changes at strictly positive feasible tables. A table with zero entries or other imposed symmetries can need less. The numerical rank test uses an artificial matrix shift only to test the inversion. It need not be a physical transition matrix.

For $d\ge3,n\ge2$, $r=\binom{n+d-2}{d-2}-d$. For three ports this is $n-2$, so just one extra power division suffices at level three, and two at level four. The inference is conditional on all the lower levels. It does not give an economical tomography algorithm at arbitrary size.

## Which division exposes the three-port failure?

For the [three-unit example](reverse-proof.md#two-explicit-failures-even-with-full-reciprocity) let $v$ be the signed permutation vector of $210$ used there. The rival changes the sharp table by $2vv^{\mathsf T}/81$. The signed output score is $v_y$. For $p=(a,b,c)$ the change in mean is
$$
 \Delta(p)=\frac{2}{81}\|v\|^2 v^{\mathsf T}w(p)
 =\frac49(a-b)(a-c)(b-c).
$$
Any equal pair loses the entire contrast. Order the fractions as $a\ge b\ge c$ and permute as necessary. If $c>0$ and some fractions differ, subtract the smallest and renormalize the sum. All differences are multiplied by $1/(1-3c)$, so a nonzero maximum must lie on the edge. There the product is $a(1-a)(2a-1)$, $1/2\le a\le1$. Its derivative is $-6a^2+6a-1$. The maximizing vector and contrast are
$$
 (a,b,c)=\left(\frac{3+\sqrt3}{6},\frac{3-\sqrt3}{6},0\right),
 \qquad \Delta_{\max}=\frac{2\sqrt3}{81}=.04276669\ldots
$$
up to permutations and overall sign. Because only one direction is missing here, agreement of **this one score** at any power vector with distinct entries suffices under the earlier linear constraints. It cannot single-handedly verify those constraints or exclude hidden degrees of freedom.
