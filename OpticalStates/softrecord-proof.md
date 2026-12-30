# A simple alternating spectrum for a projected logarithmic kernel

30 December 2026 · [Physical explanation](softrecord.md) · [Precedents and scope](softrecord-protocol.md) · [Certified constants](softrecord-check.md)

## 1. The one-dimensional theorem

Let $I=(0,1)$, $m\ge1$ an integer, and $H_m$ the real $L^2(I)$ subspace orthogonal to polynomials of degree below $m$. Work first with scalar functions, extended by zero outside $I$. Let $P_m$ denote orthogonal projection onto $H_m$. Define
$$
 (Kf)(x)=-\frac1\pi\int_I\log|x-y| f(y)\,dy,\qquad
 A_m=P_m K|_{H_m}.
$$
Reflection means $x\mapsto 1-x$. Call the parity $(-1)^m$ first and $(-1)^{m+1}$ second. Write $\alpha_j,\beta_j$ for the positive eigenvalues of the two restrictions respectively, each in decreasing order with multiplicity, starting at 1.

**Theorem.** For every $j\ge1$,
$$
 \alpha_j>\beta_j>\alpha_{j+1}.
$$
In particular the whole spectrum away from zero is simple. Each eigenfunction has an $H^1(I)$ representative whose two endpoint magnitudes equal its $L^2(I)$ norm. The largest eigenvalue $C_m$ is the sharp quadratic-form constant on $H_m$. In fact $C_{m+1}=\beta_1<C_m$.

### Proof by integration

The kernel is real symmetric and square integrable on the square. Reflection preserves the moment constraints and commutes with $K$. For the Fourier transform $\hat f(\omega)=\int_I e^{-i\omega x}f(x)dx$ the mean-zero condition gives
$$
 \langle f,A_m f\rangle=\int_0^\infty|\hat f(\omega)|^2\frac{d\omega}{\pi\omega}. \tag{1}
$$
Indeed subtract $\cos\omega$ from $\cos(\omega(x-y))$ in the exponentially regularized cosine integral. The subtraction vanishes in the quadratic form. With regulator $e^{-\epsilon\omega}$ the integrated kernel is $\log[(1+\epsilon^2)/((x-y)^2+\epsilon^2)]/(2\pi)$. It tends in $L^2$ of the square to the displayed kernel. Monotone convergence on the Fourier side gives (1). The integrand is integrable near zero since $\hat f=O(\omega)$, and at infinity by Plancherel. Strict positivity on nonzero vectors and compactness give infinitely many positive eigenvalues in both parities.

Write $Jf(x)=\int_0^x f(t)dt$ in this note only. Both ends vanish. This integration operation is distinct from the quarter-turn operator. If $f\in H_{m+1}$ then $Jf\in H_m$ by integration by parts. Integration flips reflection parity and is injective. For every nonzero such $f$ we have the **strict** comparison
$$
 \frac{\langle Jf,A_m Jf\rangle}{\|Jf\|^2}>
 \frac{\langle f,A_m f\rangle}{\|f\|^2}. \tag{2}
$$
To prove it, normalize $|\hat f|^2d\omega$ on the positive half-line to a probability measure. Set $Z=1/\omega$. The two ratios are $\mathbb E Z^3/\mathbb E Z^2$ and $\mathbb E Z$. They are finite since $f$ has both zero mean and zero first moment. The covariance of $Z$ and $Z^2$ is strictly positive by averaging $(Z-Z')(Z^2-Z'^2)/2$ over independent copies. A nonzero $L^2$ function cannot have power supported at a single frequency.

The second parity in $H_m$ belongs to $H_{m+1}$ since the extra moment against $(x-1/2)^m$ vanishes by symmetry. Integrate the span of its first $j$ eigenfunctions. This produces a $j$-dimensional subspace of the first parity with every quotient strictly above $\beta_j$. The minimum on its unit sphere is attained by finite dimensionality. The max-min principle gives $\alpha_j>\beta_j$.

Conversely take the first $j+1$ eigenfunctions of the first parity and impose the one additional moment. The kernel of this condition in their span has dimension at least $j$. Integrating a $j$-dimensional subspace gives $\beta_j>\alpha_{j+1}$ by exactly (2). This proves strict interlacing, without assuming simplicity. Finally the first parity of $H_{m+1}$ is precisely the unchanged second parity subspace of $H_m$, proving the last claim.

### Independent endpoint proof of simplicity

Take any real eigenvector $f$ of positive eigenvalue $\lambda$. Then $Kf=\lambda f+p$ on $I$ for a polynomial of degree below $m$. The derivative of $Kf$ is the negative Hilbert transform of the zero extension, restricted to $I$. It is in $L^2$ by the Fourier multiplier bound, so $f\in H^1(I)$. Put $B=(d/dx)K$. This operator is skew on the interval, by zero extension and restriction. Its commutator satisfies
$$
 x Bf-B(x f)=-\pi^{-1}\int_I f=0
$$
by cancellation of the principal-value singularity. Hence both $\langle f,Bf\rangle$ and $\langle xf,Bf\rangle$ vanish. In the differentiated eigenequation $p'$ and $xp'$ are orthogonal to $f$. Integration by parts gives
$$
 0=\tfrac{\lambda}{2}(f(1)^2-f(0)^2),\qquad
 0=\tfrac{\lambda}{2}(f(1)^2-\|f\|^2).
