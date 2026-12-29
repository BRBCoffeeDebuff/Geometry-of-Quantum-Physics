# 38I · Why a long sequence cannot be exactly independent

[Reader](windows.md) · [Prior work](windows-protocol.md) · [Joint electronics](windows-joint.md) · [Checks](windows-check.md)

## 1. A short general obstruction

Let $B$ be a self-adjoint effect supported in a bounded interval of length $L$. Its translates are $B_d=U(d)BU(d)^*$, with $U(d)=e^{idH}$ a strongly continuous group. Assume

* $H\ge0$, $U(d)\Omega=\Omega$ and $\Omega$ separates the local algebra, meaning that a local bounded operator annihilating $\Omega$ is zero.
* $[B,B_d]=0$ for $|d|>L$. For these delays the joint blank probability is $\langle\Omega,B B_d\Omega\rangle$. This holds for separate local couplings with fresh independent auxiliaries. For example summing $K_j^* B_d K_j$ over local blank Kraus operators gives $B B_d$ when all commute with $B_d$ and $\sum K_j^*K_j=B$.

**Claim.** If these vacuum bits are independent along any unbounded sequence of positive delays, $B$ is a constant multiple of the identity. In particular this rules out independent, identically translated informative bits at every multiple of a fixed period longer than $L$.

Write $p=\langle\Omega,B\Omega\rangle$, $\psi=(B-pI)\Omega$. The connected correlation on the real line is the boundary value of
$$
F(z)=\langle\psi,e^{izH}\psi\rangle,\qquad \operatorname{Im}z>0.
$$
The spectral theorem makes this analytic, bounded by $\|\psi\|^2$ and continuous up to the boundary. On either real ray outside $[-L,L]$ it is real, by commutation and self-adjointness. Schwarz reflection extends it to $\mathbb C\setminus[-L,L]$ with the same bound. Thus $F(1/w)$ has a removable singularity at zero. An unbounded set of independent delays gives zeros accumulating there. Analytic uniqueness makes $F$ identically zero. Taking the limit from above at zero gives $\|\psi\|^2=0$. Separation gives $B=pI$. A fixed noisy coin is indeed possible.

Equivalently, for a nonconstant event the far tail has an eventually fixed sign and a convergent expansion in even inverse powers of delay. Evenness follows from $F(-d)=\overline{F(d)}$ and reality there. The constant term is the zero-energy mass by taking $z$ up the imaginary axis. It vanishes for a unique vacuum. This application of [standard cluster arguments](windows-protocol.md) supplies no uniform lower bound on the size of the residual at a laboratory delay. For example, mixing the meter with a fixed coin scales the connected correlation by the square of the active fraction.

**Scope.** Bounded interval locality here is on the coordinate of a single chiral current. Two observations at the same point separated in laboratory time in an arbitrary field theory need not commute. Positivity refers to translations of the whole field, not a generator measured from a carrier. The sign of $d$ may be reversed if one uses the other Fourier convention. A white-noise envelope with a two-sided detuning spectrum need not satisfy this premise. Without a separating vacuum a nonconstant effect could be certain on vacuum. If devices share memory or cooperate in assigning the pair, the product formula for the effect needs proof. If each trial uses an independent copy, the same translation argument on one vacuum is unavailable. For the chiral net separation is the usual Reeh–Schlieder property, see the [screen](windows-protocol.md). In the coherent representation one can also use causality and the density of future displacements as in [38C §2](blank-proof.md). A local $B$ commutes with displacements of action labels strictly to its future, since their causal field shift there has no support on the gate. Those displaced vacua span a dense complex subspace.

## 2. One real shape in each gate

