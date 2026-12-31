# 38F · The exact cost of forgetting the past

[Reader](memory.md) · [Literature](memory-protocol.md) · [Numerical tests](memory-check.md)

## 1. Which information is available?

Use the [33K real action coordinate](../ActionScale/overlap-proof.md) with action in units of $\hbar$. Let $D_+$ be the causal half derivative of multiplier $(i\omega)^{1/2}$, $D_-=D_+^*$ its reflected version. The physical signed mean field in these units is $v=D_+q$. The target match is $(u,q)$ with real $u$ supported on $[0,1]$. All intervals are measured in units of the template duration. The raw field is observed only in $I_L=(1-L,1)$ for $1\le L<\infty$. Assume no stored state or side information from earlier times.

Define the real subspace $S_L$ as the closed span of $D_-\eta$ for smooth $\eta$ compactly supported in $I_L$. Write $\Pi_L$ for its real orthogonal projection. Exact field data, as distributions, are equivalent to knowing $\Pi_L q$, since $(\eta,v)=(D_-\eta,q)$. This idealization allows arbitrary classical processing of known mean fields. It is not a joint quantum measurement of the field values.

Over the full action ball $\|q\|\le1$ the least worst-case squared error in a signed match is exactly
$$
e_L(u)=\|(I-\Pi_L)u\|^2. \tag{1}
$$
Projection attains this by returning $(\Pi_Lu,q)$. If $e_L>0$, the two unit labels $\pm(I-\Pi_L)u/\sqrt{e_L}$ have identical zero data and opposite target values. Thus even a nonlinear rule cannot improve on (1). For several matches with Euclidean loss, use the largest eigenvalue of the Gram matrix of the residuals. A unit right singular vector of the residual map and its negative give the same lower argument. These are statements on the action completion, with no field energy cap.

## 2. Why no finite start gives an exact binary rule either

The voltage weight for a target $u$ is
$$
\eta_u(s)=\pi^{-1/2}\int_{\max(s,0)}^1\frac{u(t)}{\sqrt{t-s}}\,dt,\quad s<1.
$$
Before zero it is analytic, tends to zero at minus infinity, and cannot be constant on any open interval unless $u=0$. Indeed expand far to the left in powers of $1/|s|$. All polynomial moments would vanish, and polynomials are dense. Consequently even before the start $1-L$ there are two smooth, equal-integral bumps whose difference $v$ pairs nontrivially with $\eta_u$. The resulting drive ends before observation, has finite field energy and zero integral. Thus $q=D_+^{-1}v$ has finite action, since the zero removes the low-frequency divergence. It can be scaled to any positive action budget. Yet $(u,q)\ne0$.

For a list containing that nonzero shape and a law $\alpha\exp[-\lambda\sum_j(u_j,q)^2]$ with $\alpha,\lambda>0$, this pulse and vacuum have different proposed probabilities. Every quantum measurement confined to the raw field interval, with a fixed independent initial apparatus, has identical probabilities. The restricted coherent states agree on every local field Weyl operator because the mean shift vanishes there and the covariance is unchanged. Their normal restrictions therefore agree on the generated algebra. This argument uses an explicit invisible drive, without treating a theorem about linear meters as a theorem about all effects.

For the binary law one can bound how well a classical processor with exact data could do. For orthonormal shapes let $e$ denote the largest residual Gram eigenvalue. The best uniform absolute probability error on the unit ball is at least $\alpha(1-e^{-\lambda e})/2$ by comparing zero with an invisible unit maximizer. Plugging the projected data into the rule gives error at most $2\alpha\lambda\sqrt e$, by contraction of both lists and the difference of squares. These are bounds. We do not claim a sharp quantum approximation or a sharp binary minimax rate.

## 3. The harmonic boundary problem

For the formula below take $u$ in $H^1$ with zero extension as above and set $h=D_+u$. Only $h$ on $[0,1]$ matters, as it vanishes earlier. Completing the square gives
$$
\|\Pi_Lu\|^2=\sup_{\eta\in C_c^\infty(I_L)}
\{2(h,\eta)-\|D_-\eta\|^2\}
=\int_0^1\int_0^1 h(s)G_L(s,t)h(t)\,ds\,dt . \tag{2}
$$
The quadratic cost is $\int|\omega||\widehat\eta(\omega)|^2d\omega$ with unitary Fourier transform. It equals the least integral of the squared gradient over the upper half-plane with trace $\eta$ by harmonic extension. The edge is held at zero outside $I_L$. The maximizing trace solves $|D|\eta=h$ **inside** with this exterior constraint, where $|D|$ has multiplier $|\omega|$. The form on the finite interval is coercive. For example the exterior part of the fractional difference integral alone controls the $L^2$ norm by a constant times $1/L$. Thus the inverse Green formula applies by density also for $L^2$ loads.

