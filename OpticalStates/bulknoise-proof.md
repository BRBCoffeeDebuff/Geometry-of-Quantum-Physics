# 42N · Which independent slope noise survives reflection?

[Guide](bulknoise.md) · [Prior theorems and frozen test](bulknoise-protocol.md) · [Numerical checks](bulknoise-check.md)

## Claim

Consider the harmonic filling of a real test on the boundary of the upper half-plane. Integrate its hyperbolic gradient linearly against homogeneous isotropic independently scattered vector Lévy noise on hyperbolic area. Assume unit covariance intensity in each orthonormal direction and finite fourth moment per unit area. The resulting real boundary distribution

1. has the minimum covariance of [33G](../ActionScale/boundary-proof.md), is Möbius invariant on tests and clusters under translations,
2. is reflection positive with the derivative reflection of [42M](reflection-proof.md) **if and only if** the noise is Gaussian.

There is no bound on the required resolution uniform over all such noise. We prove the exclusion even for a fixed arbitrarily small positive jump component. The proof uses no assumption of a radial characteristic function on the space of tests.

## 1. The local rule

Write $z=x+iy$, $d\mu=dx\,dy/y^2$ and $T_h=y\nabla H$, where $H$ is the bounded Poisson extension of $h$. The two entries of $T_h$ are components in a hyperbolic orthonormal frame. Take initially smooth compact boundary data, then use the natural completion modulo constants for second moments. In two dimensions the area factor cancels the two factors of $y$:
$$
 \int T_h\cdot T_g\,d\mu=\int\nabla H\cdot\nabla G\,dx\,dy=A(h,g).
$$
This is the conformal invariance of Dirichlet energy. Under a real Möbius automorphism of the half-plane the harmonic extensions transform by composition, each $T$ undergoes the same local orthogonal frame change and hyperbolic area is preserved. An image test on the compactified line can have a nonzero limit at infinity. Constants do not enter the rule.

To specify the class precisely, the boundary field has characteristic functional
$$
 \mathbb E e^{iY(h)}
 =\exp\left[\int\left\{-\tfrac12 c|T_h|^2+
   \int_{\mathbb R^2\setminus\{0\}}\big(\cos(\xi\cdot T_h)-1\big)\,\nu(d\xi)\right\}d\mu\right].
$$
Here $c\ge0$, the Lévy measure $\nu$ is rotation invariant, $c+\frac12\int|\xi|^2\,d\nu=1$, and $\int|\xi|^4\,d\nu<\infty$. This is the symmetric Lévy–Khintchine formula with area as control measure. It is realized by independent Gaussian noise and a compensated Poisson integral of $\xi\cdot T_h$. Finite truncations converge in mean square since $T_h\in L^2$. The variance identity controls continuity on tests, so the characteristic functional defines a random distribution. The single-density example has $c=0$ and $\nu$ mass $\lambda$ uniformly on radius $\sqrt{2/\lambda}$. The infinite-area sum is understood in the compensated sense. It is not an absolutely convergent sum of absolute values.

The covariance follows by two derivatives. All finite-dimensional distributions inherit Möbius invariance by the formula above. For clustering, approximate each of two finite families of gradients in $L^2(d\mu)$ by truncating to compact subsets of the half-plane. Horizontal translation far enough gives disjoint sets of noise. Use independence there and remove the truncation using the uniform variance estimate and $|e^{iu}-e^{iv}|\le|u-v|$. This proves joint characteristic-function clustering. In particular the shared coin in 42M is absent.

For a bounded test, $|T_h|$ is bounded by a constant times $\|h\|_\infty$ by differentiating the Poisson kernel. Thus $T_h\in L^4$ for the finite-energy probes below. The fourth cumulant with two copies of each test is
$$
 B\int \big(|T_h|^2|T_g|^2+2(T_h\cdot T_g)^2\big)\,d\mu,\qquad
 B=\tfrac18\int|\xi|^4\,d\nu. \tag{1}
