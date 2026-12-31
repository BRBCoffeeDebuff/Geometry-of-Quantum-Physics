# 37Y · Finite rational memories cannot satisfy both requirements

[Reader note](poles.md) · [Prior work](poles-protocol.md) · [Checks](poles-check.md)

## 1. Model and conclusion

For real compact smooth primitives $f,g$ with physical fields $f',g'$, use the [33G convention](../ActionScale/boundary-proof.md)

$$
\|f\|_A^2=\int|\omega|\,|\widehat f(\omega)|^2\,\frac{d\omega}{2\pi},
\qquad
\sigma(f,g)=\int f g'\,dt .
$$

A real finite-dimensional constant-coefficient linear system from rest on each field gives rational causal filters. An instantaneous bilinear comparison is a finite sum
$$
b(f,g)(t)=\sum_{j=1}^r(L_j f)(t)(M_j g)(t),\qquad
D_\chi(f,g)=\int\chi(t)b(f,g)(t)\,dt. \tag{1}
$$
Here transfers act on the **primitives**. A proper transfer $H(s)$ on a field corresponds to $sH(s)$ on its primitive. We allow even arbitrary rational transfers with finite polynomial parts on smooth inputs. Realization means differential operators plus convolution with the retarded exponential-polynomial kernels, so growing modes are defined on these inputs. Direct paths and common states are included. For a quadratic reading of a stacked linear state the mixed part follows by subtracting its two single-input readings and adding the zero reading. The same test applies to that part. Units may be carried in the coefficients so that $b$ has units of action per time.

**Theorem.** Suppose $D_\chi$ is separately continuous in the two action norms for every smooth compact $\chi$. Even gates restricted to smooth nonnegative tests suffice by linear combinations. Then, after removing cancelling terms, each primitive transfer has strictly stable poles and vanishes at zero frequency. In particular, for $f_T(t)=f(t/T)$ and $g_T(t)=g(t/T)$,

$$
\int |b(f_T,g_T)(t)|dt=O_{f,g}(T^{-1})\quad(T\to\infty).
$$

Thus $D_1=\sigma$ on all inputs is impossible. The statement uses no common bound on the gate sensitivities. The pole and zero conditions are necessary. Growth of derivative terms at high frequency can still prevent continuity.

## 2. Remove hidden cancellations before testing the poles

Choose bases of the finite **real** spans of the rational functions in each slot. Factor the constant coefficient matrix between these bases at its rank. This writes (1) with each of the two lists independently linearly independent. Rank zero has identically zero reading. Transfer identities here are identities of causal distributions, including polynomial terms. A redundant unstable pair may cancel exactly. No conclusion about an unmeasured internal state is required.

Fix $g,\chi$. For $f_R(t)=f(t+R)$, $D_\chi(f_R,g)\to0$ as $R\to\infty$. Indeed the action isometry to the Fourier coordinate $\sqrt{|\omega|}\widehat f$ shows weak convergence to zero. Pairing a translated signal with any vector in the completion integrates an $L^1$ product times $e^{i\omega R}$, which tends to zero by Riemann–Lebesgue. A continuous linear functional extends to that completion.

On the fixed gate, once the input has passed, each $L_j f_R$ is a finite sum of polynomials in $R$ times $e^{\lambda R}$, with smooth coefficients in $t$. Direct derivatives have disappeared. For a pole $\lambda$ whose highest order among these filters is $m$, let $a_j$ denote the coefficient of $(s-\lambda)^{-m}$ in $L_j$. The coefficient of $R^{m-1}e^{\lambda R}$ in the gate reading is
$$
\frac{\int e^{-\lambda u}f(u)\,du}{(m-1)!}
\int\chi(t)e^{\lambda t}\sum_j a_j(M_jg)(t)\,dt .
$$
This follows by expanding $(R+t-u)^{m-1}$ in the causal convolution.

