# Fixed finite access to a free field

[What it means](fixed.md) · [Sources and advance comparison](fixed-protocol.md) · [The retuned limit](local-proof.md)

## 1. Reduction and claim

Fix $m$ independent canonical pairs of real linear field smears in the interval of Note 26E. Allow all effects of those pairs, including arbitrary private auxiliary systems with an input-independent state. Exclude extra information from other parts of the wave. The restricted vacuum is Gaussian. Use a real canonical change of coordinates to put its finite covariance in Williamson normal form, with zero means. Write $a_j$ for the resulting oscillators. The thermal ratios $0<r_j<1$ are determined by the pairs. A pure factor would contradict vacuum separation, since its nonempty projection would be nonzero and silent. Degenerate symplectic eigenvalues are allowed. This result assumes a nondegenerate symplectic space of inputs. An extra commuting variable can be included for an upper bound if one can complete it to a local canonical pair.

The accessible vacuum density matrix and its dimensionless energy parameter are
$$
\rho=c\,e^{-H},\quad c=\prod_j(1-r_j),\quad H=\sum_j x_j a_j^\dagger a_j,\quad x_j=\log(1/r_j).
$$
This $H$ is the negative log of the vacuum density up to a scalar. It need not generate physical time translations.

One can work in the physical one-particle space. Indeed the vectors
$\sqrt{1-r_j}\,a_j^\dagger\Omega$ and $\sqrt{(1-r_j)/r_j}\,a_j\Omega$
are orthonormal by the normal form and are one-particle vectors by linearity. Let $u_j,v_j$ denote the corresponding expansion coefficients of the incident photon, and $b=1-\sum_j(|u_j|^2+|v_j|^2)$. The orthogonal remainder lives in independent global modes absent from the $a_j$. To see this, split each $a_j$ into an annihilation and creation part in the physical vacuum. Their respective coefficient vectors are precisely the two normalized directions just given, up to the thermal prefactors. Thus each $a_j$ involves only its two directions. Tracing out the unused modes removes interference with the remainder. The accessible photon state is

$$
\rho_1=b\rho+D\rho D^\dagger,\qquad
D=\sum_j\sqrt{1-r_j}\left(u_j a_j^\dagger+\frac{v_j}{\sqrt{r_j}}a_j\right).
$$

The coherent sum matters even in a single trial. Addition and subtraction statistics and the underlying squeezed pair are [established ingredients](fixed-protocol.md).

For $d>0$ let $p_F(d)$ be the supremum of $\operatorname{Tr}(\rho_1 E)$ over effects with $\operatorname{Tr}(\rho E)\le d$. Define
$$
g_j=\sqrt{(1-r_j)/r_j}\,u_j,\qquad h_j=\sqrt{1-r_j}\,v_j,\qquad
K=\sum_j\frac{|g_j|^2+|h_j|^2}{x_j}
 +2\left|\sum_j\frac{g_jh_j}{x_j}\right|.
$$

**Fixed-access result.** For fixed $m,r,u,v$ as $d\downarrow0$,
$$
\frac{p_F(d)}{d\log(1/d)}\longrightarrow K.
$$
If all overlaps vanish $p_F(d)=d$ exactly. For $K>0$ the test can use a growing number of oscillator levels even though the field inputs stay fixed.

## 2. Why the coefficient is geometric

Set $W=\log(1/d)$. It suffices to spend the whole budget since one can mix any test with the identity. Define $\sigma=\rho^{1/2}E\rho^{1/2}/d$. Thus $\sigma$ is a density operator and $d\sigma\le\rho$. Conversely every such $\sigma$ gives an effect by the bounded quadratic form $d\rho^{-1/2}\sigma\rho^{-1/2}$ on the dense range of $\rho^{1/2}$. On the number core let
$$
L=\rho^{-1/2}D\rho^{1/2}=\sum_j(g_j a_j^\dagger+h_j a_j).
$$
The response divided by $d$ is $b+\operatorname{Tr}(\sigma LL^\dagger)$. The expression follows by inserting the matrix entries of $\rho$ and cycling finite sums. All first number moments are finite by domination by $\rho/d$. Off-diagonal terms converge by Cauchy–Schwarz, so the form identity passes to the limit.

