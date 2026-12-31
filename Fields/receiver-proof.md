# 26I · Inverse design and endpoint work on a lossless line

[Start with the picture](receiver.md) · [Screen and protocol](receiver-protocol.md) · [Code and tables](README.md)

## 1. The port

In brief, the receiving oscillator has two coordinates. A small impulse at an early time affects both final coordinates differently from a late impulse. Plot these two sensitivities as a moving arrow. Its direction measures oscillator phase and its swept area measures how much of the original oscillator has been replaced. This makes the inverse problem possible.

Take a unit-speed half-line with unit wave impedance and endpoint displacement field $\phi(0,t)$. The oscillator has unit mass, coordinate $q$, mechanical momentum $p=\dot q$ and positive bare squared frequency $\Omega^2$. Work in units of the pulse time $\tau$ and of $\hbar$ for action. Thus angular frequencies scale as $1/\tau$, $g$ as $1/\sqrt{\tau}$ and the final energies below as $\hbar/\tau$. Use the classical action

$$
\int dt\left[\frac{\dot q^2-\Omega^2 q^2}{2}
+\frac12\int_0^\infty(\phi_t^2-\phi_x^2)\,dx+g q\,\phi_t(0,t)\right].
$$

Treat $g,\Omega$ as prescribed, with $g$ zero outside $[-1,1]$, at least continuously differentiable, and the oscillator free at each end. Set $\phi=F(t+x)+G(t-x)$ and $b=gq$. The boundary variation gives $\phi_x(0,t)=\dot b$, so $G'=F'-\dot b$. Use $j=\sqrt2 F'=J/\sqrt{2\pi}$ in the [26E convention](local-proof.md#statement-and-units). The complete forward equations are

$$
\dot p+g^2p+(\Omega^2+g\dot g)q=\sqrt2 g j,\qquad j_o=\sqrt2 G'=j-\sqrt2\dot b .
$$

