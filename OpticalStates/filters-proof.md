# 38D · Sharp vacuum calibration for finitely many real shapes

[Explanation](filters.md) · [Prior results](filters-protocol.md) · [Numerical comparison](filters-check.md)

## One commuting direction

Use the real action space $H$, quarter turn $J$, coherent inputs $|q\rangle$ and one fixed quantum effect $0\le B\le I$ of [38C](blank-proof.md). A unit real shape $u$ defines the field quadrature $X_u$ with coherent mean $2(u,q)$, vacuum variance one and
$$
[X_u,X_v]=2i(Ju,v)I .
$$
Its coherent distribution is real normal of that mean and variance one. All real overlaps are dimensionless. Consider first the required diagonal $\alpha\exp[-\lambda(u,q)^2]$, $0\le\lambda\le1$. The effect
$$
B_1=\exp[-\lambda X_u^2/(2(2-\lambda))]
$$
has norm one since the quadrature has spectrum $\mathbb R$. Gaussian integration gives this diagonal with $\alpha=\sqrt{1-\lambda/2}$. By [uniqueness of coherent diagonals](blank-proof.md) the only possible change of prefactor multiplies the operator by the same ratio. A larger prefactor violates the effect bound. A smaller one is implemented by thinning the blanks independently. This step excludes non-Gaussian improvements to the stated **exact** law, even though finite probe data alone do not establish that law.

## Two real directions

Let $u,v$ be orthonormal over the reals and change the sign of $v$ so that $r=(Ju,v)\ge0$. Write $R^2=(u,q)^2+(v,q)^2$. For $r=0$ the two quadratures commute and are independent Gaussians on coherent states. Their two norm-one factors give $\alpha_{\max}=1-\lambda/2$. For $r>0$, the shortest conventional calculation uses the single oscillator
$$
a=\frac{X_u+iX_v}{2\sqrt r},\qquad [a,a^\dagger]=1.
$$
Its restriction of the global coherent state is a displaced thermal state. Indeed its two normalized quadratures have covariance $I/r$ and mean determined by $\beta=((u,q)+i(v,q))/\sqrt r$. The characteristic function is Gaussian, so the thermal population is $b=(1-r)/(2r)$. Vacuum here refers to the **incoming** field. The effective oscillator need not itself be in its ground state at $q=0$.

For $0\le s\le1$ consider $B_2=s^{a^\dagger a}$ with vacuum eigenvalue one. This is a legitimate effect of norm one, including the ground projector at $s=0$. The expectation is
$$
\langle B_2\rangle_q=\frac{1}{1+(1-s)b}
\exp\left[-\frac{(1-s)|\beta|^2}{1+(1-s)b}\right].
$$
To verify it, average the coherent answer $\exp[-(1-s)|z|^2]$ over a circular complex Gaussian of mean $\beta$ and centered mean square $b$. The mixture has the required Gaussian characteristic function. The $b=0$ limit is a point mass. Choose
$$
s=\frac{2-\lambda(1+r)}{2-\lambda(1-r)}.
$$
This lies in $[0,1]$ and yields the law $\alpha_{\max}\exp(-\lambda R^2)$ with
$$
\boxed{\alpha_{\max}=1-\tfrac{\lambda}{2}(1-r).} \tag{1}
$$
The norm and uniqueness argument above proves optimality among all fixed effects. This construction requires access to the canonical mode, potentially involving active mixing with other modes. It does not measure two noncommuting quadratures simultaneously. At $r=1$ it becomes the ordinary attenuated whole-mode counter. As $r\downarrow0$ the oscillator representation becomes singular, while (1) approaches the commuting result continuously.

## Finite lists

Let $S$ be a finite-dimensional real subspace of $H$ spanned by the orthonormal templates. For the law $\alpha e^{-\lambda\|\Pi_S q\|^2}$ put the skew form $(Ju,v)$ on $S$ in orthogonal block form. Denote the positive two-dimensional block magnitudes by $r_j\le1$ and the nullity by $\ell$. Then
$$
\boxed{\alpha_{\max}=(1-\lambda/2)^{\ell/2}
\prod_j\big[1-\lambda(1-r_j)/2\big].} \tag{2}
$$
Different blocks have both real and imaginary Hilbert inner products zero, hence orthogonal complex spans. Fock space factors on them and the unused complement. Within a block the oscillator above is a canonical pair in at most two complex modes and can be completed to a finite canonical basis. The tensor product of the norm-one effects and the identity on unused modes has norm one and the stated diagonal. Uniqueness completes the argument. Orthogonal changes of template basis leave (2) unchanged. A second shape can raise the permissible vacuum factor because changing the subspace also changes the required input dependence. The operator content specializes [known Gaussian density bounds](filters-protocol.md).

## What an interval changes

Fix a unit real shape $u$ supported in a finite time interval $I$, with real time projection $P_I$. A unit orthogonal companion supported there has
$$
r\le r_*=\|P_IJu\| .
$$
The normalized projection attains equality when nonzero, since $(u,Ju)=0$. This is the same elementary projection that maximizes classical overlap. No nonzero compactly supported $u$ has $r_*=1$. Otherwise $Ju$ would also be compactly supported. Their Fourier transforms would be entire and satisfy opposite constant phase relations on the two open frequency half-lines, impossible by analytic continuation. On a past half-line the [nonzero cross multiplier](../ActionScale/blind-proof.md) gives the same strict inequality. If the support constraint is removed, $v=Ju$ gives $r=1$.

On $I=(0,1)$ and $u=1_I$, the Hilbert transform inside is $\log(t/(1-t))/\pi$. Its squared integral is $1/3$, by twice differentiating $\int_0^1(t/(1-t))^a dt=\pi a/\sin(\pi a)$ at zero and dividing by $\pi^2$. The optimal companion has integrable squared logarithmic divergences. This is an ideal template in the action norm. It need not be a finite-energy drive. Smooth supported shapes, followed by orthonormalization, approximate the pair in that norm.

To see why there is no uniform floor in (1), use $x=\log(t/(1-t))$, $U(x)=\sqrt{t(1-t)}u(t)$. This map is unitary. The transformed interval kernel is
$$
\frac{\sqrt{t(1-t)s(1-s)}}{\pi(t-s)}
=\frac{1}{2\pi\sinh((x-y)/2)}
$$
with $y=\log(s/(1-s))$. Its principal-value multiplier is $-i\tanh(\pi\xi)$ in these coordinates by the [finite Hilbert identity](filters-protocol.md). With unitary Fourier convention,
$$
1-r_*^2=\int\mathrm{sech}^2(\pi\xi)|\widehat U(\xi)|^2d\xi.
$$
Take $U(x)$ proportional to $e^{-x^2/2}\cos(kx)$. Its two normalized frequency lobes escape to infinity as $k$ increases. The integral tends to zero by dominated convergence after translating each lobe and bounding the cross term. The corresponding first templates are smooth and flat at the endpoints. A smooth approximation to each optimal second template suffices for the same infimum. A common translation and dilation preserves the overlap, so the construction works at every positive duration.

These statements concern support of templates in $q$, whose computation can use field history before the window. They impose no resource bound on switching, bandwidth or earlier memory. Without the prescribed response one can always stay blank. With a side channel disclosing $q$, a classical randomizer can use any prefactor up to one. A hard restriction on tested inputs would invalidate the diagonal-uniqueness step. None of these bounds chooses the physical templates or the universal scale $\hbar$.