The largest squared real-linear amplification on the energy ellipsoid is
$$
\max_{\sum x_j|z_j|^2=1}
\left|\sum_j(g_j\bar z_j+h_jz_j)\right|^2=K .
$$
Maximize the real part after a common output phase rotation by $\varphi$. At fixed $\varphi$ the squared norm of that real functional is $\sum_j|e^{i\varphi}\bar g_j+e^{-i\varphi}h_j|^2/x_j$. Maximizing over **one** angle gives the stated formula. Maximizing each term independently can give an unattainable value. This derivation also shows invariance under a passive basis change within an equal-$r$ block, where $u\mapsto Uu$ and $v\mapsto\bar Uv$.

**Upper bound.** Symmetric quantization of a nonnegative real quadratic form is positive because it is a sum of squares of real linear forms. Substitute $z_j=(Q_j+iP_j)/\sqrt2$ and symmetrize. The ellipsoid inequality gives
$$
LL^\dagger\le K\left(H+\tfrac12\sum_jx_j\right)
+\tfrac12\sum_j(|h_j|^2-|g_j|^2).
$$
The sign follows from $[L,L^\dagger]$. For $0<t<1$ let $M(t)=\operatorname{Tr}(\rho e^{tH})=c/\prod_j(1-e^{-(1-t)x_j})$. The probability in $\sigma$ of $H>s$ is at most $\min(1,e^{W-ts}M(t))$. Integrating in $s$ yields
$$
\operatorname{Tr}(\sigma H)\le (W+\log M(t)+1)/t .
$$
Take $t=1-m/W$ for $W>m$. The result is $W+O(\log W)$ at fixed spectrum. Hence the limsup is at most $K$.

**Lower bound.** Choose a maximizing vector $z$. For fixed $0<\epsilon<1$, form an ordinary coherent state of the accessible oscillators with amplitudes $\sqrt{(1-\epsilon)W}\,z_j$. Project onto $H\le W+\log c$ and normalize. The resulting pure $\sigma$ is admissible since every retained eigenvalue of $\rho$ is at least $d$. In the uncut state $H$ is a weighted sum of independent Poisson numbers with mean $(1-\epsilon)W$. The cut removes exponentially small mass. In detail, for small fixed $t>0$ the exponential moment divided by $e^{t(W+\log c)}$ is
$$
c^{-t}\exp\left[W\left((1-\epsilon)\sum_j|z_j|^2(e^{tx_j}-1)-t\right)\right].
$$
The derivative of the exponent per $W$ at zero is $-\epsilon$. Differentiating the unnormalized moment also bounds the discarded first energy moment by $O(W e^{-\gamma W})$ for some $\gamma>0$. The form bound above applied to the discarded vector shows that the projection changes $\langle LL^\dagger\rangle$ by $o(W)$, including cross terms. Before projection that expectation equals $(1-\epsilon)WK+\sum_j |h_j|^2$ by normal ordering. Let $W\to\infty$ then $\epsilon\downarrow0$. This proves the limit. The coherent state here constructs an effect through $\sigma$. It is never substituted for the incident photon.

## 3. Even increasing the mode count has a constraint

The previous asymptotic need not be uniform in $m$. A separate, weaker bound **is** uniform. For each finite collection put $x_*=\max_j x_j$ and $r_*=\min_j r_j$. Then

$$
p_F(d)\le d\left[4+W+(e^{x_*}-1)(1+W/x_*)\right].
$$

For the proof use the two independent physical directions for each oscillator in §1. If $a_j=(c_{j+}+\sqrt{r_j}c_{j-}^\dagger)/\sqrt{1-r_j}$, the commuting oscillator is $B_j=(c_{j-}+\sqrt{r_j}c_{j+}^\dagger)/\sqrt{1-r_j}$. Apply [26E Eq. 1](local-proof.md) to the entire plus vector using a **single** commuting packet with coefficients $\bar u_j/\sqrt{n_j}$, $n_j=r_j/(1-r_j)$. Write $P$ for its signal mass, $M$ for the squared packet norm and $r$ for the packet thermal ratio. Its mean occupancy $n=P/M$ is a weighted average of the $n_j$, hence $r\ge r_*$. With $l=\lceil W/\log(1/r)\rceil$, the response is bounded by $dP[1+(e^x-1)(1+W/x)]$ where $x=\log(1/r)\le x_*$. Both $e^x-1$ and $(e^x-1)/x$ increase.

