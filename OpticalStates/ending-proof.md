# 39L · Finite-time completion in the optical action norm

[Reader](ending.md) · [Attribution and fixed comparison](ending-protocol.md) · [Computations](ending-check.md)

## 1. Data and conclusions

Write the measured past as $v(-a)=h(a)$ for $0<a<P$, with $h$ real and bounded. Complete on $0<x<D$ by a real $L^2$ density $w(x)$. Set the field to zero elsewhere and require $\int v=0$, counting both pieces. Time is physical. $v$ has units $\sqrt{\rm power}$. Use [33G normalization](../ActionScale/boundary-proof.md)
$$
\mathcal A(v)=\frac1{2\pi}\int_{\mathbb R}\frac{|\widehat v(\omega)|^2}{|\omega|}\,d\omega,\qquad
\widehat v(\omega)=\int v(t)e^{-i\omega t}\,dt .
$$
This is a positive squared distance to the blank waveform in action units, distinct from the relativistic field Lagrangian. Denote the infimum over completions by $C_D$. Write $C_\infty$ for [33H](../ActionScale/credit-proof.md) at the present cut.

Define two signed areas with units $\sqrt{\rm action}$,
$$
L_D=\int_0^P h(a)\sqrt{(D+a)/a}\,da,\qquad
R_D=\int_0^P h(a)\sqrt{a/(D+a)}\,da .
$$

**Result.** The finite deadline adds a nonnegative quantity with an explicit derivative,
$$
\boxed{C_D=C_\infty+\frac1\pi\int_D^\infty R_u^2\frac{du}{u},\qquad
 \frac{dC_D}{dD}=-\frac{R_D^2}{\pi D}.}
$$
For a nonzero past, every positive extension of a finite deadline strictly lowers the infimum, even though its derivative can vanish at an individual deadline. A finite-energy minimizing tail exists exactly when **both** $L_D=0$ and $R_D=0$. The formal optimal tail and the Green kernel are classical [interval harmonic measure and potential theory](ending-protocol.md). We derive them for the measured signal and audit the energy requirement.

## 2. Send the last time to infinity

Use the fractional linear map $u=\phi(t)=Dt/(D-t)$, and transport the signed measure $\tilde v(u)\,du=v(t)\,dt$. The past at age $a$ now has age $r(a)=Da/(D+a)$. The return interval maps onto $(0,\infty)$. Earlier times outside the measured past have zero density. The transformation simply reparametrizes the primitive of the field.

The action is invariant. Indeed the [logarithmic formula](../Receivers/memory-sky.md) is
$$
\mathcal A(v)=-\frac1\pi\iint v(t)v(z)\log(|t-z|/t_0)\,dt\,dz
$$
for any reference time $t_0>0$. Since $|\phi(t)-\phi(z)|=D^2|t-z|/[(D-t)(D-z)]$, the additional logarithms are sums of one-variable terms and integrate to zero. Equivalently this change of clock preserves the upper half-plane and the two-dimensional Dirichlet integral. For rigor, on a compact interval the formula extends to zero-mass $L^p$ densities for any $p>1$ by smooth approximation. The log kernel belongs to every finite $L^q$ there, so the quadratic forms on approximants converge, including on their differences. Their Fourier transforms converge pointwise by $L^1$ convergence and in the weighted norm by this Cauchy property, giving the stated equality. Approximate at the deadline by first cutting away an endpoint strip and restoring the signed area with a fixed interior bump. The transformed approximants converge in $L^1$ and the same weighted-norm argument proves invariance even at the pole.

For admissible $w$, the transformed field has finite ordinary energy since its energy integral is $\int |v(t)|^2(D-t)^2/D^2\,dt$. Thus [33H](../ActionScale/credit-proof.md) gives a lower bound from the transformed past alone. In the transformed clock let
$$
q(u)=\frac1{\sqrt\pi}\int_{-\infty}^u\frac{\tilde v(z)}{\sqrt{u-z}}\,dz.
$$
The action is $\|q\|_2^2$. Its infimum without the old energy constraint is the integral up to zero. To attain it in the transformed action space the future $q$ must vanish.

## 3. The unique candidate and its two ends

By the inverse half-integral in 33H, set $q$ equal to zero on the future and differentiate its half integral. For $u>0$ the required density is
$$
\tilde w_*(u)=-\frac{1}{\pi\sqrt u}\int_0^P h(a)
        \frac{\sqrt{r(a)}}{u+r(a)}\,da .
