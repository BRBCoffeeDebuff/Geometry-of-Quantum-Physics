# A two-term frequency bound for one local mode

[Physical picture and limits](quiet.md) · [Literature and protocol](quiet-protocol.md) · [Reproduction](README.md)

## 1. Setup and theorem

Use the traveling current and vacuum of [26E](local-proof.md). Let $R>0$ be the half-duration and let $A^\dagger=J(f)$, $A=J(\bar f)$ for a complex input supported in $[-R,R]$. Use $\widehat f(\omega)=\int f(t)e^{i\omega t}dt$ and define
$$
N_\pm=\int_0^\infty\omega|\widehat f(\pm\omega)|^2d\omega,\qquad
E_\pm=\int_0^\infty\omega^2|\widehat f(\pm\omega)|^2d\omega .
$$

Thus $N_+=\|A^\dagger\Omega\|^2$, $N_-=\|A\Omega\|^2$, and $\bar\omega=E_+/N_+$ is the mean physical angular frequency of the normalized creation vector. Its mean energy is $\hbar\bar\omega$. Write $\rho=N_-/N_+$ and assume $0<\rho<1$. We allow the completion of smooth interior smears in the norm $N_++N_-$ (squared), provided $E_+$ is finite. There is no bound on $E_-$ for the lower estimate.

A vacuum-normalized choice of coordinates for this mode has $[A,A^\dagger]=N_+-N_-=1$ and $\langle\Omega,AA\Omega\rangle=0$. The single oscillator vacuum restriction is then thermal with occupation $N_-$ and number ratio $\rho$. The probability of a nonzero number is $\rho$. A general complex smear need not obey the second condition. Its norm ratio still obeys the mathematical inequality. To interpret the result as a noise floor one must use the frequency of the **same balanced coordinates** as the noise measurement.

For $0<r<1$ put $a=\log(1/r)/(2\pi)$, $b=a^{1/3}$. Let $C(r)$ be the infimum of $R E_+/N_+$ over the normalized modes with $\rho\le r$. Then as $r\downarrow0$,

$$
\boxed{C(r)=2a+\mu b+o(b),\qquad \mu=2^{1/3}|z_1|,\quad \operatorname{Ai}(z_1)=0,\ z_1=-2.338107\ldots}
$$

Here $z_1$ is the largest real zero. The result holds also for the larger class without the normalization conditions, and for the combined cost $R(E_++E_-)/N_+$. Replacing the denominator by $N_++N_-$ in the combined cost gives the same two terms by sandwiching the ratio of the two costs between $1/(1+r)$ and 1. The proof concerns infima and constructs feasible sequences. No exact finite minimizer is assumed.

## 2. A finite bound without a modular domain assumption

