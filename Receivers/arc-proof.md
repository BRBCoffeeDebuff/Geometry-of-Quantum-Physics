# 32R · A short-arc law for the charged source

[Physical question](arc.md) · [Precedents and protocol](arc-protocol.md) · [Single-quantum projection](orbital-proof.md)

## What is being optimized?

Take one normalized electron orbital $\psi=(\psi_0,\psi_1,\ldots)$ above the original sea. Only the component with exactly one density quantum is allowed to score. Its unnormalized harmonic amplitudes are $c_m=\psi_m/\sqrt m$ for $m\ge1$. Hence $f(z)=\sum c_m z^m$ obeys $f(0)=0$ and

$$
\frac1\pi\int_D |f'(z)|^2dA=\sum_{m\ge1}m|c_m|^2\le1.
$$

Conversely every such analytic function comes from an allowed orbital, putting any unused norm at level zero. The boundary value exists in mean square by Parseval. This disk represents a **projected amplitude**, unlike the voltage phase disk in [32O](leviton-proof.md). Its derivative cost is the normalization of the input, not the energy supplied to the apparatus.

Write $I$ for an arc of normalized length $a$, $0<a\le1$, and $d\sigma=d\theta/(2\pi)$. A canonical clock on the one-quantum sector gives

$$
p_I(\psi)=\int_I |f(e^{-i\theta})|^2d\sigma,\qquad
\Lambda(a)=\sup_\psi p_I(\psi).
$$

Gate position changes the optimal phases but leaves the supremum invariant. No conditioning on a single output occurs. Integrating over the whole circle gives $P_1$, at most one. Only the fundamental can attain one at full width.

Define $R$ as synthesis into $L^2(I,d\sigma)$ from the positive-index orbital amplitudes by these weighted harmonics. It is compact because the diagonal weights tend to zero. For a centered gate

$$
\Lambda(a)=\|R^\dagger R\|,\qquad
(R^\dagger R)_{mn}=\frac{a\,\mathrm{sinc}(\pi a(m-n))}{\sqrt{mn}},
\quad \mathrm{sinc}(x)=\sin(x)/x .
$$

The top eigenvector exists. If $v$ is normalized and $RR^\dagger v=\Lambda v$, the optimal orbital is $R^\dagger v/\sqrt\Lambda$. Parseval applied to $v$ extended by zero shows $\sum m|\psi_m|^2\le1/\Lambda$. Thus every positive width permits a finite mean preparation energy at the optimum, bounded by $\hbar\Omega(1/2+1/\Lambda)$. This bound alone is not uniform in the desired resolution.

## Changing the clock

Assume time-translation covariance on this ladder with a normalized time report, or a covariant time report with misses. The matrix measure in the energy basis has entries $C_{mn} e^{i(m-n)\theta}d\sigma$. Indeed removing the prescribed harmonic leaves a rotation-invariant measure. Testing positivity on every finite block implies $C\ge0$, and normalization or losses give $C_{mm}\le1$. This is the usual phase observable construction. Write $C_{mn}=\langle u_m,u_n\rangle$ in an auxiliary Hilbert space with $\|u_m\|\le1$. The time score now integrates the norm squared of the vector sum $\sum c_m e^{-im\theta}u_m$. Expand in an orthonormal auxiliary basis. Applying the scalar bound to each component and adding gives

$$
p_I^C\le\Lambda(a)\sum_m|\psi_m|^2\|u_m\|^2\le\Lambda(a).
$$

The canonical clock uses identical unit vectors and attains the optimum over allowed orbitals. This is a joint optimum. For a fixed suboptimal orbital another clock can help. Mixtures of input orbitals cannot exceed the bound. A clock that always reports the center of the gate violates covariance and can score one for the fundamental. A counter that mislabels multiple quanta as one breaks the sector assumption. Both are genuine failure cases.

## Two representations with controlled truncation

Compute instead on the time window. The nonzero spectra of $RR^\dagger$ and $R^\dagger R$ coincide. The first has kernel

$$
K(\theta,\varphi)=\sum_{m=1}^\infty\frac{e^{-im(\theta-\varphi)}}m
=-\log(1-e^{-i(\theta-\varphi)}).
$$

