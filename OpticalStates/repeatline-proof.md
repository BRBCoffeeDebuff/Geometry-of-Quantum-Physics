# 43F · A sharp strength bound without positing a current algebra

[Picture](repeatline.md) · [Literature and fixed comparison](repeatline-protocol.md) · [Checks and instrument](repeatline-check.md)

## 1. Claim

For any two measured fields of [43D](mixedprobe-proof.md), with their two-by-two vacuum matrix $\Gamma$ and mixed coefficient $b$, one has
$$
 0\le b\le 8\pi\det\Gamma. \tag{1}
$$
For any allowed positive definite matrix $4\Gamma\le a I$ the entire interval is attained. The fraction $\rho=b/(8\pi\det\Gamma)$ is unchanged by any invertible real change of the two coordinates. At fixed $\Gamma$ it fixes **every** fourth-order vacuum moment of this pair. Equality at the upper end forbids a particular repeated excitation. There is no inferred quantization of $\rho$ and no detector postulate.

Indeed for a real change $R$, $\Gamma\mapsto R\Gamma R^t$. The projected commutator on the vacuum in [43D §2](mixedprobe-proof.md) is alternating in the labels, so $b\mapsto (\det R)^2 b$. A singular matrix has a zero-variance combination, which vanishes on the whole joint domain by local separation. Thus $b=0$ there. Otherwise rescale to $\Gamma=\gamma_* I$ with $\gamma_*=1/(8\pi)$, the [level-one pair's normalization](twodrives-proof.md). In this basis $\rho=b/\gamma_*$. Finite linear recombinations retain a finite energy bound, if necessary with a larger constant.

## 2. Interpolation of the Gram matrices

Call the two normalized components $X,Y$. Compare their ordered fourth moments with two known theories having the same covariance.

* Model 0 consists of independent free currents. Its connected fourth moments vanish.
* Model 1 consists of two perpendicular spin currents. Its mixed coefficient is $\gamma_*$ and its fourth moments are those of [43E](separated-proof.md).

All-four-equal moments are fixed by the one-field theorem. Terms with two $X$ and two $Y$ equal the corresponding model 0 expression plus $\rho$ times the difference of models 1 and 0 by [43E Eq. (4)](separated-proof.md), including all contact prescriptions.

For completeness consider three $X$ and one $Y$. With $K,L$ as in 43E, Jacobi with $K(h),X(f),X(g)$ shows
$$
 \langle\{L(hf),X(g)\}\rangle=\langle\{L(hg),X(f)\}\rangle .
$$
This local commutator form has no constant term by the same small-frequency Cauchy–Schwarz argument as in 43E §3. Taking $f=1$ near both supports kills the right side and therefore the whole form. Positive spectrum and centering of $X$ give zero mixed two-point functions of $L,X$. The three-point function with $K,X,X$ has zero adjacent differences, since $\langle K\rangle=0$ and $\{X,X\}$ is scalar. It vanishes by spectral uniqueness as in 43E §4. The connected four-point function with $X,X,X,Y$ therefore also has zero adjacent differences and vanishes. Interchange the labels for the other case.

Thus for any complex linear combination $V$ of two-letter words, including any smoothed, ordered tests,
$$
 \|V\Omega\|^2=(1-\rho)\|V\Omega\|_0^2+\rho\|V\Omega\|_1^2 . \tag{2}
$$
At this point the coefficients in (2) need not both be positive. This is a fourth-order identity. It does not assert a statistical mixture of the two vacuum theories.

## 3. A repeated insertion on the line

Extend the smearing complex linearly. Put $C(f)=X(f)+iY(f)$, $t=\tan(\theta/2)$ and write the circle representation of a compact line profile as
$$
 f(\tan(\theta/2))=\sum_n f_n e^{-in\theta}.
$$
Calculations on the circle in this proof are made **only in the two reference models**. The free and spin currents transform as one-forms under the Cayley change, so their smeared moments may be evaluated there. For the two-point function this follows by the Jacobian in the double pole, and at fourth order also by the change of variables in [43E](separated-check.md). The ordered boundary values are preserved since the fractional linear map preserves the half-plane. Equivalently use vacuum Möbius covariance of the two conventional theories.

For $r,s\ge0$ set $H_{rs}=f_{r+s+1}$, $N=\mathrm{tr}(H^\dagger H)=\sum_{n>0}n|f_n|^2$. Here $N$ is the **one-insertion norm squared**, unrelated to the intermediary action in PhaseRouting. Then
$$
 \|C(f)\Omega\|^2=N,\qquad
 \|C(f)^2\Omega\|^2=2N^2-2\rho\,\mathrm{tr}[(H^\dagger H)^2]. \tag{3}
$$

In model 0 the same-sign contraction is zero and the two cross pairings each give $N^2$. In model 1 the spin matrix $T_x+iT_y$ moves a down fermion into an up state with amplitude one. It squares to zero on the internal space. Thus a second insertion leaves only two distinct particle-hole pairs, whose amplitudes are twice the two-row, two-column minors of $H$. If its singular values are $s_j$, the squared norm is $4\sum_{i<j}s_i^2s_j^2=2N^2-2\sum_j s_j^4$. Finite cutoffs converge in Hilbert–Schmidt norm. Equation (2) gives (3) including complex tests. This uses the usual [composite-pair exclusion formula](repeatline-protocol.md).

Choose the explicit pulse
$$
 f(t)=\frac{2}{1+it}=1+e^{-i\theta}.
$$
Its matrix has only $H_{00}=1$. To justify it on a line multiply the circle profile by a smooth cutoff vanishing within $\epsilon$ of the missing point $\theta=\pi$ modulo $2\pi$, one outside $2\epsilon$, with derivative $O(1/\epsilon)$. The uncut profile vanishes linearly there. The difference tends to zero in $H^1$ since the derivative is bounded on a shrinking interval. The cut profiles are smooth and compact on the line. Their matrices converge in Hilbert–Schmidt norm. Thus the **limit** of nonnegative squared norms is $2(1-\rho)$, proving (1). The scaled vectors also have genuine limits if desired. Apply (2) to differences of squares. In the two models the two-particle symmetric tensors or exterior minors are continuous in the Hilbert–Schmidt data. No extension of the unknown theory to arbitrary loops is used.

At $\rho=1$ the repeated vector is zero in this limit. For a second harmonic $1-e^{-2i\theta}$ there are two unit singular values, giving squared repeat norm 4 instead of zero. A single **real component** also has no such general exclusion, by its Gaussian fourth moment. Circular combination, analytic profile and maximal strength all matter.

## 4. Every intermediate strength occurs

On a tensor product of a spin pair and a free pair take
$$
 X=\sqrt u X_s+\sqrt{1-u} X_0,\qquad
 Y=\sqrt u Y_s+\sqrt{1-u} Y_0,\qquad 0\le u\le1 .
$$
Each pair has the normalized covariance above. The two sectors commute. Their generator is the sum and their product vacuum is unique. Restrict to the joint cyclic sector if necessary. The Euclidean norm inequality $|\sqrt u\,v+\sqrt{1-u}\,w|^2\le |v|^2+|w|^2$ gives the common mean-energy bound from the separate bounds, also for entangled states by using the sector restrictions. The projected commutator amplitude scales by $u$, hence $\rho=u^2$. Transforming back to a desired covariance multiplies the joint bound by the squared operator norm of the coordinate change, giving $4\lambda_{\max}(\Gamma)\le a$. No tuning of a Kac–Moody level is involved.

In ordinary group language a spin excitation can fill the only available crossing. Equation (3) says that an order-sensitive correlation of disjoint readings limits the probability amplitude of repetition even without assigning that microscopic explanation. We have not classified higher moments from $\rho$, shown uniqueness of the maximizing field or obtained an irreversible count.