$$
Thus evaluation at one endpoint is injective on every eigenspace, proving simplicity over the reals and, by the real kernel, over the complex numbers. The strict comparison (2) also explains parity order. Degeneracy from using several independent polarizations or disjoint channels is outside the scalar simplicity statement.

## 2. Exact scope of the mixed boundary problem

[Grebenkov, §3, (3.3) and (3.15)–(3.18)](https://arxiv.org/pdf/2409.00213#page=17) studies the auxiliary **two-dimensional half-plane with one Steklov interval** $(-1,1)$ and Neumann condition elsewhere. The symmetric correction in (3.16) is a sum of a function of each variable and a constant. It vanishes after both mean-zero projections. In the normalization there, the nonconstant boundary eigenvalues are reciprocals of the projected kernel eigenvalues on $(-1,1)$. This latter operator is unitarily equivalent to $2 A_1$ by rescaling the interval, as the added constant in the logarithm drops out. Thus for $\lambda_j(A_1)$ in decreasing order
$$
 \widehat\mu_j=\frac{1}{2\lambda_j(A_1)},\quad j=1,2,\ldots .
$$
They are strictly increasing and their boundary traces alternate antisymmetric, symmetric, starting with the first nonconstant mode.

One can verify the identification directly in the finite-Dirichlet-energy formulation. A harmonic field with outward Neumann data $g$ supported on the interval and of mean zero has the potential
$$
 V(x,y)=-\frac1\pi\int_{-1}^1\log\sqrt{(x-u)^2+y^2}\,g(u)\,du+c,\qquad y>0 .
$$
Its negative vertical derivative is the Poisson extension of $g$, with limiting outward flux $g$. Its Dirichlet energy is finite by (1) or by Fourier transformation. It tends to a constant at infinity. The homogeneous Neumann ambiguity is a constant by even reflection and finite gradient energy. Conversely nonzero mean compact flux gives infinite energy by the zero-frequency integral, or by the flux through large semicircles. For a positive Steklov eigenvalue $\mu$, $g=\mu V(\cdot,0)$ on the interval, so the interval trace is mean zero. The constant is fixed by this requirement and the projected kernel eigenproblem follows in both directions. For $\mu=0$ the only fields are constants. The formulation excludes extra point sources at the ends.

This addresses the simplicity question flagged after (3.18) **for that interval operator**. It says nothing about a three-dimensional disk, general bounded water domains, multiple windows or the shape corrections to a small physical target. The cited preprint and search are documented in the [protocol](softrecord-protocol.md). The proof is offered for checking without a claim of priority.

## 3. Consequence for a finite radiation history

Use real difference wave $v$ of two energy-normalized field histories supported on an interval of length $T>0$, $E_\Delta=\int v^2 dt$. The energy of a difference can be four times that of either of two opposite signals. Let $b>0$ be the assumed action per quantum, conventionally $\hbar$. If the first $m$ moments vanish starting at order zero, scaling (1) gives the sharp result
$$
 \mathcal A(v)=\int_0^\infty|\widehat v(\omega)|^2\,\frac{d\omega}{\pi\omega}
 \ \le\ C_m T E_\Delta . \tag{3}
$$
This is the [minimum harmonic extension energy](../ActionScale/boundary-proof.md) of the primitive. Time has units of seconds and (3) has units of action. Any shorter pulse can be zero-padded. Independent orthogonal channels sum if the moment constraints apply to each. The optimal scalar waveform is unique up to normalization at fixed support, with time reversal equivalent to a sign. Imposing smooth switch-on and switch-off can preclude equality by the endpoint theorem. The supremum survives since compact smooth functions are dense, with moment corrections using $m$ fixed smooth bumps around distinct interior points and an invertible moment matrix.

For a balanced coherent alternative, identical other outputs and perfect recombination, the [standard overlap](https://arxiv.org/pdf/2301.00026#page=4) gives fringe visibility and the equal-prior minimum error of distinguishing the radiation alone,
$$
 V=e^{-\mathcal A/(2b)}\ge e^{-C_m T E_\Delta/(2b)},\qquad
 P_{\rm err}=\tfrac12(1-\sqrt{1-V^2}).
$$
The latter follows by diagonalizing the difference of two rank-one projections on their span. A sharply time-supported **real mean field** need not have a time-supported positive-frequency part. This estimate permits a measurement on all radiated modes at any later time. Any limited receiver can only increase the discrimination error. It does not bound orthogonal records already written in matter, spontaneous collapse, or arbitrary noncoherent radiation.

The [exact radiative point-charge moments](../Receivers/memory-proof.md) give zero area in each direction for equal initial and final rest. Returning also to the starting position cancels the first moment. The same cancellations apply to the difference of two branches with these conditions. One must use a common retarded-time support bound per direction. Additional source restrictions may lower the maximum below (3).

For compact $v$ with $\int v=A\ne0$, a low-frequency cutoff $\epsilon$ gives $\mathcal A_\epsilon=|A|^2\log(1/(\epsilon T))/\pi+O(1)$ as $\epsilon\downarrow0$. This is the standard infrared obstruction. The displacement then fails to lie in the ordinary one-particle Hilbert space. Normalized vectors for both branches in a single vacuum Fock representation and an ordinary perfect record accessible in finite time do not follow from that formal limit. Noise, dressing, initial fields and asymptotic motion need separate treatment.