The series converges as an $L^2$ kernel, with the branch fixed by radial approach. For the first $N$ harmonics let the largest eigenvalue be $\Lambda_N$. The discarded time operator is positive with norm at most $1/(N+1)$ by Parseval on the zero extension. Consequently $\Lambda_N\le\Lambda\le\Lambda_N+1/(N+1)$. This operator tail bound requires no trace of the kernel on its singular diagonal.

Rescale the arc to $[0,1]$, putting $u=x-y$, $L=\log(1/(2\pi a))$ and $P$ the orthogonal projection onto constants there. Then

$$
\frac{\Lambda(a)}a=\lambda_{\max}(LP+B+E_a),
$$

$$
B(x,y)=-\log|u|-\frac{i\pi}{2}\operatorname{sgn}u,\qquad
E_a(x,y)=-\log\frac{\sin(\pi au)}{\pi au}+i\pi au .
$$

These are Hermitian kernels. The correction has operator norm $O(a)$ by its Hilbert–Schmidt norm as $a\downarrow0$. The imaginary term in $B$ comes from keeping only positive frequencies. Replacing it by zero and dropping the imaginary correction gives a different operator.

## The next terms

Write $e(x)=1$, $Q=1-P$, $b=\langle e,Be\rangle$, $w=QBe$, $D=QBQ$ on the orthogonal complement. Direct integration yields

$$
(Be)(x)=1-x\log x-(1-x)\log(1-x)-i\pi(x-1/2),
\quad b=3/2.
$$

The squared real fluctuation is $7/12-\pi^2/18$. To check, $\int_0^1 x^2\log^2x\,dx=2/27$ and $\int_0^1 x(1-x)\log x\log(1-x)dx=37/108-\pi^2/36$ by differentiating the beta integral in both arguments at $(2,2)$. The squared imaginary fluctuation is $\pi^2/12$. Thus

$$
c=\|w\|^2=\frac7{12}+\frac{\pi^2}{36}.
$$

For large $L$, the largest eigenvalue $\lambda$ of $LP+B$ is $L+O(1)$ by the bounded perturbation inequality. It exceeds $\|D\|$, so its eigenvector has nonzero constant component. Eliminate the orthogonal component to get

$$
\lambda=L+b+\langle w,(\lambda-D)^{-1}w\rangle.
$$

The resolvent is $L^{-1}I+O(L^{-2})$ in norm by a geometric expansion. Restoring the $O(a)$ perturbation gives the conditional asymptotic law

$$
\boxed{\Lambda(a)=a\left[L+\frac32+
\left(\frac7{12}+\frac{\pi^2}{36}\right)\frac1L+
O(L^{-2})\right],\quad a\downarrow0.}
$$

The small-width expansion is not a fitting formula at $1/16$. In particular $L$ should be large. Dropping the imaginary part preserves $L+3/2$ and subtracts $\pi^2/12$ from the coefficient of $1/L$, a sensitive numerical control.

## A finite-width ceiling without eigensolver error

Take $a=1/16$. The Hilbert–Schmidt norm squared of $B$ is $7/2+\pi^2/4$, using $2\int_0^1(1-t)\log^2t\,dt=7/2$. Subtract the constant block and the two off-diagonal blocks. Then

$$
\|D\|\le\sqrt{7/2+\pi^2/4-b^2-2c}<1.43.
$$

Also $\|w\|<.93$, $L+b<2.44$. The quadratic form of $LP+B$ on a unit vector is bounded above by that of the two by two matrix with diagonals 2.44 and 1.43 and off-diagonal .93 on the lengths of its two components. Its largest eigenvalue is below 3. The real correction has magnitude at most $-\log(1-\pi^2/1536)<.007$ by $\sin t/t\ge1-t^2/6$. The imaginary correction has Hilbert–Schmidt norm $\pi/(16\sqrt6)<.081$. Hence

$$
\Lambda(1/16)<(3+.007+.081)/16=.193<.194.
$$

We use .194 as a rounded conservative cap. These coarse inequalities can be checked with $3.14<\pi<22/7$, the exponential series and $-\log(1-s)\le s/(1-s)$. The analytic cap is independent of any plotted data.