The [known Cauchy Green function](memory-protocol.md) in distances $x=1-s$, $y=1-t$ from the right edge is
$$
G_L(s,t)=\frac1\pi\log\left|
\frac{\sqrt{x(L-y)}+\sqrt{y(L-x)}}{\sqrt{x(L-y)}-\sqrt{y(L-x)}}
\right|.
$$
For a direct normalization check, parameterize the interval by $t=1-L(1-\cos\theta)/2$, $0<\theta<\pi$. The zero-extended weights $\sin(n\theta)$ have form Gram matrix $\pi n/2$ on the diagonal and zero elsewhere by the [weighted polynomial identity](memory-protocol.md). Summing $2\sin(n\theta)\sin(n\phi)/(\pi n)$ gives the same logarithm. This is an angle coordinate, not an ordinary time sine expansion.

As $L\to\infty$, $G_\infty$ replaces $\sqrt{x(L-y)},\sqrt{y(L-x)}$ in that ratio by $\sqrt x,\sqrt y$. The quadratic form becomes $\|u\|^2$. This follows either by [33K density](../ActionScale/overlap-proof.md) and convergence of the kernels or by integrating the product of the two causal kernels over their common output times. The relevant identity is
$$
G_\infty(s,t)=\frac1\pi\int_{\max(s,t)}^1\frac{dz}{\sqrt{(z-s)(z-t)}},\qquad
D_+^{-1}h=u .
$$
Thus (1) equals the quadratic form of $G_\infty-G_L$. The logarithmic diagonal singularities cancel.

## 4. The missing information is a sum of squared moments

Set $w_L(t)=\sqrt{1-t}/(\sqrt L+\sqrt{L-1+t})$. Substituting $\sqrt{x/L}=\sin A$, $\sqrt{y/L}=\sin B$ gives
$$
G_\infty-G_L=\frac{2}{\pi}\log\frac{\cos((A-B)/2)}{\cos((A+B)/2)}
=\frac4\pi\operatorname{atanh}(w_L(s)w_L(t)).
$$
Consequently
$$
\boxed{e_L(u)=\frac4\pi\sum_{j=0}^\infty
\frac{\left(\int_0^1 h(t)w_L(t)^{2j+1}\,dt\right)^2}{2j+1}.} \tag{3}
$$
For $L>1$ convergence is uniform in the kernel. At $L=1$ a logarithmic corner remains, square integrable on the unit square. Domination after multiplying by $|h(s)h(t)|$ justifies integration. Cross entries use products of the two moments. The formula is nonnegative and avoids subtracting two nearly equal energies.

For large $L$, put $z=\sqrt{1-t}$. Uniformly $w_L=z/(2\sqrt L)+z^3/(8L^{3/2})+O(L^{-5/2})$. The right half derivative of $(1-t)_+^\beta$ is $\Gamma(\beta+1)(1-t)_+^{\beta-1/2}/\Gamma(\beta+1/2)$ for the positive exponents used here. This also follows by a beta integral on $[0,1]$ since $u$ vanishes earlier. Therefore
$$
\int h z=\tfrac{\sqrt\pi}{2}\int u,\qquad
\int h z^3=\tfrac{3\sqrt\pi}{4}\int(1-t)u.
$$
Substitution into (3) yields
$$
e_L(u)=\frac{(\int u)^2}{4L}+O(L^{-2}).
$$
When $\int u=0$, the first and third powers of $w_L$ both contribute at order $L^{-3}$,
$$
\boxed{e_L(u)=\frac{3}{64L^3}\left(\int_0^1(1-t)u(t)\,dt\right)^2+O(L^{-4}).} \tag{4}
$$
All higher powers together have the stated remainder by the geometric bound on $w_L$. For the normalized arch $\sqrt{30}t(1-t)$ the first coefficient is $5/24$. For the normalized odd partner $\sqrt{840}(t-1/2)t(1-t)$ the cubic coefficient is $7/2560$. If more moments cancel, (4) remains an upper estimate. A fixed finite number of cancellations does not defeat §2.

## 5. Scope

The signed observation error is deterministic. A single best quadrature can also be read as a noisy quantum observable with variance $\|\Pi_Lu\|^2$ and mean $2(\Pi_Lu,q)$ in the [33K convention](../ActionScale/overlap-proof.md). Measuring several noncommuting optimal quadratures simultaneously requires a further measurement model. The memory condition is on earlier raw field access. A receiver that stores the relevant state before opening the reporting gate violates the fresh-start premise. Nothing here limits all forms of optical storage or implies a new physical bulk.
