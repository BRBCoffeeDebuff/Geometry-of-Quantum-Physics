# 43J · The curvature of a two-amplitude pulse surface

[Plain explanation](pulsecurve.md) · [Prior results](pulsecurve-protocol.md) · [Checks](pulsecurve-check.md)

## 1. The surface and the identity

Use the [43H hypotheses](lowbands-proof.md) and two independent internal directions normalized to $\Gamma=\gamma_* I$ with $\gamma_*=1/(8\pi)$. Independent here means linearly independent before normalization. They need not commute. For a fixed nonzero smooth real compact pulse $f$ let
$$
 \sigma^2=\gamma_* A(f),\quad P=X(f)/\sigma,\quad Q=Y(f)/\sigma,\quad
 \psi(u,v)=e^{i(uP+vQ)}\Omega .
$$
Here $P$ is a normalized observable, unrelated to the translation generator of 43H. Equip the rays of this two-parameter family with the induced Fubini–Study metric, normalized to projective angle $\arccos|\langle\psi,\phi\rangle|$. The intrinsic Gaussian curvature at the blank is
$$
 \boxed{\displaystyle
 K_{\rm pulse}=3\left(1-\frac{\|(P+iQ)^2\Omega\|^2}{8}\right)
 =3\rho\,\mathcal P(f)
 =K_\Gamma\,\frac{D_4(f)}{A(f)^2}.} \tag{1}
$$
Here $\rho$ is the order-sensitive fraction in [43F](repeatline-proof.md), $K_\Gamma=2\pi\rho$ is the internal curvature in [43I](framecurve-proof.md), and
$$
 D_4(f)=\frac1{2\pi}\int_{\mathbb R^2}\frac{(f(t)-f(s))^4}{(t-s)^2}\,dt\,ds .
$$
Write $f(\tan(\theta/2))=\sum_n f_n e^{-in\theta}$ and $H_{jk}=f_{j+k+1}$ for $j,k\ge0$. Then
$$
 \mathcal P(f)=\frac{\mathrm{tr}[(H^\dagger H)^2]}{(\mathrm{tr}H^\dagger H)^2}.
$$
This is the purity of the normalized squared singular values. The ratio in the first expression is the squared repeat length relative to the free value. None of the three expressions requires observing a curvature of spacetime.

## 2. Smoothness and the normal vectors

For a real direction $(a,b)$, every moment of $aP+bQ$ on the vacuum is that of a centered normal random variable of variance $a^2+b^2$, by the individual current law for combinations in [43H](lowbands-proof.md). For this one operator take its self-adjoint restriction obtained by closure on the cyclic space of its powers on the vacuum. The polynomial vectors there are analytic by the Gaussian moments. The resulting action on $\Omega$ is fixed by the exponential series. This suffices to define the rays. Implementation of a common family of unitaries on a larger instrument space requires additional control.

The norm of the order-$n$ homogeneous polynomial $(uP+vQ)^n\Omega$ is $(u^2+v^2)^{n/2}\sqrt{(2n-1)!!}$. The symmetric multilinear coefficients are bounded in norm by $n^n/n!$ times the unit-ball bound by real polarization. The exponential series with its extra $1/n!$ therefore converges together with every fixed number of derivatives on bounded sets. It is legitimate to differentiate on the vacuum in both directions.

The centered pair has identity real covariance with zero imaginary part at the same profile. All third moments vanish. Indeed exchanging unlike labels gives a bracket orthogonal to both original fields by [43E §2](separated-proof.md) and positive spectrum, and the resulting symmetric third moments vanish by polarization. The tangents $iP\Omega,iQ\Omega$ are horizontal and orthonormal. The one-form $\langle\psi,d\psi\rangle$ and its first derivatives vanish at the origin by the real covariance and the symmetrized second derivative. Subtracting its squared norm from the real unit-sphere metric changes no metric derivatives through second order there. We may compute the intrinsic curvature there in the real unit sphere.

Set $S=(PQ+QP)/2$. The second derivatives have no tangential components by the third-moment condition. After removing the radial component the three second fundamental form vectors are
$$
 a=-(P^2-I)\Omega,\qquad c=-(Q^2-I)\Omega,\qquad d=-S\Omega .
$$
We use the real part of the Hilbert inner product for the Riemannian metric. Gaussian fourth moments give $\|a\|^2=\|c\|^2=2$. Applying the same statement to $(P+tQ)/\sqrt{1+t^2}$ gives
$$
 (a,c)+2\|d\|^2=2
