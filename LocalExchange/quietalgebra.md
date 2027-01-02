# 71C · When a meter would have to be blind

[Index](README.md) · [Prior work and test design](quietalgebra-protocol.md) · [Program](quietalgebra.py) · [Data](quietalgebra-data.csv) · [Weights](quietalgebra-weights.csv) · [Trials](quietalgebra-trials.csv) · [Replay](README.md#replay)

**A field theory that admits ambiguous gain laws can pay a steep price.** Suppose a bounded local meter respects the closed operator for the shared gain, in the precise sense below. If the [weighted moment criterion](sharpcriterion.md) fails, every such meter is blind to ordinary excitations. The only exception can be a flag for a completely zero field.

That would be a bad description of working instruments. The result is conditional. We have strengthened what it means for the apparatus to respect a local field operation. Whether weaker operational conditions give the same conclusion is open here.

![Weighted polynomial norms and the different quadrature densities of the vacuum and a single excitation](quietalgebra.png)

## The additional premise

Use [70W](onecenter.md) and the particle decomposition from [71B](onebit.md). Let S be the **minimal closed** operator obtained by closing V on the field polynomial domain. For a bounded effect B require

1. form commutation with the real linear fields in a nonempty spacelike separated open region on the polynomial domain,
2. preservation of $\operatorname{Dom}S$ by B, with $SB=BS$ there. For general bounded operators require this also for the adjoint.

The second premise would hold, for example, if B preserved the polynomial domain and commuted there with the central bracket. It does not follow by just writing a formal commutator. It constrains a closed symmetric operator that might not yet be self-adjoint.

If any weighted Hamburger problem is indeterminate, then
$$
 B=cI+dP_{\ker S},\qquad \dim\ker S\le1.
$$
In particular two states giving no weight to that kernel have identical rates. The proof uses the [Jacobi and field literature](quietalgebra-protocol.md) but needs no assumed Lorentz transformation law for the meter.

### 1. Multiplication by the scale separates high particle numbers

On the k-particle component S is $S_k\otimes I$ with $S_k$ the closure of multiplication by v on the polynomial completion $H_k$ for $v^k d\mu$. This follows by the Wick basis of 71B. Finite sums of polynomial coefficients times packet tensors are a graph core for that direct sum by truncation and the definition of the individual closures.

If $H_j$ is indeterminate, then so is $H_{j+2}$. Evaluation at i on p is bounded by a constant times $\|vp\|_j=\|p\|_{j+2}$ by entire-function evaluation on vp. Bounded nonreal evaluation is impossible in a determinate space by Riesz density of $(v-i)$ times polynomials.

For $j>0$ with indeterminacy there is also a bound $\|p\|_j\le C_j\|p\|_{j+1}$. Indeed the entire-function bound controls $|p|$ uniformly on [0,1] by a constant times $\|p\|_j$. Since $v^jd\mu$ has no zero atom, the contribution of $[0,\delta]$ is less than half the squared norm for sufficiently small fixed $\delta$. The rest is controlled by $\delta^{-1}\|p\|_{j+1}^2$. Again evaluation at i is bounded in the next space. Starting with a shift by two if necessary, **all sufficiently high** particle numbers are indeterminate.

For two indeterminate spaces with $j<k$ the inclusion on polynomials $H_k\to H_j$ is bounded even if j is zero. Control [0,1] by the compact evaluation bound in $H_k$ and the rest by the larger weight. On entire functions it still acts as identity by continuity of evaluations.

### 2. A bounded block cannot join inequivalent weights

Take any packet matrix element of a block of B mapping $H_k$ to $H_j$. Call it T. By premise 2, T intertwines the closed multiplication operators, and its adjoint intertwines in reverse. If both spaces are indeterminate, every such map acts as multiplication by the entire function $T1$. This holds on polynomials by intertwining and hence everywhere by continuous evaluation. On a single space a bounded multiplier is constant. Test it on the evaluation kernels to bound its value at every complex point by its operator norm, then apply Liouville.

For $j<k$ the reverse map $T^\ast:H_j\to H_k$ composed with the bounded inclusion back to $H_j$ is a bounded multiplier. Thus $T^\ast$ acts by a constant. A nonzero constant is impossible since $\|v^n\|_k/\|v^n\|_j$ tends to infinity for unbounded positive support. The normalized measures proportional to $v^{2n+j}d\mu$ eventually give arbitrarily little weight to any bounded interval, by comparison with mass beyond twice its endpoint. Indeterminate measures necessarily have unbounded support.

If only one space is indeterminate, orient the map from the determinate one into the indeterminate one. Evaluating its output at nonreal z gives a bounded functional annihilating $(v-z)$ times polynomials. That ideal is dense on the determinate side. The output vanishes at every such z, hence identically. This handles both orientations by adjoints. It follows that on all sufficiently high particle sectors B is block diagonal, acting as identity on the scale factor times a packet operator $b_k$.

### 3. Local fields force those blocks to be scalar

Creation from sector k to $k+1$ keeps the same polynomial coefficient in the weighted convention. Annihilation to $k-1$ multiplies it by v. Test the weak field identity between adjacent high sectors on constant polynomials. The common nonzero moment cancels, giving
$$
 b_{k+1}a^\dagger(f)=a^\dagger(f)b_k,\qquad
 b_k a(g)=a(g)b_{k+1}
$$
for remote packet smears. Their complex span is dense in the one-particle space by local cyclicity projected onto one particle. Taking linear combinations separately extends both equations to arbitrary packets. Thus $b_k$ commutes with every $a(g)a^\dagger(f)$ and hence all number-preserving bilinears. Mode occupation operators make it diagonal in the occupation basis, and moving one excitation between any two modes equates all diagonal entries. Creation ties adjacent sectors to the same scalar c.

Subtract c times identity. The remainder now acts on only finitely many low sectors. If l is the highest remaining one, test weak field commutation against a bra of particle number $l+1$. The l component of the range must be orthogonal to the annihilation images, which span $v\mathbb C[v]$ times a dense packet space there. On polynomial inputs this component belongs to $\operatorname{Dom} S_l$ by premise 2. Orthogonality to the range of the minimal multiplication operator puts it in $\ker S_l^\ast$, hence in $\ker S_l$. In the measure representation any such vector is supported at zero. For $l>0$ that is impossible. Descend, using self-adjointness of B to remove the corresponding columns as well. At zero particles the possible kernel is at most one dimensional. This proves the claim. For a general operator apply the proof to its real and imaginary parts.

## Checks and interpretation

The [finite symmetric-tensor check](quietalgebra-data.csv) finds a one-dimensional commutant at one through three particles with two or three accessible modes. Omitting a mode increases the nullity. The result is stable from $10^{-11}$ to $10^{-7}$. In the [lognormal norms](quietalgebra-weights.csv) inclusion from weight v to weight one has estimated norm about 1.01, while multiplication by v exceeds $10^{28}$ by degree 16. This illustrates one obstruction. A finite matrix does not establish a statement about closed domains.

For comparison a conventional fixed-scale oscillator has real quadrature densities $\phi(x)$ and $x^2\phi(x)$ in vacuum and a matched one-particle state, with $\phi$ standard normal. The interval [−1,1] gives .68269 and .19875. The densities follow directly from the first two oscillator wavefunctions. A classical simulator with separately prescribed amplitude distributions can copy these single-angle data. Independent quadrature and Gaussian radial sampling at two sizes agree within the registered checks, seed 71003. [Design](quietalgebra-trials.csv) uses 1,000 independent trials per arm and rejects equal probabilities above a .24 difference, allowing .02 absolute bias each including misses. Hoeffding bounds are below $4.25\times10^{-18}$ and $8.65\times10^{-19}$. Calibration must bound source impurities and mode mismatch as well as detector noise.

This working example has determinate scale and the vacuum carries no atom at zero scale. The comparison would test blindness for those preparations. It would not separately verify the domain assumption or make the one-particle preparation emerge from geometry. **The principal open gap is whether the stronger commutation with S is necessary.**