Use the [38F field normalization](memory-proof.md). In units of one window half-width let $\eta_i$ be real weights of disjoint support, with finite, nonzero form norm. Use smooth compact supports or the form limit of such weights, with a positive gap. With unitary Fourier convention put
$$
E_i=\|D_-\eta_i\|^2=\int |\omega|\,|\widehat\eta_i(\omega)|^2 d\omega,\qquad
u_i=D_-\eta_i/\sqrt{E_i}.
$$
The current reading $X_i=X_{u_i}$ has coherent mean $m_i=2(\eta_i,D_+q)/\sqrt{E_i}$ and variance one. The standardized means and correlations are dimensionless. With $J$ of multiplier $-i\,\mathrm{sgn}\,\omega$,
$$
(Ju_1,u_2)=\frac{\int\eta_1(t)\eta_2'(t)\,dt}{\sqrt{E_1E_2}}=0,\qquad
\rho=(u_1,u_2)=-\frac1{\pi\sqrt{E_1E_2}}\iint\frac{\eta_1(t)\eta_2(s)}{(t-s)^2}\,dt\,ds . \tag{1}
$$
The second equality follows by polarizing the form
$$
E(\eta)=\frac1{2\pi}\iint\frac{(\eta(t)-\eta(s))^2}{(t-s)^2}\,dt\,ds .
$$
For the normalization, integrate the squared Fourier difference over offsets using $\int_{\mathbb R}(1-\cos(\omega t))\,dt/t^2=\pi|\omega|$. Equivalently the minimizing filling in the upper half-plane has transform $e^{-y|\omega|}\widehat\eta(\omega)$ at height $y$. Integration of both squared derivatives gives $E$. Every other finite-energy filling with the same trace adds the nonnegative energy of a zero-trace difference by integration by parts. Polarization now gives (1) as the cosine between the two interior gradients. Neither gradient is confined above its own window. Strict $|\rho|<1$ follows from injectivity on compact weights and linear independence.

The Weyl groups commute by the first identity, so there is a joint quadrature measurement. Every real combination has the coherent Gaussian law with variance given by its squared norm. Thus the joint reading is normal with mean $m$ and covariance $R$ of diagonal ones and off-diagonal $\rho$. Any pair of means is possible since $R$ is invertible.

Write $s_i=\lambda_i/(2-\lambda_i)$, $0<\lambda_i\le1$, $0<b_i\le1$. Accept blank on a reading $z_i$ with probability $b_i e^{-s_i z_i^2/2}$. These are the [38D single-direction effects](filters-proof.md). The marginal probabilities are
$$
p_i=b_i\sqrt{1-\lambda_i/2}\,\exp(-\lambda_i m_i^2/4).
$$
Independent randomizers give the product of the two **effects**. Completing the normal square with $S=\mathrm{diag}(s_i)$ gives
$$
P_{BB}=\frac{b_1 b_2}{\sqrt{\det(I+RS)}}\exp\left[-\tfrac12 m^T(S^{-1}+R)^{-1}m\right].\tag{2}
$$
The other three entries are $p_1-P_{BB}$, $p_2-P_{BB}$ and $1-p_1-p_2+P_{BB}$. At zero means the ratio to $p_1p_2$ is $(1-\rho^2\lambda_1\lambda_2/4)^{-1/2}$. Consequently for two active effects independence on every coherent input holds exactly when $\rho=0$. A zero gain, a never-blank meter or a constant coin removes a test direction. A sign change of just one mean probes a term linear in $\rho$, whereas the vacuum excess starts at order $\rho^2$.

## 3. Isolated cancellations

For a nonzero compact real weight $\eta$ and its translate by $d$, let $M_j=\int t^j\eta(t)dt$ and let $k$ be the first nonzero moment. Such a moment exists by density of polynomials. Expand $(d+s-t)^{-2}$ in the absolutely convergent binomial series for $d$ larger than the support diameter. All odd powers of $s-t$ integrate to zero. The first surviving term gives
$$
\rho(d)=\frac{(-1)^{k+1}(2k+1){2k\choose k}M_k^2}{\pi E(\eta)d^{2k+2}}+O(d^{-2k-4}).
$$
For $f=1-t^2$ and $g=tf$ on $(-1,1)$ extended by zero, the form gives $E_f=4/\pi$, $E_g=4/(3\pi)$. Indeed the double integrals over the square are $8/3$ and $8/5$ and the outside pairs add $16/3$ and $16/15$. The leading correlations are $-4/(9d^2)$ and $8/(25d^4)$. For $d>2$ the even correlation is negative by (1). The odd one is positive by the expansion since its odd moments are positive and even moments vanish. The even and odd weights are orthogonal in the form, and opposite mixed terms cancel for a translated copy by reflection. At a chosen $d_0$ use a weight proportional to
$$
f/\sqrt{E_f}+\sqrt{-\rho_f(d_0)/\rho_g(d_0)}\,g/\sqrt{E_g}.
$$
Its correlation is exactly zero there. Its mean integral is nonzero, so a negative tail returns. A single pair can therefore pass the product test perfectly. The same fixed detector cannot generate an independent stream by choosing that clock period.

[37O](joint-proof.md) postulates independent reset copies at reduced power with identical vector laws. It does not postulate independent ports on one copy. This calculation excludes an inference about time subdivision. It leaves the conditional count theorem intact.