$$
from the quadratic coefficient. Gauss's equation for the unit sphere gives $K=1+(a,c)-\|d\|^2=3(1-\|d\|^2)$.

The three-plus-one ordered mixed fourth moments vanish by [43F §2](repeatline-proof.md), as the pair is orthogonal. Thus there is no imaginary cross term between $(P^2-Q^2)\Omega$ and $S\Omega$. It follows that
$$
 \|(P+iQ)^2\Omega\|^2=\|a-c\|^2+4\|d\|^2=8\|d\|^2 .
$$
This proves the first identity. Since the one-insertion squared length is 2, [43F Eq. (3)](repeatline-proof.md) proves the second.

## 3. A boundary calculation

The substitution $t=\tan(\theta/2)$ replaces $dt\,ds/(t-s)^2$ by $d\theta\,d\phi/[4\sin^2((\theta-\phi)/2)]$. The second-power version of $D_4$ is $A$. Write $N=\sum_{n>0}n|f_n|^2$. Then $A=4\pi N$. In the fourth-power integral, averaging in the common angle retains only four frequencies summing to zero. For integers $p_1+\cdots+p_4=0$ the coefficient after the difference-angle integral is
$$
 \pi\left(2\sum_j |p_j|-\sum_{i<j}|p_i+p_j|\right).
$$
Expand the four differences and use $\int_0^{2\pi}(1-\cos nx)/(4\sin^2(x/2))\,dx=\pi |n|$. Zero indices and three of one sign give zero. With two positive indices $m,n$ and two negative $-k,-l$, the coefficient is $4\pi\min(m,n,k,l)$. There are six placements of the two positive slots.

This gives $D_4=24\pi\,\mathrm{tr}[(H^\dagger H)^2]$. Indeed each term $f_m f_n\bar f_k\bar f_l$ with $m+n=k+l$ occurs in the trace with multiplicity $\min(m,n,k,l)$. For example write $m=i+j+1,\ k=i+j'+1,\ n=i'+j'+1,\ l=i'+j+1$. Then $\max(0,m-l)\le i\le\min(m,k)-1$. These sums are absolutely convergent for the smooth profiles used here. This proves the last identity in (1), including its normalization.

## 4. What a neighboring-state measurement estimates

At the origin the metric in Cartesian coordinates is Euclidean with zero first derivatives. Its quadratic terms are rotation invariant in the sense of covariance under changes of the two axes. They involve moments through fourth order only and [43F §2](repeatline-proof.md) interpolates between two rotation-invariant models. Both are also invariant under simultaneous reflection of the coordinate frame by an internal symmetry. Along each radial ray the speed is exactly one by the Gaussian characteristic function. The quadratic metric correction therefore has the form $c[(u^2+v^2)I-(u,v)^t(u,v)]$. The curvature formula at the origin gives $K=-3c$. In polar coordinates,
$$
 g_{\phi\phi}(r,0)=r^2-K_{\rm pulse}r^4/3+O(r^5).
$$
For the explicit spin and free examples, invariance under simultaneous sign reversal improves the remainder to $O(r^6)$. One can also average opposite radii. Only the coefficient through fourth order enters (1).

Measure $1-|\langle\psi(r,0),\psi(r,\epsilon)\rangle|^2$ in polar coordinates, divide by $\epsilon^2$ and take $\epsilon\to0$ first. This gives $g_{\phi\phi}$. Estimating a small difference of this quantity from $r^2$ is ill conditioned. A finite overlap is a different observable.

## 5. Sharp range and failures

For nonconstant profiles $0<\mathcal P\le1$, with equality at one exactly for a rank-one crossing matrix. The ring harmonic $\cos n\theta$ has $n$ equal nonzero singular values, giving $K_{\rm pulse}=3\rho/n$, even when all pulses have been normalized to the same variance. A real constant offset changes neither difference integral. A constant alone on a ring yields a degenerate chart. A real compact nonzero profile on the line cannot itself have rank one. A rank-one Hankel sequence must be geometric (including a single first harmonic), so the resulting real profile would be real analytic on the circle and could not vanish on an open arc. The upper limit can be approached by smooth cutoffs of a translated cosine with zero at the missing point, as in [43F §3](repeatline-proof.md). The examples below use actual periodic pulses.

The ambient projective space, its induced two-dimensional surface and the internal group are three different geometric objects. Equation (1) links them through the comparison of calibrated readings. It does not assert that a state follows a path of least physical travel time.