Change variables by $t=R\tanh(s/2)$, so $t'=R/(1+\cosh s)$. Write $g(s)=f(t(s))$, $G(k)=\widehat g(k)$, and
$$
q(k)=e^{-2\pi k},\qquad W(k)=\frac{k}{1-q(k)},\qquad W(0)=1/(2\pi),\qquad k\in\mathbb R .
$$
These are signed frequencies of the dimensionless coordinate $s$. Physical frequencies remain positive in the incident one-particle Hilbert space. By the two-point kernel transformation in [26E §1](local-proof.md#1-resolve-the-photon-in-the-interval-coordinate),
$$
 N_+=\int W|G|^2 dk,\qquad N_-=\int qW|G|^2 dk .
$$
The second formula follows by conjugation and $W(-k)=q(k)W(k)$. Set $N_+=1$ for the rest of the estimates and write $dP=W|G|^2dk$. In particular $\mathbb E_P q=\rho$.

The key step is a bound on **one** physical frequency moment. Define
$$
Q(t)=\langle\Omega,J(t)J(f)\Omega\rangle
=\int_0^\infty \omega\widehat f(\omega)e^{-i\omega t}d\omega,\qquad h(k)=W(k)G(k).
$$
Parseval gives $\int_{\mathbb R}|Q(t)|^2dt=2\pi E_+$. The same transformed two-point function gives $t'Q(t(s))=\int h(k)e^{-iks}dk=:U(s)$. Discard the contribution to the squared norm from outside the gate. Then
$$
 R E_+\ge\frac1{2\pi}\int(1+\cosh s)|U(s)|^2ds
 \ge 2\int |h|^2dk+\frac12\int|h'|^2dk .
\tag{1}
$$
In the last step $\cosh s\ge1+s^2/2$. For the completed domain, the transformed smeared two-point identity passes to distributions by continuity against each compactly supported test function in $s$. The physical $Q$ is in $L^2$ by the assumed moment. Thus $U$ and $sU$ are in $L^2$, giving exactly the weak derivative used in (1). This reasoning does not require that the conjugate physical energy be finite.

Since $W=(-\log q)/(2\pi(1-q))$ and $(-\log q)/(1-q)=\int_0^1(1-t+tq)^{-1}dt$ is convex on $q>0$, (1) and Jensen give
$$
R\bar\omega\ge2\mathbb E_P W
\ge\frac{\log(1/\rho)}{\pi(1-\rho)}
\ge\frac{\log(1/r)}{\pi(1-r)}.
\tag{2}
$$
The leading logarithmic inequality also follows from the known [full modular bound](quiet-protocol.md). Here the stronger finite estimate uses the actual transition function. It is not asserted sharp at fixed $r$. Equality in the step dropping $\|h'\|^2$ would require an $L^2$ constant of nonzero norm.

## 3. Why the limiting problem has a wall

Consider any sequence with $a\to\infty$ and $R E_+\le2a+O(b)$. Other sequences cannot improve the eventual upper construction. The noise constraint implies
$$
P(k<a-u)\le e^{-2\pi u}\quad(u>0),\qquad
\mathbb E_P(a-k)_+\le1/(2\pi).
\tag{3}
$$
In particular no level is deleted by hand. Frequencies near and below $a$ are allowed at every finite budget. As $W(k)\ge k$, (1) gives
$$
\frac{R E_+-2a}{b}\ \ge\
2\mathbb E_P\frac{(k-a)_+}{b}
+\frac1{2b}\int |h'|^2dk-\frac{1}{\pi b}.
\tag{4}
$$
Let $y=(k-a)/b$ and $H_a(y)=\sqrt{b/a}\,h(a+by)$. Its norm squared is $\mathbb E_P W/a=1+O(b/a)$ by (1)–(3), and $\int|H_a'|^2=b^2\int|h'|^2/a=\int |h'|^2/b$. Both terms in (4) are bounded apart from the vanishing error.

The probability of $y>M$ is at most a constant divided by $M$, and that of $y<-\delta$ is at most $e^{-2\pi b\delta}$. Moreover $|H_a|^2dy=(W/a)dP$ under the coordinate change. These two measures approach one another in total variation since $\mathbb E_P|k-a|=O(b)$ and $0\le W(k)-k_+\le 1/(2\pi)$. There is no loss of norm to infinity. Along a subsequence attaining the liminf, local compactness of bounded $H^1$ sets on finite intervals and tightness give strong $L^2$ convergence and weak $H^1$ convergence to a unit vector $H$. It vanishes on $y<0$ by (3). Its trace at zero must therefore be zero. The argument also works for complex phases and for profiles with a large negative-frequency first moment in physical time.

Pass to the limit in (4) using bounded truncations of $y_+$ followed by monotone convergence, and weak lower semicontinuity for the derivative. The resulting lower bound is
$$
\inf_{\|H\|_2=1,\ H\in H^1_0(0,\infty)}
\int_0^\infty\left(\tfrac12 |H'|^2+2y|H|^2\right)dy .
\tag{5}
$$
The operator is $-\tfrac12\partial_y^2+2y$ with a Dirichlet boundary. Its decaying solution at eigenvalue $\mu$ is proportional to $\operatorname{Ai}(4^{1/3}y-\mu/2^{1/3})$. The first zero gives the nodeless ground state and the coefficient claimed above. The Airy variational problem itself is standard. Here its emergence from (3) and (4) uses the scale $b^3=a$.

## 4. Can a genuine interval mode attain both terms?

A hard cutoff in $k$ would generally produce infinite physical frequency cost near $t=\pm R$. A construction in the finite physical domain is essential.

Take any unit smooth $\phi$ compactly supported in $(0,\infty)$ and extend by zero to the line. Center its scaled spectrum at $a$ and smooth with the normalized Gaussian of fixed width $\sigma>0$ in $k$,
$$
G_a(k)=\int\frac{e^{-(k-\ell)^2/(2\sigma^2)}}{\sqrt{2\pi}\sigma}\,
\phi((\ell-a)/b)d\ell .
$$
If $\Phi(u)=\int\phi(y)e^{-iuy}dy$, the physical smear is specified by
$$
g_a(s)=\frac{b}{2\pi}e^{-ias}\Phi(bs)e^{-\sigma^2s^2/2},\qquad f_a(t(s))=g_a(s).
$$
Its zero extension is smooth and flat at both endpoints since all powers of $e^{|s|}$ from differentiation are dominated by the Gaussian. These functions are in the interval closure by smooth truncation. The construction costs no hard cutoff in physical frequency.

Write $p_a(y)=G_a(a+by)$. Gaussian approximation gives $p_a\to\phi$ in $L^2$ with weights $1+y^2$. Thus $N_+\sim ab$. Put $\operatorname{supp}\phi\subset[\delta,M]$, $\delta>0$. The squared modulus of a convolution with a probability density is bounded by the same convolution with $|\phi|^2$. Using $W(k)\le k_++1/(2\pi)$ and completing the square in the Gaussian moment with $e^{-2\pi(k-\ell)}$ gives
$$
N_-\le C_\sigma b(1+a+bM)e^{-2\pi(a+b\delta)} .
$$
Hence the noise budget is met for all sufficiently large $a$.

To estimate even the combined physical cost, use Parseval on the full physical derivative,
$$
R(E_++E_-)=2\pi\int (1+\cosh s)|g_a'(s)|^2ds
=2\int k^2|G_a(k)|^2dk+2\pi\int(\cosh s-1)|g_a'(s)|^2ds .
\tag{6}
$$
For the first term use $k^2=kW(k)(1-q(k))$. The contribution of $kqW$ is exponentially small by the same Gaussian estimate with one extra moment. Scaling $k=a+by$ gives
$$
\frac{2\int k^2|G_a|^2-2aN_+}{bN_+}\longrightarrow 2\int_0^\infty y|\phi(y)|^2dy .
$$
For the second term set $u=bs$ and differentiate $g_a$. After removing the phase and factoring out $ab/(2\pi)$, the derivative is
$$
e^{-\sigma^2u^2/(2b^2)}
\left[-i\Phi(u)+\frac b a\Phi'(u)-\frac{\sigma^2 u}{ab}\Phi(u)\right].
$$
Since $N_+\sim ab$ and $a=b^3$, division of the second term in (6) by $bN_+$ leaves the weight $b^2(\cosh(u/b)-1)e^{-\sigma^2u^2/b^2}$ times $1/(2\pi)$ up to a factor tending to one. The weight is bounded by a constant times $u^2$ and tends to $u^2/2$. Dominated convergence and Parseval give $\tfrac12\|\phi'\|^2$. This proves the upper bound (5) for any such trial profile. Smooth compact profiles approximate the Airy ground state in the norm of (5), by cutting the tail, cutting off the linear zero at the origin and smoothing. Take the infimum after the limit in $a$.

**Balancing.** For each trial rotate the overall phase so $M=\langle A^\dagger\Omega,A\Omega\rangle$ is real and nonnegative. Then $M\le\sqrt{N_+N_-}$. Replace $f$ by $f-z\bar f$ with
$$
z=\frac{2M}{N_++N_-+\sqrt{(N_++N_-)^2-4M^2}}=O(\sqrt{\rho}) .
$$
The new anomalous covariance is $M(1+z^2)-z(N_++N_-)=0$. Its negative norm divided by the new positive norm is no larger than the old ratio. Indeed after division by the commutator the new occupation is
$\tfrac12(\sqrt{(N_++N_-)^2-4M^2}/(N_+-N_-)-1)$, no larger than $N_-/(N_+-N_-)$. The combined energy increases by at most a factor $(1+z)^2$ by the derivative triangle inequality. The positive norm is at least $N_+(1-z\sqrt\rho)^2$. Thus the change in the upper cost is at most $O(a\sqrt r)=o(b)$. A common rescaling gives unit commutator without affecting the ratio or cost. This completes the upper construction and proves the claimed two terms.

## 5. Tests, failures and scope

1. **Independent coordinates.** [Physical and interval computation](quiet.py) uses a physical-time Fourier transform with padding, and independently the Gaussian transform in the stretched coordinate, including the exact combined cost from (6). For $g=e^{-\sigma^2s^2/2-ics}$ it is $2\pi^{3/2}[(c^2+\sigma^2/2)(1+e^{1/(4\sigma^2)})+e^{1/(4\sigma^2)}/4]/\sigma$ before positive-norm division. Across the held-out examples the largest final absolute error on these moments is $6.56\times10^{-9}$, with relative noise error below $4.3\times10^{-7}$. Coarse frequency spacing misses the primary noise ratio by 2.55%. See [step and cutoff separation](quiet-refinement.csv). These are deterministic discrepancies, not confidence intervals.
2. **Squeezing and missing hypotheses.** Adding $-0.8$ times the conjugate of the 26F power-three input changes the raw norm ratio from 0.0927 to 0.692. [Balancing recovers the original pair](quiet-polynomial.csv). A real smear alone has $\rho=1$ and zero commutator. An ideal global annihilator has $\rho=0$ and violates time support. Taking $R$ to infinity at fixed $\bar\omega$ does not preserve a positive uniform lower bound. Nothing here imposes a vacuum probability floor on a downstream effect that can always decide against a click.
3. **Airy check.** [The solver](quiet_edge.py) diagonalizes (5) on a separate mesh and integrates a smoothed zero-extended Airy profile with $\sigma=1/2$. For the latter the proof extends directly. Its linear zero changes the leakage estimate to $N_-/N_+=O(e^{-2\pi a}b^{-3})$ by integrating $O(y^2)e^{-2\pi b y}$ near zero. The Airy tail is rapidly decreasing. In the derivative estimate, $u\Phi$ and $u\Phi'$ are square integrable since $\phi$ and $y\phi$ have square-integrable weak derivatives. For the term with $u\Phi/(ab)$ use that $(u/b)^2(\cosh(u/b)-1)e^{-\sigma^2u^2/b^2}$ is bounded and the remaining factor $b^2/a^2$ tends to zero. This handles the derivative jump at the origin.
4. **What is actually integrated.** The reported $C$ in the [edge table](quiet-edge.csv) is $R(E_++E_-)/N_+$ before the exponentially small balancing correction. Real $G_a$ gives $|g'_a(s)|$ even. The $\cosh s$ part of (6) can thus be computed by $\int(k^2+1/4)|G_a(k+i/2)|^2dk$ via Parseval. The other part is $\int k^2|G_a|^2dk$. To avoid underflow the solver uses $e^{-2\pi(k-a)}$ in the scaled noise integral. Endpoints, steps and finite convolution range still introduce error. The last two steps at $b=512$ give scaled excesses 2.944931 and 2.944930. Scaled leakage is more sensitive, changing by about 0.42%. A nonzero trace at zero in the unsmoothed trial profile violates the half-line Dirichlet limit. The Gaussian smoothing keeps every finite trial admissible, but the cost grows too quickly. This is visible in the last row. The numerics illustrate the limit. The proof supplies the asymptotics independently.
5. **Feasibility of the low-frequency calibration.** The [finite search](quiet_gate.py) uses $\varphi_j(t)=i^{-j}[P_j(t)-P_{j+2}(t)]/\sqrt{2\pi(2j+3)}$ inside $(-1,1)$, zero outside. Here $P_j$ is the Legendre polynomial. Its transform is $\sqrt{2(2j+3)/\pi}\,j_{j+1}(\omega)/\omega$ for positive frequency, with $j_l$ the spherical Bessel function. At negative frequency multiply by $(-1)^j$. The Gram matrices for $N_+,E_+$ follow from the [two identities in the protocol](quiet-protocol.md#additional-feasibility-check-before-choosing-a-physical-example). A factor of two in the common matrix normalization was caught by the check that the energy diagonal equals one and corrected before recording normalized coefficients. If $D_{jj}=(-1)^j$, $N$ is the positive norm matrix and $v$ the coefficient vector, the constraints are $v^\dagger Nv=1$, $v^\dagger DNDv\le0.9999$ and $v^T NDv=0$. The last is bilinear. For two terms the explicit choice $v_j\propto1/\sqrt{N_{jj}}$ cancels both anomalous terms. Its cost is 2.70307191. Larger finite searches are local optimizations with two initializations. They neither prove a minimum nor eliminate the remaining range near $\rho=1$.
6. **Link to 26F.** At a fixed 26E pulse-window fraction $\alpha$, reaching a positive fraction of its optimum requires a field mode with $\rho\le C_0 d^{1-\alpha}/\log(1/d)$ by 26F, for some constant $C_0$. Thus at least one mode must have $R\bar\omega\ge (1-\alpha)\log(1/d)/\pi + \mu [(1-\alpha)\log(1/d)/(2\pi)]^{1/3}+o((\log(1/d))^{1/3})$, understood as a lower bound on the asymptotic liminf of the scaled excess. This uses no assumption on which mode carries the useful photon overlap. It is only necessary. An arbitrarily quiet and entirely irrelevant mode is allowed by this condition.
