# Frequency-limited single-mode sensitivity

[Physical picture](sensitivity.md) · [Prior work and test plan](sensitivity-protocol.md) · [Reproduction](README.md)

## 1. What fails in the ideal example

Use [26G](quiet-proof.md) throughout. In particular $s=\log[(R+t)/(R-t)]$, $g(s)=f(t(s))$, $G(k)=\int g(s)e^{iks}ds$, $q=e^{-2\pi k}$, $W=k/(1-q)$ and $h=WG$. Here $k$ ranges over **both** signs. For convenience scale the raising vector to $N_+=\int W|G|^2=1$ instead of unit commutator, and assume zero anomalous covariance when interpreting a number projection. This scaling has no effect on the ratio $\rho=N_-/N_+$ or the mean physical frequency $\bar\omega$.

From [26G Eq. 1](quiet-proof.md#2-a-finite-bound-without-a-modular-domain-assumption), finite $\bar\omega$ requires
$$
R\bar\omega\ \ge\ \int (1+\cosh s)|\mathcal F h(s)|^2 ds,\qquad
\mathcal F h(s)=(2\pi)^{-1/2}\int h(k)e^{-iks}dk .
\tag{1}
$$
The inverse transform of $\mathcal F h$ then extends analytically in $|\operatorname{Im} k|<1/2$, by Cauchy–Schwarz with the exponential weight. Thus $h$ cannot vanish on a real open interval unless identically zero.

In [26E §2](local-proof.md#2-one-achievable-local-reading) the interval annihilator is a packet of $A(k)$ alone for $k>0$. Its raising excitation has only the plus component in the doubled representation. Since the norm density on the full signed line is $W|G|^2$, the minus component vanishes exactly when $G(k)=0$ for $k<0$. Therefore this nonzero packet necessarily has **infinite** $\bar\omega$. This does not undermine its status as an effect in the von Neumann algebra or the all-effects bound in 26E. A Gaussian on only one side of the frequency axis has the same problem. An exact Gaussian in the stretched **time** coordinate has both frequency signs and escapes this obstruction.

## 2. Statement at a fixed multiplier

Take the 26E photon of amplitude $2\tau\sqrt{\omega}e^{-\tau\omega}$ and define $\alpha=1-2\arctan(R/\tau)/\pi\in(0,1)$, fixed. Let $d\downarrow0$, $a=\log(1/d)/(2\pi)$. For $L>2$ let $p_L(d)$ be the supremum of photon hit probability over one balanced local mode with $\rho\le d$, $R\bar\omega\le La$ and the nonempty number projection. Let $p_*(d)$ be the optimum over every local effect under the vacuum constraint from 26E. For $s\in\mathbb R$ define
$$
w(s)=\cosh s-1,\quad
P(s)=\frac{\sin(\pi\alpha)}{2\pi(\cosh s-\cos(\pi\alpha))},\quad
Q(s)=\frac{\sin(\pi\alpha)}{2\pi(\cosh s+\cos(\pi\alpha))}.
$$
The two densities integrate to $1-\alpha$ and $\alpha$ respectively. Write $p=P/(1-\alpha)$, $q_b=Q/\alpha$. For $\kappa>0$ set
$$
Z=\int\frac{p(s)}{\kappa+w(s)}ds,\qquad L=2+\frac1Z-\kappa .
\tag{2}
$$
For every $L>2$ this specifies a unique $\kappa$. Our result is
$$
\boxed{\displaystyle
\lim_{d\downarrow0}\frac{p_L(d)}{p_*(d)}
=\exp\!\left[-(1-\alpha)\left(\log Z+\int p(s)\log(\kappa+w(s))ds\right)\right]
=:\eta_\alpha(L).}
\tag{3}
$$
The same result holds if one caps the combined cost $R(E_++E_-)/N_+$ instead. This is a leading-order statement for a family of counters. A claim about optimality under a general time-dependent instrument budget would require a different definition of cost.

## 3. Reduction of the physical upper bound

The normalized creation vector has signed-coordinate wavefunction $V(k)=\sqrt{W(k)}G(k)$, so that $\|V\|_2=1$ and $\int q|V|^2=\rho$. In these coordinates [26E §1](local-proof.md#1-resolve-the-photon-in-the-interval-coordinate) gives the photon amplitude
$$
\Psi(k)=2\sin(\pi\alpha)\sqrt{W(k)}\,e^{-\pi\alpha k}.
$$
The exact two-oscillator count calculation in 26E applies to any balanced mode by the orthogonality argument in [26F §1](fixed-proof.md#1-reduction-and-claim). The hit probability differs from $|\langle V,\Psi\rangle|^2$ by at most $2d$. This is negligible compared with $a d^\alpha$.

Translate the frequency axis by $a$, setting $v_a(z)=V(a+z)$. Then
$$
\int |v_a|^2=1,\qquad\int e^{-2\pi z}|v_a|^2\le1,\qquad
\frac{\langle V,\Psi\rangle}{2\sin(\pi\alpha)\sqrt{a d^\alpha}}
=\int\bar v_a(z)\sqrt{W(a+z)/a}\,e^{-\pi\alpha z}dz .
\tag{4}
$$
Along a subsequence $v_a$ converges weakly in $L^2((1+e^{-2\pi z})dz)$ to a vector $v$. Both unit bounds hold for $v$, with possible loss of mass. The right side converges to $\int\bar v e^{-\pi\alpha z}dz$. The coefficient converges in the dual norm by dominated convergence since $W(a+z)/a\le C(1+z_+)$ for $a\ge1$, and $e^{-2\pi\alpha z}/(1+e^{-2\pi z})$ has two exponential tails.

Put $F=\mathcal F v$ and $F_a=\mathcal F[\sqrt{W(a+z)/a}\,v_a(z)]$. By (1), $\int(2+w)|F_a|^2\le L$. On compact frequency sets the extra factor tends uniformly to one. Hence the weak $L^2$ limit of $F_a$ is $F$, also the limit weakly in the weighted space after passing to a further subsequence. Crucially,
$$
\int |F_a|^2=\frac{\mathbb E_{|V|^2} W}{a}
\ge\frac{\mathbb E_{|V|^2} k}{a}\ge1.
$$
The last step follows by Jensen from $\mathbb E e^{-2\pi k}\le e^{-2\pi a}$. Thus $\int w|F|^2\le L-2$ even if $\|F\|<1$. This subtraction accounts for energy carried off to infinity by escaping components. Substituting $\|F\|=1$ without this argument could give a wrong bound.

By the exponential norm of $v$, $F$ is analytic on $-\pi<\operatorname{Im}s<0$ with upper and lower $L^2$ traces $F_0=\mathcal F v$ and $F_b=\mathcal F[e^{-\pi z}v]$. Their squared norms are each at most one. Conversely these are the Fourier relations of the $H^2$ strip, obtained by Fourier transforming the Cauchy–Riemann equation on horizontal lines and taking $L^2$ limits. The amplitude in (4) converges in modulus to $\sqrt{2\pi}|F(-i\pi\alpha)|$.

For reference the unconstrained maximum of $|\int v(z)e^{-\pi\alpha z}dz|^2$ is
$$
B_\alpha=\frac{[\alpha/(1-\alpha)]^{-\alpha}}
{2(1-\alpha)\sin(\pi\alpha)}.
$$
Apply Cauchy–Schwarz with weight $1+\lambda e^{-2\pi z}$, evaluate the remaining beta integral and minimize at $\lambda=\alpha/(1-\alpha)$. The equality vector proportional to $e^{-\pi\alpha z}/(1+\lambda e^{-2\pi z})$ makes both constraints equalities. In particular $4\sin^2(\pi\alpha)a d^\alpha B_\alpha$ equals the leading equivalent of the **all-effects** optimum in 26E. This fixes the denominator of (3) independently of the strip calculation.

## 4. The remaining optimization uses known strip interpolation

The point $-i\pi\alpha$ sees the two edges with harmonic measures $P(s)ds$ and $Q(s)ds$. These are obtained by mapping the strip to a half-plane by the exponential. For any function of this Hardy class,
$$
\log |F(-i\pi\alpha)|^2\le
\int P\log |F_0|^2+\int Q\log |F_b|^2 .
\tag{5}
$$
This is the Poisson inequality for the subharmonic logarithm. For instance apply it first to $\log(|F|^2+\epsilon)$ on interior substrips, where $F$ is bounded by the Fourier representation. Pass to the edge traces by $L^2$ convergence and then decrease $\epsilon$ to zero. The positive parts are controlled by the $L^2$ bounds. See the [prior interpolation results](sensitivity-protocol.md), especially Corso Thms. 1.3–1.6. The weighted theorem there assumes bounded weights. Here the argument can work directly with the unbounded $w$.

The optimal lower-edge density is $|F_b|^2=q_b$ by Jensen. On top, define $p_\kappa(s)=p(s)/[Z(\kappa+w(s))]$. It has mass 1 and $w$ moment $1/Z-\kappa$. For any competing density $D=|F_0|^2$ satisfying the mass and excess bounds, Jensen gives
$$
\int p\log(D/p_\kappa)\le\log\left[Z\int(\kappa+w)D\right]\le0 .
$$
Thus $p_\kappa$ maximizes the top term, also when some norm is lost. The excess increases strictly in $\kappa$ since its derivative is $\mathbb E_p[(\kappa+w)^{-2}]/Z^2-1>0$. It tends to zero as $\kappa\downarrow0$ since $w\sim s^2/2$ near zero. It tends to infinity with $\kappa$ by monotone convergence applied to $\mathbb E_p[w/(1+w/\kappa)]$ and $\kappa Z\to1$.

Both optimal moduli are achievable together. Extend half the logarithms of $p_\kappa$ and $q_b$ by the two Poisson kernels. They grow at most linearly in $|s|$ in absolute value and have finite harmonic averages. Add a harmonic conjugate on the simply connected strip and exponentiate. The resulting analytic function has the prescribed squared boundary moduli. Jensen bounds its squared modulus at every interior point by the Poisson average of the two boundary densities. Integrating horizontally shows uniformly bounded squared norms, hence it belongs to the strip Hardy space. Equality holds in (5). Dropping the cost constraint repeats this construction with $p$ and $q_b$. Dividing the two sharp values gives (3). A phase cannot exceed this comparison, and the constructed phase attains it.

## 5. Lifting this extremum back to actual oscillators

The limiting problem must be approximated by physical pairs for the reverse inequality. Choose a slightly smaller cap $2<L'<L$ and the optimizer just obtained. Both Fourier norm constraints equal one. Translate its spectral amplitude $v$ a small distance $\delta>0$ to the right. The physical-time modulus on the upper edge is unchanged, the lower squared norm becomes $e^{-2\pi\delta}<1$, and the squared target amplitude is multiplied by $e^{-2\pi\alpha\delta}$. This provides slack for the vacuum inequality.

For detail on regularity, first convolve $F(s)$ in the real direction with a narrow Gaussian. This multiplies $v$ by $e^{-\epsilon z^2}$, and convergence holds for both spectral norms by domination. On top there is also convergence in $L^2((1+\cosh s)ds)$ by continuity of translations and the bound on their norms by $e^{|t|/2}$ for translation by $t$. Then multiply the result by $e^{-\epsilon' s^2}$ on the strip. This preserves the two trace limits as $\epsilon'\downarrow0$ since the lower-edge multiplier has modulus at most $e^{\epsilon'\pi^2}$. The resulting spectral amplitude is a Gaussian convolution of a Gaussian-damped vector. It and its derivatives have Gaussian decay. The top trace and its derivatives also have Gaussian decay. Normalize its top norm to one, retaining both strict inequalities. Denote these regularized functions again by $v,F$.

For this fixed pair take $G_a(k)=v(k-a)/\sqrt a$. Now $N_+\to1$ and $N_-/d\to\int e^{-2\pi z}|v|^2<1$ by domination. The normalized amplitude in (4) has the required limit. The inverse smear is $g_a(s)=e^{-ias}F(s)/\sqrt{2\pi a}$. Its physical-time zero extension is smooth at both gate edges. By [26G Eq. 6](quiet-proof.md#4-can-a-genuine-interval-mode-attain-both-terms),
$$
\frac{R(E_++E_-)}{aN_+}
=\frac1{N_+}\int(1+\cosh s)|-iF(s)+F'(s)/a|^2ds
\longrightarrow \int(2+w)|F|^2 < L .
$$
The vacuum balancing step of 26G decreases the ratio and changes this upper cost by a relative $O(\sqrt d)$ at most. Its change in the normalized creation vector is $O(\sqrt d)$ or less, negligible compared with $\sqrt{a d^\alpha}$ since $\alpha<1$. Thus actual balanced modes attain arbitrarily close to the claimed leading fraction. Send $a$ to infinity first, then remove regularization and slack and take $L'\uparrow L$. No equality at a fixed finite budget follows.

## 6. What it costs to approach the full leading rate

The negative exponent in (3) is $-(1-\alpha)$ times the relative entropy of $p$ with respect to $p_\kappa$. It is strictly negative for finite $\kappa$. As $\kappa\downarrow0$, $Z$ diverges while $\int p\log(\kappa+w)$ stays finite, so the fraction tends to zero. At the other end, with $c_\alpha=\sin(\pi\alpha)/[\pi(1-\alpha)]$,
$$
L=c_\alpha\log\kappa+O(1),\qquad
1-\eta_\alpha(L)\sim\frac{\sin(\pi\alpha)}{\pi\kappa}.
$$
To check this, the variable $u=w(s)$ under $p$ has density
$c_\alpha/[(u+1-\cos(\pi\alpha))\sqrt{u(u+2)}]$ on $u>0$. Its tail is $c_\alpha/u^2+O(u^{-3})$. Thus $m=\mathbb E_p[u/(\kappa+u)]=(c_\alpha\log\kappa+O(1))/\kappa$, giving $L=2+\kappa m/(1-m)$. In the entropy write $\log(\kappa Z)=\log(1-m)=-m+O(m^2)$. Substituting $u=\kappa v$ in the remaining expectation gives leading term
$$
\frac{c_\alpha}{\kappa}\int_0^\infty\frac{\log(1+v)-v/(1+v)}{v^2}dv=\frac{c_\alpha}{\kappa}.
$$
Domination follows since $u^2$ times the density is bounded and the displayed integrand is integrable. Integration by parts gives the last equality. Hence retaining $1-\epsilon$ of the leading response costs $L=c_\alpha\log(1/\epsilon)+O(1)$ as $\epsilon\downarrow0$ **after** taking the rare-alarm limit. This does not establish a uniform joint expansion.

## 7. Numerical checks and failed variants

**Two routes to the limiting fraction.** [The solver](sensitivity.py) integrates (2) and (3), including the exact test $Z=1-2/\pi$ at $\alpha=1/2,\kappa=2$. Independently take a real linear combination of translated, unit-norm Gaussians $v_j(z)\propto\exp[-(z-t_j)^2/(2\sigma^2)]$. Put $N_{ij}=\exp[-(t_i-t_j)^2/(4\sigma^2)]$. The two other Gram matrices for the noise and excess inequalities are
$$
B_{ij}=N_{ij}e^{-\pi(t_i+t_j)+\pi^2\sigma^2},\qquad
W_{ij}=N_{ij}\left[e^{1/(4\sigma^2)}\cos((t_i-t_j)/(2\sigma^2))-1\right].
$$
The target has entries $h_j=\sqrt{2\sigma\sqrt\pi}\exp[-\pi\alpha t_j+(\pi\alpha\sigma)^2/2]$. For any convex combination $M$ of $N,B,W/(L-2)$, $h^T M^{-1}h$ is an upper bound **within that span** by Cauchy–Schwarz. Divide $M^{-1}h$ by its largest of the three constraint norms to get an actual feasible vector for the strip comparison. Both squared values are divided by $B_\alpha$. Diagonal rescaling improves conditioning. The optimization adjusts only the two free weights of the convex combination, with no target rate supplied to the optimizer.

[Resolution and range checks](sensitivity-basis.csv) include two L-BFGS-B line-search stops (status 2, both at $\alpha=1/2,L=3$). The computed in-span lower and upper values differed by less than $5\times10^{-9}$ in each. This does not certify floating-point accuracy. For $\alpha=3/4,L=4$, restricting centers to $[-2,14]$ left at least 0.00736 of the ratio unaccounted for. Refining the step alone made this worse. Extending both sides to $[-14,14]$ before refinement closed the discrepancy. The largest remaining best-basis discrepancy across 15 parameter pairs was below $6.5\times10^{-8}$ in this run. At the primary point it was $3.44\times10^{-8}$. [Tail checks](sensitivity-tail.csv) are illustrative at large $\kappa$ because subtraction of nearly equal probabilities loses precision.

**Actual finite oscillators.** [A separate program](sensitivity_finite.py) builds $G(k)$ as sums of Gaussians centered at the listed carriers and balances the full signed waveform. It calculates both overlaps $u,v$ of the photon with the normalized creation and annihilation directions, then uses $\rho+(1-\rho)(|u|^2+\rho |v|^2)$ from 26E. The independent time calculation integrates $2 f(t)/(1-it)^2$ on $[-1,1]$ for the two directions and the squared physical derivative for the combined frequency cost. The largest discrepancy across the ten inputs was below $4\times10^{-14}$. The [physical Fourier check](sensitivity-physical.csv) for single4 separately gives the two energy moments, in units of $aN_+/R$. The individual positive-frequency cost is 4.04486, hence that waveform fails the primary cap even before adding the opposite tail. The finite proposal with single4 uses a relaxed cap and is separate from the constrained construction.

A five-component sum was then explored at each of three widths, using SLSQP on the hit probability, capping the conservative combined cost at 3.9999 and the vacuum probability at $0.99999d$. All three meet both numerical constraints. These are constructive examples, not finite optima or confirmatory statistical comparisons. Their weights and the unconstrained single Gaussian examples are in [the input table](sensitivity-carriers.csv). The initial 26E positive-half-axis packet has no finite moment to put into that table.
