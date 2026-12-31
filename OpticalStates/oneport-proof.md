# 43R · One common winding, a joint minimum and a basis test for linearity

[Reader guide](oneport.md) · [Literature](oneport-protocol.md) · [Verification](oneport-check.md)

## 1. A joint meter

Take a continuous unit-vector preparation $F:S^{2m-1}\subset\mathbb C^m\to\mathcal H$ with $m\ge2$, into a complex Hilbert space. These inputs are calibrated control labels. We do not postulate a nonlinear operation on unknown quantum states. The relative phases between controlled preparations are part of the physical specification. Use normalized Haar measures on the input sphere, torus and unitary group.

For coordinates $a$ of norm one, a unitary basis $U$ and independent phase angles $t$, coherently prepare
$$
 \Psi(t)=F(U\,\mathrm{diag}(e^{-it_j})a)
        =\sum_{k\in\mathbb Z^m}v_k e^{-ik\cdot t}.
$$
A Fourier register with constant initial amplitude has probabilities $p_k=\|v_k\|^2$, summing to one. These are also the intensity fractions in a classical wave realization. As in [43P](phasebill-proof.md) labels $k$ are the signs of system harmonics, opposite to physical rotor momentum changes. They are dimensionless.

Suppose first that $F(e^{-is}g)=e^{-is}F(g)$ as **vectors**. Applying a diagonal translation in $t$ to the Fourier expansion shows that every occupied $k$ has $\sum_j k_j=1$. Define
$$
 C=\sum_{j=1}^m \mathbb E_{t_{\ne j}}\mathcal D_{t_j}(\Psi)
 =\mathbb E\sum_j |K_j|,
 \qquad
 S=\sum_j\mathbb E_t\|\partial_{t_j}\Psi\|^2=\mathbb E\sum_j K_j^2 .
$$
The first cost sums the separate disk fillings of [43P §3](phasebill-proof.md) averaged over other angles. Parseval and nonnegative sums give the identities, with infinite costs allowed and weak derivatives for the second. The two physical costs can differ. Pointwise on the support,
$$
 \sum_j |k_j|-1=2\sum_j(-k_j)_+,\qquad
 \sum_j k_j^2-1=\sum_j k_j(k_j-1).
$$
Both vanish precisely on the coordinate vectors $e_i$ and are at least two elsewhere. Thus with $b(U,a)=\Pr(K\notin\{e_i\})$,
$$
 2b(U,a)\le C-1\le S-1. \tag{1}
$$
The constant is sharp using the single harmonic $(2,-1,0,\ldots)$. A linear isometry realizes the minima simultaneously. For any fixed basis or input pair, the bound is conditional on the stated common character. Without that condition an additional term is needed. For example $b\le\mathbb E(\sum_j K_j-1)^2+(S-\mathbb E\sum_j K_j)/2$ by separately bounding the probability of a wrong total and of any component outside $\{0,1\}$.

## 2. Failures and calibration

* A mean total of one with half the probability at $(0,0)$ and half at $(1,1)$ gives $C=S=1$ yet $b=1$. Orthogonal constant and product-phase components realize this example. A common winding of two allows both $(2,0)$ and $(1,1)$ at minimum absolute cost. A phase multiplying the entire vector by $e^{-i(t_1-t_2)}$ preserves rays and the one-turn constraint while changing the register.
* In one basis any output of the form $\sum_i e^{-it_i}c_i$ with orthogonal $c_i$ of total squared norm one attains the minimum. For a global nonlinear example use $F_j(g)=g_j|g_j|/\sqrt{\sum_i |g_i|^4}$. It is continuous, normalized and has the unit common character. In its own basis the probabilities are proportional to $|g_j|^4$. They need not equal $|g_j|^2$. Relabeling the outputs or applying a common unitary after $F$ cannot reveal this by the exterior-event test.
* In a finite register $k$ is only resolved modulo the grid size in each coordinate. The mode $(6,-5)$ fakes $(1,0)$ on five paths per angle. A bandwidth restriction, independent tail bound or a limiting measurement is essential for the general inference below.

## 3. How many nonlinear components pass an average test?

In this section the **unit common character can be dropped**. Define the average exterior probability $B=\mathbb E_{U,a} b(U,a)$ for independent Haar $U$ and uniform sphere input $a$. Let
$$
 \eta=\min_{L\ \mathrm{complex\ linear}}
          \int\|F(g)-Lg\|^2\,dg .
$$
For every such $F$,
$$
 \boxed{\frac{m}{m+2}\eta\le B\le\eta.} \tag{2}
$$
Consequently $B=0$ forces $F$ to be the restriction of a linear isometry. If the common character holds, (1) and (2) also give $\eta\le (1+2/m)(\mathbb E C-1)/2$. No uniform estimate on an individually chosen input follows from an average alone.

**Proof.** Use the [standard orthogonal decomposition on the complex sphere](oneport-protocol.md) into scalar harmonic bihomogeneous polynomials $\mathcal H_{p,q}$ of degrees $p$ in $g$ and $q$ in $\bar g$. These spaces are irreducible for $U(m)$. Apply it componentwise to $F$. A continuous image of the sphere spans a separable closed subspace, so a countable orthonormal basis suffices. Each torus weight projection is an average of rotations preserving each harmonic space. On $L^2$ of the sphere the sum $P$ of the weight projections for $e_1,\ldots,e_m$ is orthogonal. Indeed applying these projections to $a\mapsto F(Ua)$ gives precisely the Fourier vectors in §1 evaluated at $a$.

