# 72G · A cosine that fails when squared

[Index](README.md) · [Prior work and test design](compressedcos-protocol.md) · [Program](compressedcos.py) · [Data](compressedcos-data.csv) · [Scan](compressedcos-scan.csv) · [Certificate](compressedcos-certificate.csv) · [Oscillator](compressedcos-oscillator.csv) · [Trials](compressedcos-trials.csv) · [Replay](README.md#replay)

**One operation can pass a test that fails when it is repeated.** Picture a wave filter that gives the same response to the same fraction of the local wave scale. On a large space of waves, a distant control can be moved past this filter. Now keep only the states you can build as limits of polynomials in the field applied to the vacuum. Single matrix elements between those states are unchanged. Projecting back after the first pass removes some of the amplitude available on the second.

There is a precise consequence for the model with a shared random scale. If even the square of this particular compressed cosine satisfies a remote scale identity on vacuum preparations, **every weighted gain law has to be determined by its moments**. By [70Z](sharpcriterion.md) the whole family of sharp local fields is then unambiguous. This argument needs no independent assumption about [distant packet recovery](twopackets.md). It assumes a particular meter, including access to a normalized quadrature.

![The projected cosine loses probability. A normalized locality identity has a nonzero residual at unit strength.](compressedcos.png)

## Which operation?

Use the [70W](onecenter.md) polynomial Hilbert space $\mathcal H$ inside the [full Gaussian representation](samepowers.md) for a nonnegative representing probability $\mu$. The shared squared gain is v. A normalized real local packet has field $\sqrt v\,q$ in the positive fibers, with $q=a+a^\dagger$ of unit vacuum variance. At zero gain retain the vacuum line only. Let P project back onto $\mathcal H$. Define

$$
 \widetilde B=\cos(tq)\quad(v>0),\qquad
 \widetilde B(0)=e^{-t^2/2},\qquad B=P\widetilde B|_{\mathcal H}.
$$

The strength t is real and dimensionless. In particular this cosine **divides out** the positive scale. Both B and the one-time compression of $\widetilde B^2$ are bounded self-adjoint contractions weakly commuting with all distant field polynomials on the polynomial domain. This follows fiberwise from strong commutation at spacelike separation. Products with those distant unbounded fields on polynomial inputs have integrable squared norms by commutation, boundedness and the moment hypotheses. Testing between polynomial vectors removes the outside projections.

By contrast, the square $B^2$ has a projection between the two factors. It is the success effect of using B as a single accepted amplitude operator. For a binary reading with mean B the two effects would instead be $(I\pm B)/2$. Repeating that reading needs a separately specified state update. The locality question below concerns ordinary algebra products.

## Proposition and proof

Let T be the vacuum-to-vacuum block of $B^2$ acting on $H_0=\overline{\mathbb C[v]}^{L^2(\mu)}$. Write $H_j$ for the corresponding polynomial space with measure $v^j d\mu$. For **any fixed** $t\ne0$, the form identity
$$
 \langle vq_1,Tp\rangle_0=\langle q_1,T(vp)\rangle_0
 \qquad(p,q_1\text{ polynomials})
$$
holds if and only if every weighted Hamburger problem is determinate. This identity is necessary for [product locality](onemeter.md) since the scale V is itself a distant local field bracket. Sufficiency follows from 70Z. The representation then fills the direct integral, and the projection removes nothing.

For necessity define the nested closed spaces
$$
 L_r=\overline{v^r\mathbb C[v]}^{H_0},\quad P_r=\operatorname{proj}_{L_r},\quad
 J_r:H_{2r}\longrightarrow L_r,\quad J_r p=v^r p .
$$
Each $J_r$ is onto and isometric. In a positive fiber the cosine on the vacuum has packet coefficient $e^{-t^2/2}(-1)^r t^{2r}/\sqrt{(2r)!}$ at occupation $2r$, by the Weyl displacement formula. In that sector the field polynomial orbit has exactly the scale closure $L_r$ by [the Wick decomposition](onebit.md). For positive r this subspace vanishes on any zero atom. For $r=0$ the chosen mean works even there. Orthogonality of particle sectors in $\langle Bq_1,Bp\rangle$ therefore gives the norm-convergent sum
$$
 T=\sum_{r\ge0} b_rP_r,\qquad
 b_r=e^{-t^2}\frac{t^{4r}}{(2r)!},\qquad \sum b_r=(1+e^{-2t^2})/2.
$$

Here is the more general observation we will use again. **Nonnegative summable weights with infinitely many nonzero terms suffice for necessity.** Every such T preserves every $L_s$ by nesting. If any weighted problem is indeterminate, [71C](quietalgebra.md) gives indeterminacy at all sufficiently high indices. Choose m with this property from $2m$ onward. Set $j=2m$ and $S=J_m^*T J_m$. Testing with $v^m$ times polynomials transfers the form identity to $H_j$. Also S preserves the ranges of multiplication by v and $v^2$ from $H_{j+2}$ and $H_{j+4}$.

As in [72F, step 1](twopackets.md), write
$$
 S(vp)=vRp,\qquad S(v^2p)=v^2w_p
$$
with R bounded on $H_{j+2}$ and $w_p\in H_{j+4}$. Then
$$
 \langle q_1,w_p\rangle_{j+2}=\langle q_1,S(v^2p)\rangle_j
 =\langle vq_1,S(vp)\rangle_j=\langle q_1,Rp\rangle_{j+2}.
$$
The bounded inclusions from higher weights preserve entire functions by polynomial approximation. Thus $w_p=Rp$ as functions and $R(vp)(z)=z(Rp)(z)$. R multiplies by the entire function $R1$, bounded everywhere by $\|R\|$ by testing its adjoint on point evaluation kernels. Liouville makes it constant. Consequently T acts as a scalar on $L_{m+1}$.

But $L_s\ominus L_{s+1}$ is nonzero for every $s\ge m+1$ by bounded evaluation at zero in $H_{2s}$. On this difference space T has eigenvalue $\sum_{r\le s} b_r$. Infinitely many increments contradict the scalar conclusion. This proves necessity. At $t=0$ the identity filter gives no such test.

## A certified failure

Use log gain of mean −2 and variance four, so $m_j=\mathbb E v^j=e^{2(j^2-j)}$. Normalized monomials $u_j$ have Gram entries $e^{-2(i-j)^2}$. Compare
$$
 \Delta=\frac{\langle 1,Tv^2\rangle-\langle v,Tv\rangle}{m_2}
 =e^8\langle u_0,T u_2\rangle-\langle u_1,T u_1\rangle.
$$
Terms zero and one cancel individually. Term two gives $b_2$ times the squared distance from $u_1$ to $L_2$. By translation of the Gram indices and the [72C determinant](largerscale.md) that distance squared is $\prod_{k\ge1}(1-e^{-4k})\ge1-e^{-4}/(1-e^{-4})$. To bound all later terms use the off-diagonal row sum $\rho\le 2e^{-2}/(1-e^{-6})$. For $r>j$ the norm of $P_r u_j$ is at most
$$
 U(r-j),\qquad U(l)=\frac{e^{-2l^2}}{\sqrt{(1-\rho)(1-e^{-4(2l+1)})}}.
$$
Indeed the Gram inverse has norm at most $1/(1-\rho)$ and the squared overlaps have a geometric upper sum. Since the weights sum to at most one, the remaining error is bounded by $e^8U(3)+U(2)^2$. At unit strength this proves $\Delta>.01498$. The computed value is .01504242. A positive finite support fills all these spaces and gives zero. This is a failure of a proposed locality axiom for a restricted representation. It does not provide a signalling protocol.

## What a laboratory could compare

On a finite register encode the first 41 normalized monomials by a Cholesky factor of their Gram matrix. Initialize the first column and a 60-level oscillator vacuum. Apply a cosine amplitude filter by interfering opposite displacements. Count acceptance once with the full output and once requiring the projection onto columns r through 40 at each occupation $2r$ up through 24. Keep every rejection and loss. Ordinary quantum projection predicts .567668 versus .371310. A coherent wave gives the same squared amplitudes as intensity fractions. A count model requires the separate probability rule. The identity involving an off-diagonal matrix element would additionally need coherent superposition preparations and a calibrated subtraction.

The program checks linear solves against orthogonal projection, increases degree and packet cutoffs separately, and tests oscillator matrix exponentials up through dimension 60. Refined discrepancies are below $10^{-9}$. At 10,000 independent simulated trials per arm the fractions are .561 and .3686 (seed 72007). For the single predeclared comparison reject equal rates above a difference of .08. With independently certified absolute bias at most .01 per arm, Hoeffding bounds the false alarm by $e^{-36}$ and the miss at the stated alternative by $e^{-92.8}$. Calibrate both subspaces, displacement phase and loss independently. The finite experiment tests a projection deliberately inserted in an apparatus. It cannot establish a locality law for an infinite field.

**Decision.** A single squared meter replaces a family of recovery hypotheses if we specify its action on the enlarged space. This is simpler mathematically. The gain normalization is an added detector assumption. A fluctuating but determinate gain still passes, and neither a unit of action nor a rule producing one permanent record has been derived.
