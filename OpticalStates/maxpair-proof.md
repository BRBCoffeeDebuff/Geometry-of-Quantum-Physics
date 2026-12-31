# 43G · Rigidity at the upper end and its failure below

[Explanation](maxpair.md) · [Prior results and protocol](maxpair-protocol.md) · [Tests](maxpair-check.md)

[43H §§1–4](lowbands-proof.md) now supplies the product estimate used in §2 directly from the individual current laws and mutual locality. The longer-word assumption below can therefore be dropped.

## 1. Conditional statement

Take a nonsingular pair in [43F](repeatline-proof.md). Strengthen the mean-wave energy inequality by admitting unit superpositions of band-limited vacuum words through length **four** in the original two fields. Its left side still contains only the two measured mean signals. Keep the common domain, locality, translation spectrum, temperateness and unique cyclic vacuum. Normalize the pair to fields $X,Y$ with matrix $\gamma_* I$, $\gamma_*=1/(8\pi)$ as in 43F. The finite energy constant can change upon normalization. Write $\rho=b/\gamma_*$ in this basis.

**If $\rho=1$, the entire cyclic theory of these two fields is the vacuum spin current at level one**, up to unitary equivalence of the smeared fields on their vacuum polynomial domains. This statement concerns the fields and translations generated in the cyclic sector. Extra systems invisible to both fields, microscopic fermion realizations, and readout instruments are outside the conclusion. No affine closure, conformal transformations or dimension of a hidden algebra are assumed.

We will also bound the error in the first new bracket at $\rho<1$. The theorem does not assert the necessity of the extra length-four premise.

## 2. Why a third current can be tested

Use $\{A,B\}=[A,B]/i$. The two fields have the common central self bracket $2\gamma_*\int f g'$ and
$$
 \{X(f),Y(g)\}=Z(fg),\qquad
 \langle Z(f)Z(g)\rangle=\rho\gamma_* W(f,g)
$$
by [43D](mixedprobe-proof.md) and [43E §2](separated-proof.md). Here $W$ is the unit current two-point kernel there. The centered local field $Z$ is a polynomial of length two with a cutoff equal to one on the profile's support.

The proofs of 42Z, 43D and 43F apply to any family with the same structural hypotheses and a **uniform bound for products of two simultaneously rescaled fields on the vacuum**, for every fixed pair of smooth compact profiles and all scales. The following details matter when reusing those proofs.

1. A uniform product bound gives the short commutator hypothesis of [42Z](shortcomm-proof.md) for every real combination. That suffices for polarization, the contact argument and the joint moments in 43D–43F. The numerical upper bound on the covariance from a power calibration is not used in the determinant bound.
2. The original fields have the uniform bound for products of up to four simultaneous dilations. Indeed, in [43B §2](meanpower-proof.md) the compression argument for appending a letter applies to words of lengths up to three. For real band-limited letters of radii $b_1,\ldots,b_l$ written in operator order, the iterated norm bound is
   $$
    a^{l/2}\prod_{j=1}^l\left(\sqrt{\sum_{k=j}^l b_k}\ \|f_j\|_2\right),\qquad l\le4 ,
   $$
   using the transformed energy constant. A common dilation leaves each factor unchanged. The dyadic sums for compact tests converge absolutely by rapid decay.
3. Write $Z(D_r h)=\{X(D_r h),Y(D_r\chi)\}$ for fixed $\chi=1$ around the support of $h$. Every required two-letter product in $X,Y,Z$ expands into at most four original insertions. This includes $ZZ$, the step for which our proof uses four. Locality, common compact domain and temperateness are justified by the cutoff construction and partition argument in 43E §2. Work on the common compact polynomial domain, dense by local cyclicity. Norm and expectation identities extend to Schwartz distributions by continuity. No large-energy conjecture about an independent detector for $Z$ has been inserted.

In particular 43D applies to the enlarged family. Jacobi as in [43E §2](separated-proof.md) gives
$$
 \{Z(f),X(g)\}=L(fg),\qquad \{Y(f),Z(g)\}=M(fg).
$$
Both brackets depend only on the product. Their expectation therefore cannot have a nonzero derivative term (exchange the test profiles). Hence $L,M$ are centered and $Z$ is orthogonal in two-point functions to both $X,Y$. The self bracket of $Z$ is $2\rho\gamma_*\int f g'$. These statements hold on the joint domain by local separation.

## 3. Saturation closes the three brackets