In an exponential polynomial tending to zero all coefficients with $\operatorname{Re}\lambda\ge0$ vanish. For proof divide out the greatest such growth rate and greatest degree there. The remaining leading trigonometric polynomial tends to zero, but the limit of its mean square on long intervals is the sum of squared moduli of its coefficients. Remove that group and repeat. This also covers repeated and imaginary-axis poles.

For a chosen pole take a real narrow bump $f$ with nonzero first factor. Vary $\chi$ freely. Then $\sum_j a_j M_jg$ vanishes at every time for every $g$. Convolving with test functions determines a distribution, hence $\sum_j a_j M_j=0$. Real independence implies complex independence of these real transfers. This contradicts a nonzero leading coefficient. Apply the same argument with the slots exchanged. All remaining poles have negative real part.

## 3. The surviving transfers have zero response to a constant

Use the [37X logarithmic cutoffs](gated-proof.md) of height one, flat on intervals growing to the whole line and of action tending to zero. For example take core radius $R$, logarithmic width $R$ in the chosen units and mollify on a fixed small scale. On any fixed gate $L_j f_R$ for these new cutoffs tends uniformly to $L_j(0)$, the transfer at $s=0$. The constant polynomial term passes the plateau, derivatives vanish there and the tail of each absolutely integrable impulse kernel tends to zero uniformly. Gate continuity now gives $\sum_j L_j(0) M_jg=0$ for all $g$ by testing against $\chi$. Independence forces each $L_j(0)=0$. Exchange the slots again.

Consequently $L_j(s)=s\,U_j(s)$ and $M_j(s)=s\,V_j(s)$ for rational filters with strictly stable poles. Their proper parts are bounded on $L^2$ and each polynomial term acts on at least one derivative of the primitive. Since $\|\partial_t^k f_T\|_2=T^{1/2-k}\|f^{(k)}\|_2$, each output norm is $O(T^{-1/2})$. Cauchy–Schwarz on each product proves the stated bound. In contrast both action norms and $\sigma(f_T,g_T)$ are unchanged by dilation. Take $g=-f'$ for a fixed nonconstant bump before dilating the **pair**, so $\sigma(f,g)=\int |f'|^2>0$. Alternatively take the separated smooth square of 37X.

## 4. How close can a finite receiver come?

The whole-line multiplier on primitives is $\sum_j L_j(-i\omega) M_j(i\omega)=O(\omega^2)$ near zero. Its skew part is odd and $O(\omega^3)$. The target multiplier is $i\omega$. On any open band, exact equality of the rational functions would imply identity everywhere by polynomial continuation. This band statement concerns all pairs of band-limited waveforms with the full integral, defined by extending the stable filters to that band. A compact pulse cannot have an exact gap in its Fourier spectrum. A finite list of tones is weaker still.

For the simplest approximation take $p_f'+\lambda p_f=f'$ with $\lambda>0$, and likewise for $g$. Accumulate $(p_f p_g'-p_g p_f')/2=(p_f g'-p_g f')/2$. The transfers to the positions are $s/(s+\lambda)$. Thus
$$
D_1=\int\overline{\widehat f}\,i\omega\,
\frac{\omega^2}{\omega^2+\lambda^2}\widehat g\,\frac{d\omega}{2\pi}.
$$
On $10\lambda\le|\omega|\le100\lambda$, the absolute error is at most $\|f\|_A\|g\|_A/101$. This is a uniform normalized error, not a relative bound for cancelling area terms. This design really is continuous on each fixed smooth gate. Its position obeys $\|p_f\|_A\le\|f\|_A$ and $\|p_f\|_2^2\le\|f\|_A^2/(2\lambda)$ by the frequency multiplier. Apply the smooth product estimate in [37X §4](gated-proof.md) to both positions.

Taking $\lambda\downarrow0$ at fixed pulse recovers the ideal area by dominated convergence. Slowing a fixed pair first at any positive leak gives zero. With zero leak, (1) is exact and the smooth gate condition fails. This noncommutation explains why a finite test can look very good. A gain-adjusted distributed bank [already meets both requirements](gated-proof.md). The proof does not cover nonlinear state evolution, time-dependent coefficients, stored traces or infinite-dimensional filters.