For the whole minus vector use $v_j/\sqrt{1+n_j}$, now with $P=M(1+n)$ and the analogous choice of $l$. Its bound is $dP[1+(1-r)l]\le dP(2+W)$. The unused component contributes its mass times at most $d$. Add the amplitudes and use Cauchy–Schwarz with the three masses summing to one. This proves the uniform bound. Zero-mass components may be omitted.

**Necessary access to quieter modes.** Suppose a sequence of such detectors reaches at least a fixed positive fraction of the 26E limit at exponent $\alpha\in(0,1)$. The bracket must then grow at least as fast as a constant times $W\exp((1-\alpha)W)$. Since $(e^x-1)/x\le e^x$, initially this forces $x_*\ge(1-\alpha)W-O(1)$. Substitute this back so $1+W/x_*$ stays bounded. The result is

$$
x_*\ge (1-\alpha)W+\log W-O(1),\qquad
r_*=O\left(\frac{d^{1-\alpha}}{\log(1/d)}\right).
$$

This is necessary, with no claim of sufficiency. The tuned 26E witness has $r_*=d$. A mode completely orthogonal to the photon can be quiet and useless. The constraint refers to normal modes of the **joint** covariance, even when each raw channel looks noisy. A private quiet auxiliary oscillator does not improve this bound since it can already be eliminated when defining the effect. The theorem controls access to the field. It does not bound the work drawn from a power supply.

## 4. One mode and a check in physical time

Use the current normalization of [26E](local-proof.md), $R=\tau=1$, and real smears $f=(1-t^2)^m$ on $[-1,1]$, zero outside, $g=tf$. Here $m$ labels the polynomial power only. The smears are limits in the current norm of compact smooth profiles inside the interval. Write $A=\operatorname{var}J(f)$, $B=\operatorname{var}J(g)$ and $[J(f),J(g)]=iC$. With $\widehat f(\omega)=\int f(t)e^{i\omega t}dt$,

$$
 A=\int_0^\infty \omega|\widehat f|^2d\omega
 =\frac12\int_{\mathbb R^2}\frac{(f(t)-f(s))^2}{(t-s)^2}dt\,ds,\qquad
 C=2\pi\int f g'\,dt=\pi\int f^2dt .
$$

The variance identity follows from Parseval and $\int_{\mathbb R}(1-\cos u)/u^2\,du=\pi$. The integral includes the exterior term $2\int_{-1}^1 f^2/(1-t^2)\,dt$. Replace $f$ by $g$ for $B$. The mixed symmetric covariance vanishes by parity. Put $k=(B/A)^{1/4}$, $Q=k J(f)/\sqrt C$, $P=J(g)/(k\sqrt C)$, $a=(Q+iP)/\sqrt2$. The vacuum occupation is $n=\sqrt{AB}/C-1/2$, $r=n/(1+n)$. For $X=\int2f(t)/(1+it)^2dt$, $Y=i\int2g(t)/(1+it)^2dt$, the real coefficients are
$$
u=\frac{kX+Y/k}{\sqrt{2C(1+n)}},\qquad
v=\frac{kX-Y/k}{\sqrt{2Cn}}.
$$

The independent frequency calculation uses $\widehat f=2^{m+1}m! j_m(\omega)/\omega^m$ and $\widehat g=i\,2^{m+1}m! j_{m+1}(\omega)/\omega^m$ by differentiation, with spherical Bessel functions. The two physical one-particle directions have amplitudes proportional to $\sqrt\omega(k\widehat f\mp i\widehat g/k)$. For $m=3$ their mean angular frequencies are about $3.1944/\tau$ and $3.2744/\tau$. These first moments converge for the chosen powers. [Cutoff and quadrature study](fixed-smears.csv). They characterize normalized excitations associated with the two smears. Multiplication by $\hbar$ gives the corresponding mean excitation energy. They give no account of the electronics, state preparation or irreversible amplification.