Apply (1) of [43F](repeatline-proof.md) to the pair $Z,X$. The coefficient of the two-point kernel of $L$ is at most $8\pi(\rho\gamma_*)\gamma_*=\rho\gamma_*$. Likewise for $M$. But [43E §3](separated-proof.md) already fixes the cross kernels of $L,Y$ and $M,X$ to be $\rho\gamma_*W$. For every compact real $f$,
$$
 \|(L(f)-\rho Y(f))\Omega\|^2,\quad
 \|(M(f)-\rho X(f))\Omega\|^2
 \ \le\ \gamma_*\rho(1-\rho) A(f). \tag{1}
$$
For example subtracting the projection of $L(f)\Omega$ onto $Y(f)\Omega$ removes $\rho^2\gamma_* A(f)$ from its squared length. Comparison with the unscaled $Y$ instead gives the bound $\gamma_*(1-\rho) A(f)$.

At equality $\rho=1$ the differences vanish on the vacuum. By local separation they vanish on the full polynomial domain. For $(J_1,J_2,J_3)=(X,Y,Z)$ we have established
$$
 \{J_i(f),J_j(g)\}=\sum_k\epsilon_{ijk} J_k(fg)+
  \frac{\delta_{ij}}{4\pi}\int f g'\,I .
$$
This is precisely [the spin algebra of 43C](twodrives-proof.md). It supplies the previously unmeasured third direction without identifying an extra spatial direction.

To see uniqueness directly, compare all ordered moments with that explicit spin model. The vacuum and first moments agree. If moments through order $n-1$ agree, any adjacent exchange of an order-$n$ difference vanishes because the bracket reduces length. The difference is symmetric under simultaneous slot and label exchange. Translating one smeared slot, first at one end then the other, leaves only a possible constant by positive energy. Unique vacuum and centering kill it. All Gram matrices of words thus agree. The word identification extends by density to a unitary intertwining translations and the fields on the polynomial domains. The third field belongs to the original cyclic space since its compact smears are commutators. This is consistent with [known ground-state uniqueness](maxpair-protocol.md), now after deriving the brackets.

## 4. What fails away from equality

Inequality (1) can be sharp for either direction separately. Take $X=X_s$ from a spin pair and $Y=\sqrt{\rho}Y_s+\sqrt{1-\rho}Y_0$ with an independent unit-strength free current in the same normalization. Then $Z=\sqrt{\rho}Z_s$, $L=\sqrt{\rho}Y_s$ and $M=\rho X$. The first residual attains the bound, the second vanishes. Reverse axes for the opposite case. The common budget is preserved because the observation is an orthogonal projection of a joint family. Thus the formal replacement $L=\rho Y$ can fail even for $\rho$ close to one. Equation (1) bounds particular vectors. It gives no uniform accuracy statement about arbitrary long operations.

For an explicit ambiguity at sixth order take independent spin copies indexed by $j$ and
$$
 X=\sum_j\sqrt{w_j}X_j,\qquad Y=\sum_j\sqrt{w_j}Y_j,\quad
 w_j\ge0,\quad\sum_j w_j=1.
$$
Then $\rho=\sum w_j^2$, and the variance coefficient of $L$ divided by $\gamma_*$ is $\sum w_j^3$. For the single-crossing circular insertion $C$ of [43F](repeatline-proof.md), each copy can be raised once. Orthogonality of different excited subsets gives
$$
 \|C^m\Omega\|^2=(m!)^2\sum_{j_1<\cdots<j_m} w_{j_1}\cdots w_{j_m}.
$$
This is an ordinary elementary symmetric function, as in [the composite-particle reference](repeatline-protocol.md). On the ring use the first raising harmonic. In these specific free-fermion examples the same expression follows in the one-pole limit on the line by the exterior products of the crossing kernels.

Fix the two alternatives **before the numerical check**. Weights $(1/2,1/2,0)$ and $(2/3,1/6,1/6)$ both give $\rho=1/2$. Both have the same ordered fourth moments by 43F, and odd moments of the pair vanish by simultaneous sign reversal. At the third insertion the squared norms are respectively zero and $2/3$. The sixth moments differ. To produce examples arbitrarily close to one, give a new shared spin copy weight $1-\epsilon$ and scale either old list by $\epsilon$. Then $\rho=(1-\epsilon)^2+\epsilon^2/2$ is common, while the third-power sums differ by $\epsilon^3/18$. A singular initial covariance matrix does not represent two independent directions and is excluded from the normalization.