$$
Indeed a uniform direction in two dimensions has fourth tensor equal to the sum of the three pairings divided by eight. Every nonzero jump part gives $B>0$. For our arrows $B=1/(2\lambda)$. At fixed tests the Gaussian limit as $\lambda\to\infty$ also follows by expanding the cosine with error bounded by its quartic term. The premises of [42M §1](reflection-proof.md#1-when-is-the-boundary-gaussian) would force zero fourth cumulant. Thus the full law cannot be radial when $B>0$.

## 2. The reflected squares

The automorphism $z\mapsto(z-1)/(z+1)$ maps the positive real half-line to $(-1,1)$ and ordinary time reflection on the boundary to $t\mapsto1/t$. The odd sign from the derivative is immaterial for a square. Define
$$
 h_a(t)=\frac8{3\pi a}(1-t^2/a^2)_+^{3/2},\quad a=e^{-u}<1,\quad
 g_b(t)=h_b(1/t),\quad b=e^{-v}<1 .
$$
Each $h_a$ has integral one. In the original coordinates these are compact probes strictly inside the intended open half-line and their reflections. Smooth approximations with the same support separation converge in energy and uniformly. The gradient bound from step 1 gives convergence in fourth mean as well, so any strict negative test transfers to smooth probes.

Write $Q_a=Y(h_a)^2-\mathbb E Y(h_a)^2$. Derivative reflection requires the matrix of reflected pairings of the $Q_a$ to be positive semidefinite. These are legitimate polynomial tests, or one may take bounded truncations and use fourth moments. The covariance of centered squares is twice the squared cross covariance plus the mixed fourth cumulant. Thus the required kernel is
$$
 M(u,v)=2 K(u+v)^2+B\,J(u+v). \tag{2}
$$
Here $J$ denotes the integral in (1) without $B$, local to this note. For $L=u+v$ ordinary disjoint boundary covariance gives
$$
 K(L)=-A(h_a,g_b)=
 \frac1\pi\int_{-1}^1\!\!\int_{-1}^1
 \frac{h_1(t)h_1(s)}{(1-e^{-L}ts)^2}\,dt\,ds
 =\frac1\pi+O(e^{-2L}).
$$
Substitute $s=1/(b\,t_{\rm exterior})$ on the two exterior rays. The odd term cancels. Constants in $g_b$ at infinity are harmless since the supports are disjoint and the kernel is integrable there.

## 3. A logarithm from the annulus

For a harmonic function represented as the imaginary part of an analytic function, its complex derivative represents the two components of its gradient up to a fixed orthogonal map. For $h_a$ and $g_b$ the analytic derivatives are respectively
$$
 U_a(z)=\frac4{\pi(z+\sqrt{z^2-a^2})^2},\qquad
 V_b(z)=\frac4{\pi(1+\sqrt{1-b^2z^2})^2}.
$$
The first root behaves as $z$ at infinity in the upper half-plane. To verify the first formula, at $a=1$ take the analytic function
$$
 -\frac8{3\pi}\left[(z^2-1)^{3/2}-z^3+\tfrac32z\right].
$$
It tends to zero at infinity and its boundary imaginary part is $h_1$. Differentiate, rationalize and rescale. For the second compose with $-1/z$ using evenness of the boundary data. Its root is positive at $z=0$.

Put $z=r e^{i\theta}$, $x=\log(r/a)$, $p=r^2 U_a$ and $q=V_b$. Then
$$
 \begin{aligned}
 p&=\frac{4e^{-2i\theta}}{\pi(1+\sqrt{1-e^{-2x-2i\theta}})^2},&
 q&=\frac4{\pi(1+\sqrt{1-e^{2(x-L)+2i\theta}})^2},\\
 J(L)&=\int_{\mathbb R}\!\int_0^\pi \sin^2\theta
  \left[|p q|^2+2\{\operatorname{Re}(p\bar q)\}^2\right]\,d\theta\,dx .
 \end{aligned}
$$
Both square roots in this display use the principal branch. The factors $y^2\,r\,dr$ from (1) cancel the power $r^{-4}$ in the integrand after passage to log radius. This proves dependence on $L$ alone.

On $0\le x\le L$, $p=e^{-2i\theta}/\pi+O(e^{-2x})$ and $q=1/\pi+O(e^{-2(L-x)})$ uniformly. For example $1+\sqrt{1-w}$ has modulus at least one and rationalization gives the linear bound for $|w|\le1$. Both factors are bounded everywhere. For $x<0$, $p=O(e^{2x})$, and for $x>L$, $q=O(e^{-2(x-L)})$, by the large argument estimates and boundedness near the ends. Hence the two tails and the integrated interior error are bounded independently of $L$. In particular
$$
 J(L)=\frac L{\pi^4}\int_0^\pi \sin^2\theta(1+2\cos^2(2\theta))\,d\theta+O(1)
 =\frac L{\pi^3}+O(1). \tag{3}
$$

## 4. The contradiction

Fix $v>0$. If $B>0$, equations (2)–(3) give
$$
 M(v,v)M(u,u)-M(v,u)^2
 =-\frac{B^2}{\pi^6}u^2+O_v(u)\quad (u\to\infty).
$$
The diagonal entries are positive. Thus an explicit linear combination, $Q_a-[M(v,u)/M(v,v)] Q_b$, has negative reflected squared length for all sufficiently large $u$. This excludes every $B>0$, including the case of independent Gaussian background with the total covariance held fixed. Conversely $B=0$ forces $\nu=0$, and [42M](reflection-proof.md) proves positivity.

The leading term is a square of a correction. A theory retaining just one order of a perturbation series could have higher-order terms of this same size in the determinant. In this probability model the fourth moment in (2) is **exact**. This distinction matters for comparison with [interacting holographic calculations](bulknoise-protocol.md). The theorem uses a classical independently scattered field, finite fourth moments, linear coupling to exactly the first hyperbolic gradient and all probe widths. No general exclusion of non-Gaussian conformal theories or gravity follows.