## 5. Testing the numerical decision

For a single mode with real $u,v$ the photon density matrix has nonzero entries only on the diagonal and second off-diagonals. With $\pi_l=(1-r)r^l$, $A_0=1-u^2-rv^2$, $B_0=(1-r)(u^2/r+v^2)$, the entries are

$$
(\rho_1)_{ll}=\pi_l(A_0+B_0 l),\qquad
(\rho_1)_{l,l+2}=\sqrt{\pi_l\pi_{l+2}}\,(1-r)uv\sqrt{(l+1)(l+2)/r}.
$$

The [code](fixed_read.py) also forms the two-mode squeezed amplitudes and traces out the second index. Erasing the off-diagonals turns the problem into an ordinary likelihood threshold. Take $l=\lfloor\log d/\log r\rfloor$, accept all levels above $l$ and randomize at $l$ to use up $d$. This gives
$$
p_{\rm count}(d)=(A_0+B_0l)d+B_0r^{l+1}/(1-r).
$$
Its leading coefficient is $B_0/\log(1/r)$, strictly below $K$ when $uv\ne0$. The homodyne control uses the 26E threshold with squared overlap $(|u|+\sqrt r|v|)^2/(1+r)$ for the best quadrature. This follows by applying a normalized quadrature to the vacuum and choosing its phase to align the two contributions.

**Finite all-effects test.** Truncate to number levels $0,\ldots,N-1$ and let $S,V$ be the two compressed states without renormalization. At multiplier $t\ge0$ the projector onto the positive spectrum of $S-tV$ maximizes the linear functional for that multiplier. Its trace against $V$ is nonincreasing, so bisection and mixing the adjacent projectors gives an admissible test, extended by zero above the cutoff. The finite upper bound $td+\operatorname{Tr}(S-tV)_+$ means $td$ plus the sum of the positive eigenvalues. The infinite-dimensional bound adds $2\sqrt{p_{\rm count}(r^N)}$. Indeed the omitted photon mass is exactly $p_{\rm count}(r^N)$ and compressing a purification changes its vector by the square root of that mass. Cauchy–Schwarz bounds the difference in any effect expectation by twice this norm. The vacuum commutes with the cutoff, so compressing a full effect cannot increase its vacuum probability. Thus the missing tail is controlled without postselection. Tiny signed numerical gaps at convergence, for example $-2.2\times10^{-19}$ for the main case, are rounding, not certified enclosures.

**Independent failures.** At $m=3$ the eight-level effect saturates a finite linear ceiling at $d=10^{-8}$. An effect confined to this subspace has power at most $d$ times the largest eigenvalue of $V^{-1/2}SV^{-1/2}$, about $32.49d$. Keeping such a cutoff forever loses even the logarithmic growth. The phase-reversed state is implemented equivalently by a quarter turn on the accessible mode, which reverses both second off-diagonals and preserves the thermal reference. The effect stays fixed. Reoptimizing in the new basis would hide the failure.

**Two-mode check.** Use $u=(0.43,0.38i)$, $v=(0.4,0.3)$, ratios $(0.1,0.32)$ and $(0.1,0.1)$. These are abstract test states with spectator mass, independent of the chiral pulse. The implementation uses a real singular value calculation, a passive change of basis at degeneracy, and explicitly truncated coherent coefficients in the two-mode number grid with mean $H=W-2\sqrt W$ before projection. This last choice is a finite feasibility check, distinct from the fixed-$\epsilon$ proof. At $W=1280$ the unequal-ratio lower and upper values for $p/(dW)$ are 1.495 and 1.617, surrounding the limiting 1.597. The separate-phase estimate 1.774 already exceeds the upper bound. No need to represent $\exp(-1280)$ in floating point. [Two-mode data](fixed-two.csv) · [Code](fixed_checks.py).