The integral over $a$ of the passing probability is the squared $L^2$ norm after $P$. Conjugating $P$ by all basis rotations and averaging gives a scalar on each harmonic space by Schur's lemma. The scalar is the fraction of its dimension in the passing weights. For $p-q\ne1$ it vanishes by the common circle action on monomials, regardless of the character of $F$ itself.

Put $D_q=\binom{m+q-1}{q}$ and $D_{-1}=0$. For bidegree $(q+1,q)$ the total dimension is $D_q(D_{q+1}-D_{q-1})$. To see this, take all such polynomials modulo the image of multiplication by $\|g\|^2$ on bidegree $(q,q-1)$. With the monomials orthogonal of squared norms $\alpha!\gamma!$ for exponents $(\alpha,\gamma)$, the adjoint of this injection is the complex Laplacian $\sum \partial_{g_i}\partial_{\bar g_i}$. The orthogonal complement is exactly harmonic, and the splitting preserves torus weights. Restriction to the sphere is injective on each homogeneous space.

In the full polynomial space the monomials of weight $e_i$ have exponents $(\gamma+e_i,\gamma)$, hence count $D_q$. The removed subspace contributes $D_{q-1}$. The average passing fraction is therefore
$$
 \lambda_q=\frac{m(D_q-D_{q-1})}{D_q(D_{q+1}-D_{q-1})}
           =\frac{m(q+1)}{(m+2q)D_q}.
$$
It equals one at zero, equals $2/(m+2)$ at one, and decreases since the ratio of consecutive values is $(q+2)(m+2q)/[(q+m)(m+2q+2)]$. Only $\mathcal H_{1,0}$ is complex linear. Summing squared norms with weights $1-\lambda_q$ on these sectors and weight one elsewhere proves (2), first in finite sums and then by orthogonal convergence. At zero error the equality $F(g)=Lg$ extends to every input by continuity and full support. Unit norm then implies $L^\dagger L=I$ by polarization. The lower coefficient is attained by the cubic family below.

## 4. What this predicts about observed gains

For an isometry, $\Psi(t)=\sum_i e^{-it_i}a_i LU e_i$, so the only probabilities are $|a_i|^2$ at $e_i$. The geometry tests linearity of a preparation. The coherent superposition and the squared-norm readout were assumed throughout.

Here is a conservative approximate version. For each fixed $U$, average over $a$. The mean total variation from the ideal distribution is at most
$$
 \min\left\{1,\ \left[1+\tfrac12(1+\sqrt m)\sqrt{m+1}\right]\sqrt\eta\right\}.
$$
Indeed use the minimizing linear projection $L$ in (2) and set $M=L^\dagger L$. Then $\mathrm{tr}\,M=m(1-\eta)$. The mean half $\ell^1$ difference from the possibly subnormalized Fourier weights of $Lg$ is at most $\sqrt\eta$ by Parseval, Cauchy–Schwarz and the sum of the two $L^2$ norms being at most two. Those linear weights are $|a_i|^2(U^\dagger M U)_{ii}$. The remaining mean half difference is at most $\|M-I\|_F/(2\sqrt m)$ by averaging $|a_i|^2$ and applying Cauchy–Schwarz to the diagonal. For the Hermitian $D=M-I$,
$$
 \int(g^\dagger Dg)^2dg
 =\frac{\mathrm{tr}(D^2)+(\mathrm{tr}\,D)^2}{m(m+1)}
 \le(1+\sqrt m)^2\eta.
$$
The equality follows by diagonalization and the uniform simplex second moments, the inequality by factoring $\|Lg\|^2-1$ and using $\|L\|\le\sqrt m$. This proves the estimate. It can be loose at useful experimental precision.

## 5. A sharp and observable nonlinear example

Write $x=|g_1|^2$, $g=(g_1,g_\perp)$ and take
$$
 F(g)=((4x-3)g_1,(4x-1)g_\perp).
$$
Its norm is one since $x(4x-3)^2+(1-x)(4x-1)^2=1$. It only has linear and $(2,1)$ harmonic parts. Averaging against the coordinates using the simplex moments gives the linear projection with entries $8/(m+1)-3$ on the first coordinate and $4/(m+1)-1$ on the others. Thus $\eta=8/9$ at $m=2$ and $2/3$ at $m=3$. The mean exterior probabilities are $4/9$ and $2/5$, attaining (2).

For the balanced two-port comparison take $U$ the real normalized Hadamard and $a=(1,1)/\sqrt2$. With $z_j=e^{-it_j}$ one gets $g=((z_1+z_2)/2,(z_1-z_2)/2)$. Direct substitution gives
$$
 F(g)=\tfrac12(z_1^2\bar z_2+z_2^2\bar z_1,\ z_1^2\bar z_2-z_2^2\bar z_1).
$$
The only labels are $(2,-1)$ and $(-1,2)$ at equal probabilities. This is an exact separation from linearity at that setting. Both maps have the unit common character. The experiment does not establish its physical origin, justify scalar phase choices or determine an action scale.