This is the bright channel of the derivative coupling in [Lin Eq. 13](https://arxiv.org/pdf/1806.00816). The other channel of a two-sided line would not be measured. Direct differentiation gives the classical power identity

$$
\frac{d}{dt}\frac{p^2+\Omega^2q^2}{2}+\frac{j_o^2-j^2}{2}
=\frac{(\Omega^2)'}2q^2-\dot g q(\sqrt2j-\dot b).
$$

Fixed controls give zero external power. The work includes the change in the coupling. Quantum mechanically we use only the scattering map and normal-ordered **free endpoint** energies, avoiding any prescription for multiplication of fields at a single time.

For a symplectic check write $u\wedge v=u_1v_2-u_2v_1$ on two real solutions. Then $(q\wedge p)'=2b\wedge F'-b\wedge b'$ and with $G=F-b$,

$$
G\wedge G'-F\wedge F'=-(F\wedge b)'-(q\wedge p)'.
$$

The boundary term vanishes on integration. This proves conservation of the canonical form on oscillator plus wave packets, modulo the constant potential. The map is invertible by solving backward with $F'=G'+b'$. Use the free field quantization on incoming packets and an independent oscillator with $[q,p]=i$. In particular $[j(t),j(u)]=i\delta'(t-u)$. The finite radiation estimates in §5 also control creation coefficients for the polynomial examples.

## 2. Which temporal pair can be received?

Let $\Phi(v,t)$ be the two-by-two homogeneous propagator in $(q,p)$ and $S$ a constant real output calibration of determinant one. The vector at the end, after calibration, is

$$
S\Phi(1,-1)\binom{q(-1)}{p(-1)}+\int K(t)j(t)\,dt,\qquad
K=\sqrt2 g S\Phi(1,t)e_p,\quad e_p=(0,1)^T .
$$

Write $D(t)=\det\Phi(1,t)=\exp(-\int_t^1 g^2)$ by the trace rule. Differentiating in the lower time gives $\partial_t\Phi(1,t)e_p=\Phi(1,t)(-1,g^2)^T$. Hence

$$
\boxed{\tfrac12\det(K,K')=g^2D=D'.}
$$

A real time pair $\kappa$ has canonical normalization if $\int\det(\kappa,\kappa')/2=1$, since this equals the commutator of the smeared pair divided by $i$. For a raising operator $J(f)=(X-iY)/\sqrt2$ use $\kappa=\sqrt{4\pi}(\Re f,-\Im f)^T$. With $K=\sqrt\eta\,\kappa$ one must have

$$
\delta=D(-1)=e^{-\int g^2},\qquad \eta=1-\delta,\qquad
D(t)=\delta+\frac{\eta}{2}\int_{-1}^t\det(\kappa,\kappa')\,du.
$$

The determinant $\delta$ measures residual canonical area. Singular values of the seed transfer can differ. There is no perfect replacement at finite integrated squared coupling. For $|g|\le G_0$ the residual is at least $e^{-2G_0^2}$. If $\eta>0$, the local signed area must be strictly positive wherever the target is nonzero. This survives every constant canonical calibration, including a squeeze.

**Counterexample.** Use a positive multiple of $(1-t^2)^3(\cos\theta,\sin\theta)$ with $\theta=t^3-t/10$. The weighted mean of $t^2$ under $(1-t^2)^6$ is $1/15$, so the mean angular rate is $1/10>0$. The pair can be canonically normalized. Its rate is negative around zero. No displacement coupling of the above type can collect it with any positive $\eta$. A stall with nonzero radius also fails. At an interior zero the direction on either side must extend to the same unoriented line by continuity of $\Phi(1,t)e_p$.

**Sufficiency for a regular rotating pair.** Let $\kappa=H(\cos\theta,\sin\theta)^T$, $H$ real, $\theta'>0$, with $\int H^2\theta'/2=1$. Assume $H$ is smooth enough to switch $g$ off differentiably at the ends, and $\theta$ is $C^3$ with derivative bounded away from zero on the closed gate. Choose $0<\eta<1$. The necessary controls on the nonzero part, up to a constant sign of $g$ on a connected part, are

$$
g=\sqrt{\frac{\eta}{2D}}H\sqrt{\theta'},\qquad
\Omega^2=\theta'^2+\frac12\{\theta,t\}+\frac{g^4}{4},\qquad
\{\theta,t\}=\frac{\theta'''}{\theta'}-\frac32\left(\frac{\theta''}{\theta'}\right)^2 .
$$

Require positivity if only stable bare springs are allowed. For a proof put $Q=\sqrt D q$. The differentiated terms in $g$ cancel and

$$
Q''+(\Omega^2-g^4/4)Q=\sqrt{2D}g j .
$$

The real functions $u=\cos\theta/\sqrt{\theta'}$, $v=\sin\theta/\sqrt{\theta'}$ have Wronskian one and solve the homogeneous equation by [Kummer's identity](https://arxiv.org/pdf/2209.14561). Resolve $(Q,Q')$ in the fundamental matrix with columns $(u,u')^T,(v,v')^T$. An impulse changes those coefficients by $\sqrt{2D}g(-v,u)^T$. At the final time $D=1$, $D'=0$. Invert the final matrix and rotate by $-\pi/2$ to obtain exactly $K$. Conversely the two impulse coefficients after division by $\sqrt{2D}g$ must be constant combinations of homogeneous solutions with Wronskian one. The area identity fixes their normalization to $1/\sqrt{\theta'}$. Substitution forces the displayed spring. No uniqueness of the spring is asserted on blind intervals. A nonorthogonal $S$ is an output coordinate change. Applying it as a physical gate may cost work.

## 3. The two proposed 26H inputs

Even when the radius tends to zero, a nonzero pair collected by bounded controls has a limiting line at the endpoint. Indeed $[K(t)]=[S\Phi(1,t)e_p]\to[S e_p]$ in real projective space, along times with $K(t)\ne0$. This only needs the homogeneous coefficients integrable there. Any fixed invertible change of basis preserves this condition.

Both [26H examples](sensitivity-carriers.csv) fail. In single4 the phase is $a s$ with $a=2.111364\ldots$ and $s=\log[(1+t)/(1-t)]$. Its line winds without limit. Before balancing, direct substitution gives $\Omega^2=(4a^2+1)/(1-t^2)^2+g^4/4$. In mix0 the unbalanced vector is proportional to the real and imaginary parts of $z(s)=\sum w_k e^{ic_ks}$. The carriers are half-integers. Along $s=4\pi n$ the direction is real since $\sum w_k>1.62$. Along $s=4\pi n+\pi$ the imaginary part of $z$ is below $-0.89$. The two lines differ. The Gaussian envelope is nonzero at both sequences and the balancing correction is invertible. The endpoint obstruction holds even if the control tolerates negative spring constants of bounded size.

This failure can be missed by checking only rotation sign. [Direct check](receiver-filters.csv) samples $\Im(\bar z z')$ on one period for mix0. Its derivative is bounded by $(\sum |w|)(\sum |w|c^2)+(\sum|w|c)^2$. The sample minimum minus this bound times half the step is above 1.36, up to floating-point rounding. The line-limit argument uses only two phases and requires no numerical sign certification. Approximation by a regularized edge remains a separate question.

## 4. Finite comparison and incident quantum noise

Set $h(t)=(1-t^2)^m$ on the gate and zero elsewhere, $m\ge3$ integral. Let $I=\int h^2=\mathrm B(1/2,2m+1)$, $\theta=ct$ with $c>0$ fixed and $H=\sqrt{2/(cI)}\,h$. Thus $D=\delta+\eta\int_{-1}^t h^2/I$, $g=\sqrt{\eta/I}\,h/\sqrt D$, $\Omega^2=c^2+g^4/4$. For $g=0$ this is a free oscillator of frequency $c$. In natural quadratures $r=(\sqrt c q,p/\sqrt c)^T$ the only final calibration needed is a rotation. Writing $R_\gamma$ for counterclockwise rotation and $Z=\int\kappa j$,

$$
R_{c-\pi/2}r(1)=\sqrt{\delta}\,R_{-c-\pi/2}r(-1)+\sqrt{\eta}\,Z .
$$

This follows directly from the retarded sine propagator for $Q$. The 26E incoming photon has $\beta(\omega)=2\sqrt\omega\,e^{-\omega}$. For a ground-state receiver write $V$ for the symmetrized vacuum covariance of $Z$, and $M=\langle0|Z|1_\beta\rangle$. Then

$$
V_{ij}=\Re\int_0^\infty\frac{\omega}{2\pi}\widehat\kappa_i(\omega)^*\widehat\kappa_j(\omega)\,d\omega,\qquad
M=\int\frac{2\kappa(t)}{\sqrt{2\pi}(1+it)^2}dt,\qquad
\widehat h(\omega)=\int h(t)e^{i\omega t}dt.
$$

The final vacuum covariance is $\delta I_2/2+\eta V$. On the photon add $2\eta\Re(MM^\dagger)$ by commuting the incoming annihilator and creator through the two field factors. For an independent thermal seed replace $1/2$ by $1/2+\bar n$. For a squeezed seed rotate its covariance as in the transfer formula. These are centered ensembles. A known displacement also contributes a mean. There is no event conversion here.

Parity makes $V$ diagonal. [Two evaluations](receiver.py) use $\widehat h(z)=2^{m+1}m!\,j_m(|z|)/|z|^m$ with the spherical Bessel function, and the real-space identity $\int_0^\infty\omega|\widehat f|^2d\omega=\tfrac12\iint_{\mathbb R^2}(f(t)-f(u))^2/(t-u)^2\,dt\,du$ for a real component. It follows by Plancherel and $\int_{\mathbb R}(1-\cos z)dz/z^2=\pi$. The omitted exterior of the time square would contribute $2\int f(t)^2/(1-t^2)dt$ on the right, so the code includes it.

For the direct displacement check use initial vectors $(1,0),(0,1)$ of $r$ separately and then a zero seed driven by $j=\cos(2t+0.2)+0.6\sin(5t)$ during the gate. The original second-order equations, without the integrating-factor substitution, give [all responses](receiver-ode.csv). The broken control leaves $\Omega^2=c^2$ throughout. It preserves the area rule. It changes the sampled mode.

## 5. Where the switching energy goes

With both inputs in their ground states the final free energy above the joint initial vacuum is the net quantum work of the prescribed switch. This definition omits the cost of the controller, any readout and any energy dissipated outside the ideal line. No subtraction of a guessed time-dependent vacuum is required. For this family the endpoint oscillator energy above its ground value is

$$
W_r=\frac{c\eta}2(\operatorname{tr}V-1).
$$

To calculate radiation write

$$
B(t)=g(t)\sqrt{\delta/D(t)},\qquad
P(t,u)=\frac{\eta h(t)h(u)}{c I D(t)}\sin(c(t-u))\,{\bf1}_{-1<u<t<1}.
$$

The solution for $b=gq$ is $B(t)[r_1(-1)\cos(c(t+1))+r_2(-1)\sin(c(t+1))]/\sqrt c+\sqrt2\int P(t,u)j(u)du$. For $\omega>0$, Fourier transforming the outgoing current gives

$$
a_o(\omega)=a(\omega)+i\sqrt{\omega/\pi}\,\widehat b(\omega).
$$

The seed creation coefficient has modulus $\sqrt{\omega/(2\pi c)}|\widehat B(\omega+c)|$. The continuum creation kernel is $i\sqrt{\omega\nu}\,\widehat P(\omega,\nu)/\pi$ where both exponents have positive sign. The two inputs are independent, so there is no interference in the vacuum occupation. Multiplying by $\omega$ and integrating yields

$$
W=W_r+W_s+W_f,\qquad
W_s=\frac1{2\pi c}\int_0^\infty\omega^2|\widehat B(\omega+c)|^2d\omega,\quad
W_f=\frac1{\pi^2}\iint_{\omega,\nu>0}\omega^2\nu|\widehat P(\omega,\nu)|^2d\omega\,d\nu .
$$

$s$ labels the initial oscillator's contribution to the outgoing wave, $f$ the incoming continuum's contribution. A passive rotating-wave memory has no such creation terms. It is a different interaction.

For fixed $\delta>0$ all these energies are finite. In particular $L=\partial_t+\partial_u$ is tangent to the edge $t=u$ and never differentiates the jump in the indicator across that edge. $P,LP,L^2P$ belong to $L^2$ on zero extension. The remaining edges are regular because $h,h'$ vanish there. On the positive quadrant $\omega^2\nu\le(\omega+\nu)^3$. Cauchy–Schwarz and two-dimensional Plancherel give $W_f\le4\|LP\|_2\|L^2P\|_2$. Likewise $\omega\nu\le(\omega+\nu)^2$ controls the unweighted number integral. The seed term is regular at zero and its high-frequency integral converges by $B\in H^1$. Thus the creation part is Hilbert–Schmidt. Together with the invertible symplectic map on packets this permits free Fock scattering. Equivalently the positive-frequency part is bounded by symplectic conservation and the bounded creation part, and the inverse follows by time reversal of the real equations. This does not construct a microscopic device with a pointwise Hamiltonian.

## 6. Leading work for small residual

**Claim within the matched polynomial family.** Hold $m\ge3$ and $c>0$ fixed. Write

$$
a=2m+1,\qquad \ell=\left(\frac{\delta I a}{\eta\,4^m}\right)^{1/a},
\qquad F_m(y)=\frac{y^m}{1+y^a}.
$$

As $\delta\downarrow0$ the **total** work satisfies

$$
\boxed{\displaystyle W\sim W_s\sim\frac{a}{2c\ell^2}\int_0^\infty |F_m'(y)|^2dy.}
$$

This is a cost of approaching a specified exact transfer with these controls. Changing the receiver, the allowed mismatch, seed preparation, end frequency or high-frequency dispersion can change the conclusion.

**Proof.** By differentiation of $1/D$, $\|B\|_2^2=\eta$. Since $B$ is real, shifting the positive frequency integral gives $2cW_s$ equal to the squared Fourier multiplier norm of $(|\xi|-c)_+$ on $B$ with Plancherel measure. Therefore

$$
\frac{(\|B'\|_2-c\sqrt\eta)_+^2}{2c}\le W_s\le\frac{\|B'\|_2^2}{2c}.
$$

Put $x=t+1$. Near zero $h=x^m(2-x)^m$ and $D=\delta+\eta\,4^m x^a(1+O(x))/(aI)$. Thus $\sqrt{\ell/a}\,B(-1+\ell y)$ tends to $F_m(y)$ together with its first derivative in $y$. To justify the norm limit, $D\asymp(\ell+x)^a$ uniformly on $[0,2]$ for $\delta$ small, and $|D'|\le C x^{a-1}$. With $|h'|\le Cx^{m-1}$ the scaled derivative is bounded by $C(1+y)^{-m-2}$ on zero extension. Dominated convergence gives $\ell^2\|B'\|_2^2\to a\int|F_m'|^2$. The multiplier bounds coincide to leading order.

The incident continuum cannot cancel that energy. To show it is lower order put $z=u+1\le x$ and $\rho=\ell+x$. Differentiating $D^{-1}$ up to order $k=2$ costs at most $C\rho^{-a-k}$ using also $|D''|\le C x^{a-2}$. Along $L$, $\sin(c(x-z))$ is unchanged and bounded by $C\rho$. Each derivative of either envelope costs at most one inverse power of $\rho$ from its bound $C\rho^m$. Hence $|L^kP|\le C\rho^{-k}$ for $k=0,1,2$. Integrating with measure $x\,dx$ after bounding the inner integral gives

$$
\|LP\|_2=O(\sqrt{\log(1/\ell)}),\qquad \|L^2P\|_2=O(1/\ell).
$$

The bound in §5 gives $W_f=o(\ell^{-2})$, while $W_r=O(1)$. This proves the claim. In particular $W$ scales as $\delta^{-2/7}$ for the cubic pulse. Removing the seed by fiat deletes the leading effect and breaks the oscillator commutator at every finite $\delta$.

**Bandwidth.** On $x=\ell y$, $\sqrt\ell\,g$ tends to $\sqrt a\,y^m/\sqrt{1+y^a}$ with derivative in $y$. The derivative has a uniform square integrable bound $C(1+y)^{-3/2}$ by the same estimates. Thus $\int|g'|^2$ has order $\ell^{-2}$, while $\int g^2=\log(1/\delta)$. The root mean square angular frequency of the switch grows as order $1/(\ell\sqrt{\log(1/\delta)})$. Peak $g$ and $\Omega$ have orders $\ell^{-1/2}$ and $\ell^{-1}$, respectively. None of the nonzero compact switches has a strict Fourier cutoff. The divergence concerns this mathematical continuum limit.

## 7. Numerical challenges

* The [ODE tests](receiver-ode.csv) use DOP853, relative and absolute tolerances $2\cdot10^{-8}$ and $2\cdot10^{-10}$, with maximum steps $1/12,1/32,1/80$. At the finest step the worst intact transfer or balance error over seven cases is below $6\cdot10^{-14}$. The broken primary has a 0.0571 wave error and 0.1938 seed matrix error with a correct determinant. The [vacuum and photon checks](receiver-noise.csv) agree to $8\cdot10^{-14}$ in the reported quantities.
* The [work code](receiver_work.py) first failed. Using the entire positive square up to the Nyquist edges in a sampled two-dimensional transform gives $W_f=0.6064,0.4135,0.3139$ as time resolution doubles at fixed padding 4. The diagonal kink makes a copy of opposite-sign spectral weight fold into the high positive corner. The observed total change between the last two exceeds 6%. The failed estimate survives as **field_full_box** in the [table](receiver-work.csv). At half the Nyquist limit on each axis the values become 0.2120, 0.2122, 0.2123. The cutoff still tends to infinity. The three-quarter box is a separate sensitivity check.
* With 256 time samples and padding multiples 2, 4, 8 and 12, spacing $\pi/\mathrm{pad}$, the retained field contribution runs 0.20046, 0.21224, 0.21504, 0.21555. [Direct Gauss integration](receiver-triangle.csv) on $0<z<x<2$ and the positive frequency square gives 0.216029 at cutoff 96. At cutoff 48 it gives 0.216026. The last padded and triangle total energies differ by 0.036%. We reuse the same one-dimensional radiation integral for both totals and check its derivative moment against a time integral. Refinement is numerical evidence, with no certified finite-grid error. The smallest residuals at fixed grid still poorly resolve the **subleading** continuum term.
* The [edge test](receiver-edge.csv) evaluates $\|B'\|_2$ independently on intervals split at $\ell,2\ell,\ldots$ by 64-point Gauss quadrature. It compares the two bounds for $W_s$ with the coefficient integrated by beta functions after expanding $F_m'^2$. At $\delta=10^{-36}$ both ratios are within 0.025% of one for $m=3,4$. At $\delta=0.01$ even the upper ratio for $m=3$ is only 0.5242. Use finite calculations there. The extreme small-residual checks apply to the seed term. The statement for total work uses the proof.
