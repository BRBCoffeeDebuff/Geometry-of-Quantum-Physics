# 42M · A boundary law, its reflection and an action calibration

[Reader's guide](reflection.md) · [Prior theorems](reflection-protocol.md) · [Checks](reflection-check.md)

## 1. When is the boundary Gaussian?

Use the minimum from [33G](../ActionScale/boundary-proof.md). On real smooth compactly supported tests define
$$
 A(h)=\min_{H(t,0)=h(t)}\int_{y>0}|\nabla H|^2\,dt\,dy
 =\int_{\mathbb R}|\omega|\,|\widehat h(\omega)|^2\frac{d\omega}{2\pi},
 \qquad \widehat h(\omega)=\int e^{-i\omega t}h(t)\,dt .
$$
Write $A(h,g)$ for its real polarization. For an actual pulse, $h$ would be a primitive of a power-normalized wave. Below it first acts as a test applied to a random field. Using the same geometry on both spaces is a premise.

Let $Y(h)$ be a real random linear functional with $\mathbb E e^{iY(h)}=F(A(h))$ and nontrivial law. Include appropriate reciprocal units in the test. Suppose for all fixed $h,g$, with $g_b(t)=g(t-b)$,
$$
 \mathbb E e^{iY(h)+iY(g_b)}
 \longrightarrow \mathbb E e^{iY(h)}\ \mathbb E e^{iY(g)}\quad (b\to+\infty).
$$
This only asks for clustering of these particular observables. By scaling one test, $F$ is continuous and $F(0)=1$. It is real by changing sign. The Fourier cross term tends to zero by the Riemann–Lebesgue lemma. Since all nonnegative costs are available,
$$
 F(x+y)=F(x)F(y),\qquad F(x)=\exp(-\gamma x/2),\quad \gamma>0 .
$$
Indeed $F(x)=F(x/2)^2$ excludes negative values and iteration excludes zeros. The logarithm is continuous additive and the sign follows from the characteristic function bound. Linearity applied to every linear combination now gives a centered jointly Gaussian family with covariance $\gamma A(h,g)$. Conversely this law exists by taking the real isonormal Gaussian process on the completion and satisfies both premises. Its primitive modulo a constant has spectral covariance $\gamma/|\omega|$ on zero-integral tests. This is the familiar logarithmic trace of a Gaussian free field up to normalization.

**Counterexample without clustering.** Multiply the unit Gaussian field by $\sqrt V$, with one common $V$ equal to $1/2$ or $3/2$ with equal probability. This preserves all covariances, the full radial property and the reflection positivity below. The fourth moment of a unit-variance test is $15/4$ instead of $3$. For two such tests tending to zero correlation the covariance of $\cos(2Y)$ tends to $\operatorname{Var}(e^{-2V})>0$. This is one instance of the general scale-mixture classification in the [protocol](reflection-protocol.md). The mixture is a comparison of noise laws. Its differing conditional commutators under reconstruction cannot simply be identified with a fixed canonical commutator in two states of the same field.

## 2. Which reflection gives positive lengths?

Normalize $Y$ by $\sqrt\gamma$ and call the result $j_E$. For disjoint supports the polarization kernel for $A$ is $-1/[\pi(t-u)^2]$ by the Fourier transform of $|\omega|$ with exponential cutoff. Use the involution $(\theta h)(t)=-h(-t)$ induced by reflecting an even primitive and then differentiating. For tests supported at positive auxiliary times,
$$
 K(h,g)=A(\theta h,g)
 =\frac1\pi\int_{t,u>0}\frac{h(t)g(u)}{(t+u)^2}\,dt\,du
 =\int_0^\infty \overline{\mathcal L h(k)}\,\mathcal L g(k)\,\frac{k\,dk}{\pi}.
$$
Here the first two expressions are for real tests and $\mathcal L h(k)=\int_0^\infty e^{-kt}h(t)\,dt$. Complexify sesquilinearly. The scalar reflection with no minus sign gives $-K$, strictly negative on a single nonzero real test by Laplace uniqueness.

For polynomial functionals of positive-time readings use the form $\mathbb E[\overline{P(\theta j_E)} Q(j_E)]$. Gaussian Wick ordering removes internal contractions. Different degrees become orthogonal. On degree $n$ only the $n!$ pairings across the reflection remain, giving the symmetric tensor inner product with the factor $n!$. This follows as well by expanding the generating functions $\exp(j_E(h)-A(h)/2)$ with cross expectation $\exp K(h,g)$. These polynomials span a dense subspace of the positive-time Gaussian $L^2$ space, by ordinary Hermite polynomials on each finite family. The reflected form is bounded by the ordinary $L^2$ norms. In particular it is positive on the full space, so convex mixtures of these laws still give positivity.

The complex Laplace images are dense in $\mathcal H=L^2(\mathbb R_+,k\,dk/\pi)$. Orthogonality implies the Laplace transform of $k\bar u(k)$ vanishes on the positive axis by testing in $t$. Exponential damping makes it integrable by Cauchy–Schwarz. Analytic continuation and Fourier uniqueness imply $u=0$. Thus quotienting out zero lengths and completing gives the symmetric Fock space over $\mathcal H$, including the constant vector as vacuum. Positive shifts $h(t)\mapsto h(t-b)$ give multiplication by $e^{-bk}$ in degree one and $e^{-b\sum k_i}$ on all degrees. The generator $P$ is nonnegative with units of angular frequency.

## 3. The continuation and what it assumes

Take this semigroup to define real-time dynamics $e^{-itP}$. This identification of a reconstructed Hilbert space and dynamics as physical is additional to the law of real readings. Damping on the half-plane becomes rotation with one spectral orientation. Complex conjugation of the whole description reverses phase conventions. No experimental choice of an absolute direction for $i$ is implied.

For the corresponding Hermitian current the ordered vacuum two-point function is
$$
 W(t-u)=\lim_{\epsilon\downarrow0}\int_0^\infty e^{-k(\epsilon+i(t-u))}\frac{k\,dk}{\pi}.
$$
This can be constructed directly with the creation and annihilation fields on the space above. The one-particle vector of $j(h)$ is $k\mapsto\widehat h(-k)$. The field on the finite-particle domain is the sum of creation on that vector and its adjoint. Positive imaginary-time separations in the sense $t-u=-i b$, $b>0$, give $1/(\pi b^2)$. Each Euclidean **derivative** insertion contributes a factor of $i$ up to a common sign in passing between the two fields. Two factors give the negative Euclidean covariance away from contact. Wick pairings give the higher ordered functions. The Euclidean covariance at coincident points is a distribution. Substituting a time directly into a pointwise pole would be invalid.

For real smearing functions the real part of $W(h,g)$ is $A(h,g)$. Its imaginary part is $\int h(t)g'(t)\,dt$ by Fourier inversion with the convention above. The field construction therefore gives
$$
 [j(h),j(g)]=2i\int h g'\ I .
$$
This recovers exactly the conventions used in [42J §1](twowindows-proof.md#1-a-positive-resolvent-representation). The symmetric covariance of the original classical Gaussian process agrees even without continuation. In disjoint windows the imaginary part is zero. For overlapping tests with nonzero skew form, the classical random variables still commute. Observing ordinary covariances alone does not select the field commutator. In particular no probability of a pointer reading follows without specifying how the pointer is coupled and interpreted.

## 4. Relating the free scale to measured power

Now give the measured traveling wave the normalization $Y=\sqrt\gamma\,j$ with power amplitude in $\sqrt{\rm J/s}$. Smearing with a dimensionless weight gives variance $\gamma A(h)$ with $\gamma$ in units of action. Assume a source implements a Weyl displacement $U=\exp(i j(g))$ on this same field, and write the wanted real mean as $v=f'$. Since
$$
 U^\dagger j(h)U=j(h)+2\int g h'=j(h)-2\int g'h,
$$
choose $g=-f/(2\sqrt\gamma)$. Up to phase the resulting vector is coherent with label $i\widehat g(-k)$ in $\mathcal H$. For $f\in H^1$ its mean occupation, squared vacuum overlap and excess frequency generator are
$$
 \langle N_{\rm occ}\rangle=\frac{A(f)}{4\gamma},\qquad
 |\langle0|U|0\rangle|^2=e^{-A(f)/(4\gamma)},\qquad
 \langle P\rangle=\frac{\int v^2\,dt}{4\gamma}.
$$
These follow by expanding the normalized exponential vector and applying Parseval. $N_{\rm occ}$ is the Fock number, distinct from the tunable intermediary action in Note 12.

If the Hamiltonian above vacuum is $aP$ and its excess mean is required to equal the calibrated traveling pulse energy $\int v^2 dt$ for a nonzero drive, then
$$
 \boxed{a=4\gamma.}
$$
With an independently observed match law as in [36H](clock-proof.md), identifying the physical match with the ideal squared overlap predicts that its action divisor equals the same $4\gamma$. Frequency, meter response and this match identification have been supplied. The result fixes a ratio. Multiplying both constants by the same factor is allowed by the theory.

**Conventional shortcut.** For voltage divided by $\sqrt{Z_c}$, [Clerk et al., Eqs. (D7),(D11)](https://arxiv.org/pdf/0810.4729#page=67) give positive-frequency vacuum weight $\hbar k/2$ against $dk/(2\pi)$ for a single direction. The symmetric two-sided density is $\hbar |k|/4$. The [usual coherent photon number, Eq. (37)](https://arxiv.org/pdf/2307.14756#page=5), after changing space to time, is $A(f)/\hbar$. Thus this comparison agrees with ordinary quantization. The arbitrary intensity of the random boundary field has taken the place of an input action unit. There is no prediction of its numerical value, its universality across systems, or a fixed individual energy in a broadband packet.