$$
For example, for one source at age $r$ the integral in the inversion is proportional to $\int_0^r dz/[\sqrt{r-z}(u+z)^{3/2}]=2\sqrt r/[\sqrt u(u+r)]$. Absolute integrability justifies superposition. Transforming back yields
$$
w_*(x)=-\frac{1}{\pi\sqrt{x(D-x)}}\int_0^P h(a)
 \frac{\sqrt{a(D+a)}}{x+a}\,da,\qquad 0<x<D.
$$
Every positive unit of past area contributes one negative unit, since $\int_0^D dx/[(x+a)\sqrt{x(D-x)}]=\pi/\sqrt{a(D+a)}$ by $x=D\sin^2\theta$. This is also the negative of the exterior interval hitting density in [Profeta and Simon, Theorem A(b)](https://arxiv.org/pdf/1501.03926#page=2) integrated against the measured past.

The numerator integral tends to $L_D$ at zero with error $O(\sqrt x)$, by bounding $x\int_0^P da/[\sqrt a(x+a)]$. At $D$ it tends to $R_D$ with error $O(D-x)$ by a bounded derivative near that endpoint. Hence
$$
w_*(x)=-\frac{L_D}{\pi\sqrt{D x}}+O(1),\qquad
w_*(D-x)=-\frac{R_D}{\pi\sqrt{D x}}+O(\sqrt x)
\quad(x\downarrow0).
$$
The tail is in $L^p$ for $1<p<2$. Its square is integrable exactly under the two stated conditions. Cutting off strips of width $\epsilon$ at both ends costs
$(L_D^2+R_D^2)\log(D/\epsilon)/(\pi^2D)+O(1)$ in the retained tail's **energy**. The coefficient has energy units.

This formal zero-future solution attains the action lower bound in the enlarged $L^p$ space. More explicitly, $q$ with its cut is bounded and compactly supported. Its inverse above is integrable and the half-integral identity gives $I\tilde v_*=q$. The Laplace-transform boundary argument of [33H, step 3](../ActionScale/credit-proof.md#step-3-approach-the-bound-with-admissible-waves) gives equality of action and squared norm. Truncating the original tail at both ends and restoring the missing signed area with a fixed smooth interior bump converges in $L^p$ and therefore in action. This proves sharpness on finite-energy fields. Conversely any attaining field has the uniquely required half-integral on both sides and hence equals $w_*$. If the energy test fails, a sequence approaching the infimum cannot have bounded ordinary energy. A weakly convergent subsequence in $L^2[0,D]$ would preserve the area and attain by weak lower semicontinuity of the nonnegative continuous quadratic form on zero-area fields.

## 4. The value and the price of shortening the window

Integrate the transformed past half integral squared. The kernel from two ages is
$$
G_D(a,b)=\frac1\pi\int_0^{\min(r(a),r(b))}
 \frac{dz}{\sqrt{(r(a)-z)(r(b)-z)}}
=\frac1\pi\log\frac{\sqrt{r(a)}+\sqrt{r(b)}}{|\sqrt{r(a)}-\sqrt{r(b)}|}.
$$
Then $C_D=\iint h(a)h(b)G_D(a,b)\,da\,db$. The diagonal log singularity is integrable, also against absolute values. Use $r(a)-r(b)=D^2(a-b)/[(D+a)(D+b)]$ to bound the logarithm on compact positive ranges of $D$. This is the exterior Cauchy Green kernel of [Profeta and Simon, Theorem B(b)](https://arxiv.org/pdf/1501.03926#page=3) on one side after rescaling.

For $a\ne b$ direct differentiation gives
$$
\partial_D G_D(a,b)=-\frac1{\pi D}
 \sqrt{\frac a{D+a}}\sqrt{\frac b{D+b}} .
$$
The derivative is locally bounded uniformly in the ages. Dominated convergence and $r(a)\to a$ at infinity give the claimed identity. Since $R_D=O(D^{-1/2})$, the excess is finite and $O(1/D)$ at large $D$. For a nonzero signed area $M=\int h$, $R_D\to M$ as $D\downarrow0$, giving leading divergence $(M^2/\pi)\log(P/D)$. This does not assert a divergence for zero area.

If there were a flat interval then $R_D$ would vanish there. Real analyticity for $D>0$ forces vanishing for all $D>0$. Expanding at $D>P$ gives all moments $\int a^k\sqrt a\,h(a)\,da=0$, $k\ge0$, since all binomial coefficients in $(1+a/D)^{-1/2}$ are nonzero. Polynomial density on $[0,P]$ implies $h=0$ almost everywhere. This proves strict decrease for every nonzero past. A zero slope at one particular time removes the final singularity only. It need not remove the first one.
