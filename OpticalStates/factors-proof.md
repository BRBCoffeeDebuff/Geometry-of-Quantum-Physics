# 36P · Finite coefficient matching and an infinite obstruction

[Reader's picture](factors.md) · [Protocol and references](factors-protocol.md) · [Checks](factors-check.md)

## One unknown per circuit

Use the quiet-scan hypotheses 1 and 2 in [36M](silent-proof.md#premises-and-claim) with a restricted product rule. There is **one** arbitrary input on $D$ modes and any number of independent coherent inputs, including vacuum. Product composition of two arbitrary unknown inputs is reserved for a separate question. Passive unitary matrices, translations in calibrated complex amplitudes, and measurement of all threshold bits are allowed. Full joint probabilities, including events never selected in the analysis, must be nonnegative and normalized. Mixtures of allowed references are harmless. Under the hypotheses of [36O](attenuate-proof.md) the marginal rule can also be obtained from attenuation.

Use the multi-index and coefficient convention of [36L, Eq. 3](screen-proof.md#statement). With $|z|^2=\sum_j|z_j|^2$ write
$$
Q(z)=e^{-|z|^2}\sum_{\alpha,\beta}H_{\alpha\beta}
\frac{\bar z^\alpha z^\beta}{\sqrt{\alpha!\beta!}}.
$$
For the first result assume this is a polynomial after the Gaussian is removed, with $|\alpha|,|\beta|\le N$ separately. Here $N$ is a degree bound, unrelated to any continuous action. Reality forces hermiticity. The integral rule gives trace one by angular and radial integration. Positivity of $H$ has yet to be shown.

## Exact tests on a finite subspace

Associate a column $\psi$ to $P(z)=\sum_\alpha\bar\psi_\alpha z^\alpha/\sqrt{\alpha!}$. With a reference at amplitude one, an arbitrary product of $L$ affine forms can be tested. Homogenize each with the reference variable, scale each row by the same $\lambda>0$ to obtain a contraction and pad with vacuum to a unitary. The weak tap inequality of [36M](silent-proof.md#a-weak-tap-gives-the-local-inequality) tests one mark in each of these rows and quiet in all remaining rows. By [36L, Eq. 4](screen-proof.md#first-suppose-the-kernel-is-entire) with zero extra sources the result is
$$
e^{-1}\lambda^{2L}\psi^\dagger H\psi \ \ge 0.
$$
Only the coefficients of degree through $N$ enter. All functions here are smooth, so integrated signs give pointwise signs. This coefficient computation does not require a positive input table.

Take any target with constant $a\ne0$. Divide by $a$ and start with product 1. At step $k=1,\ldots,N$, write the degree-$k$ part of the remaining difference as $\sum_j \ell_j^k$ for homogeneous linear forms $\ell_j$. Powers span by polarization, and complex scalars have $k$th roots. A basis needs at most $\binom{D+k-1}{k}$ powers. Multiply the current product by $\prod_j(1+\ell_j^k)$. It changes no lower coefficient, adds exactly the desired difference at degree $k$ and splits into affine factors over the complex numbers. Restore the constant. At most $\sum_{k=1}^N k\binom{D+k-1}k$ rows suffice apart from an overall constant. For a zero constant add $\epsilon$, infer the quadratic inequality and take $\epsilon\to0$ **after** dividing by the known positive test scale. No uniform success probability is implied. Hence $H\ge0$. The converse uses the ordinary optical projections.

For two coordinates $x,y$,
$$
(1+(x+y)^2/4)(1-(x-y)^2/4)=1+xy-(x^2-y^2)^2/16 .
$$
The quartic term has squared norm $(24+16+24)/256=1/4$ in the orthonormal basis $z^\alpha/\sqrt{\alpha!}$. The lower terms have squared norm 2. This identity proves neither a universal leakage cost for this target nor an infinite-support result.

## A gap uniform in the number of factors

In the entire-function Hilbert space with that orthonormal basis, define
$$
P=x/\sqrt2+y^2/2,\qquad
\mathcal F=\left\{C e^{\ell(z)}\prod_j(a_j+\ell_j(z))\right\},
$$
where the product is finite, possibly empty. $P$ has norm one. The elementary evaluation estimate is $|f(z)|\le\|f\|e^{|z|^2/2}$ by Cauchy–Schwarz and the exponential series. **Every** $F\in\mathcal F$, including arbitrary rescalings, satisfies $\|F-P\|\ge .16$.

Suppose the distance were smaller. On the circle $|x|=1/4,\ y=0$, the error is below $.16 e^{1/32}<1/(4\sqrt2)=|P|$. Rouché's theorem gives a zero of $F$ at $(s,0)$ with $|s|<1/4$. Its exponential cannot vanish, so some affine factor vanishes there. There is a whole complex line of zeros $(s+tu,tv)$ with $|u|^2+|v|^2=1$. On $|t|=1$,
$$
\left|s/\sqrt2+(u/\sqrt2)t+(v^2/2)t^2\right|
< .16e^{(5/4)^2/2}.
$$
Each Taylor coefficient is bounded by that same maximum by Cauchy's integral formula. But the larger of $|u|/\sqrt2$ and $(1-|u|^2)/2$ is at least $(\sqrt3-1)/2$, strictly larger than the upper bound. This proves the gap. Optimizing the scalar along any nonzero $F$ gives
$$
|\langle P,F\rangle|^2\le (1-.16^2)\|F\|^2=.9744\|F\|^2.
$$
No finite-degree compactness or convergence of zeros at infinity was assumed. Extra coordinates can be set to zero in this argument.

## A normalized nonstate

Identify $P$ with its real unit column on occupations $(1,0),(0,2)$. Let $A|\alpha\rangle=r^{|\alpha|}|\alpha\rangle$ with $r=1/2$ and set
$$
H=\frac{A(I-c|P\rangle\langle P|)A}{Z},\quad
c=1.02,\quad Z=(1-r^2)^{-2}-c(r^2+r^4)/2>0 .
$$
This is a self-adjoint trace-class table with trace one and exponentially decreasing tails. The expectation on the normalized $A^{-1}P$ is $(1-c)/(Z(r^{-2}+r^{-4})/2)<0$. Yet $A$ acts by $z\mapsto rz$, preserving $\mathcal F$. For every product test $F$ the response is at least $(1-.9744c)\|AF\|^2/Z$, with positive coefficient $.006112$. Complex conjugation of coefficients preserves the class too.

To see that these tests suffice for **all patterns in the restricted setup**, use the ordinary trace formula as a linear calculation on a signed table. Feed the unnormalized signal generating column $\sum_\alpha z^\alpha|\alpha\rangle/\sqrt{\alpha!}$ together with normalized reference waves $w$ through the passive network. Its coherent coordinates become $v=U(z,w)$. With an output displacement $d$, the amplitude for any occupation vector $n$ is
$$
e^{-(|w|^2+|d|^2)/2-d^\dagger v}\prod_j (v_j+d_j)^{n_j}/\sqrt{n_j!}.
$$
This follows by normal ordering the displacement or applying it to a coherent column. The coefficients give exactly the effective test on the signal. Multiple fixed displacements collapse to one up to a global phase. Every resulting direction belongs to $\mathcal F$. Thus even the finer patterns have nonnegative weights. They sum absolutely to one by trace class, unitarity and completeness. Threshold outcomes, discarded ports and classical mixtures follow by summation. A sequence of passive controls chosen from earlier destructive outcomes also reduces on each finite branch to fixed controls, since a measured port no longer participates.

The all-quiet scan is therefore continuous and bounded in $[0,1]$. The integral over any displaced discarded mode equals its identity by the coherent resolution, valid by linearity on the positive and negative trace-class parts separately. This proves the required marginal rule, including independence of ignored settings. Conditional scans on nonzero events remain valid for the available continuations. The series determines $H$ uniquely by its derivatives at zero, precluding any different positive table with this scan. Without finite support, **valid restricted frequencies need not imply a positive table**. The implication from a positive table to valid frequencies always holds.

## Two ways to uncover the missing term

* The polynomial $(\epsilon+x/(r\sqrt2))(1+y^2/(2\epsilon r^2))$ matches $\epsilon+A^{-1}P$ through degree two for real $\epsilon>0$. After damping, its unwanted term is $xy^2/(2\sqrt2\epsilon)$. The unscaled numerator changes from $\epsilon^2+1-c$ to $\epsilon^2+1-c+1/(4\epsilon^2)$. The apparent negative sign at small $\epsilon$ disappears. Cutting off a single input table is unsafe even with rapidly decreasing coefficients.
* With a separate occupation-four auxiliary, the signal direction $A^{-1}P$ can be isolated exactly. Put $a=1/(r\sqrt2), b=1/(2r^2)$ and homogenize with the reference $w$. Write $axw+by^2$ as the sum of the squares of $\sqrt a(x+w)/2,\ i\sqrt a(x-w)/2,\sqrt b\,y$. For these three forms take the coefficient of $u^4$ in $\prod_j(u^2+\ell_j^2)$, using six linear rows. The optical answer with the auxiliary in mode $u$ is $e^{-1}4!\lambda^{12}(1-c)/Z<0$ by the coefficient calculation in [36A](rays-proof.md). This circuit lies outside the restricted class. The sign certifies impossibility of extending the table to those controls.

Neither argument tests arbitrary tensor powers of $H$. That composition assumption could change the conclusion.
