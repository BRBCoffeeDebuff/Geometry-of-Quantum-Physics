# 26J · Accuracy under a limit on the spring

[Reader overview](approx.md) · [Earlier results and frozen comparisons](approx-protocol.md) · [Receiver equations](receiver-proof.md)

The clock keeps turning faster just where the pulse becomes faint. To prove a limit, find a short time interval on which the target must turn more often than the oscillator can. To approach the limit, silence the pulse a little before that interval and use the remaining time for calibration.

## 1. Exact scope

Keep the mass-one oscillator and real local displacement coupling of [26I](receiver-proof.md#1-the-port), initially and finally free with angular frequency 1, in pulse units. Its bare angular frequency $\Omega$ is positive and bounded by $\Lambda$ throughout $[-1,1]$. Allow piecewise continuous $\Omega$ including jumps and continuously differentiable $g$ vanishing outside. No impulses in the oscillator momentum. Use natural final quadratures. The initial oscillator is in its ground state, independent of the input. Fix $0<\delta<1$ **independently of the accuracy**, $\eta=1-\delta$, $\int g^2=-\log\delta$. In the upper construction the initial seed contributes exactly $\sqrt\delta$ times its two initial coordinates.

For a target pair $\kappa$ and actual response $K$ in the original unit gate, put

$$
E^2=\sum_{i=1}^2\left\|\int j(t)\,[K_i(t)/\sqrt\eta-\kappa_i(t)]dt\,|0\rangle\right\|^2,\qquad
E_*(\Lambda)=\inf E .
$$

This root sum of vacuum variances is the one-particle norm error of the two real input smears. It can in principle be inferred by transfer tomography. The seed is excluded from this distance and included in the reported rates. Agreement on just two probabilities is much weaker.

Use the [26H coefficients](sensitivity-carriers.csv) for single4 or mix0 with the [corresponding width and squeeze](sensitivity-profiles.csv). Set $s=\log[(1+t)/(1-t)]$, $l=ds/dt=1+\cosh s$, and

$$
z(s)=\sum_j w_j e^{ic_js},\quad
v(s)=\left(b\Re z,b^{-1}\Im z\right)^T,\quad
b=\sqrt{(1-r)/(1+r)},\quad A=\det(v,v_s).
$$

Here $r$ denotes the small real balancing coefficient, **not** a probability. Write $e_0=\exp(-\sigma^2s^2/2)$ and $\kappa=N_0 e_0 v$ with $N_0^2\int e_0^2 A\,ds=2$. Signs agree with the raising mode in 26I. The norm follows by integrating products of Gaussians and cosines.

**Result for these two profiles.** Logarithms are natural, with frequency measured relative to the resting unit.

$$
\boxed{\displaystyle
\lim_{\Lambda\to\infty}
\frac{\log(1/E_*(\Lambda))}{(\log\Lambda)^2}
=\frac{\sigma^2}{2}.}
$$

The same leading rate is attained with bounded net free-endpoint vacuum work. The uniform bound depends on the fixed residual and profile. The switch bandwidth, transient excitation and number of jumps are unconstrained. This is a leading logarithmic result. The proof gives no optimal finite schedule.

## 2. Why arbitrarily fast sign switches do not evade the limit

After the substitution $Q=\sqrt D q$ in 26I, every component of $K$ is a common scalar multiple of a real solution of

$$
y''+(\Omega^2-g^4/4)y=0
$$

in laboratory time. The two homogeneous solutions are independent. Any constant invertible final transformation preserves this description. On an interval between two zeros, integration by parts gives $\int |y'|^2\le\Lambda^2\int y^2$. The Dirichlet inequality forces separation at least $\pi/\Lambda$. This form of Sturm comparison still holds across jumps since $y,y'$ are continuous.

Look at the strip $s\ge\log\Lambda+1$ for large $\Lambda$. Its physical duration is $2/(e\Lambda+1)<\pi/\Lambda$. Each homogeneous component has at most one zero there. Even a sign-changing $g$ therefore cannot make the product $K_1K_2$ exhibit four sampled nonzero signs that alternate in time. A common scalar enters that product squared.

In contrast, $v$ is periodic, never zero, and turns with positive angular speed bounded away from zero, as verified below. In a bounded stretch after the strip begins one can find four ordered subintervals of fixed positive $s$ length where $v_1v_2$ alternates sign and both component magnitudes exceed a fixed constant. Use four successive quadrant centers and the upper and lower speed bounds. In at least one whole subinterval the actual product never has the required strict sign, or selecting a successful point from each would contradict the preceding paragraph. At every point in this failed interval a component error has magnitude at least $C e_0$.

For a real error $f$ supported in the unit gate the exterior part of the [26I variance integral](receiver-proof.md#4-finite-comparison-and-incident-quantum-noise) gives $\operatorname{Var} j(f)\ge(2\pi)^{-1}\int |f|^2 ds$. Consequently for constants depending on the target,

$$
E\ge C_1\exp[-\sigma^2(\log\Lambda+C_2)^2/2].
$$

This lower bound even allows arbitrary seed distortion. It uses the two responses together. Oscillations in the sign of a single response would provide no such proof.

## 3. A positive spring on the active part

Retain $|s|\le S$. Taper to zero at $|s|=S+1$ by multiplying $e_0$ by $f(y)=10y^3-15y^4+6y^5$ with $y=\min(1,\max(0,S+1-|s|))$. Denote the resulting envelope by $e_S$, the calibrated pair by $k=N_S e_S v$, and normalize as before. The physical coupled part is $|t|\le t_*=\tanh((S+1)/2)$. Let $B_1=\det(v,v_{ss})$, $C=\det(v_s,v_{ss})$, $Z=\det(v,v_{sss})$ and

$$
P=\frac14+\frac{3C+Z}{2A}-\frac{3 B_1^2}{4A^2}.
$$

Use

$$
D=\delta+\frac{\eta N_S^2}{2}\int_{-\infty}^s e_S^2 A\,ds,\qquad
g=\sqrt{\frac{\eta l A}{2D}}N_S e_S,\qquad
\Omega^2=l^2 P+g^4/4.
$$

The fundamental matrix $B(t)$ for $(Q,Q')$ has first row $(v_2,-v_1)/\sqrt{lA}$ and second row the time derivative of that row. Its determinant is one. To check the equation use $v_{ss}=-(C/A)v+(B_1/A)v_s$, $A_s=B_1$, $A_{ss}=C+Z$. Division by $\sqrt A$ eliminates the first derivative, and the time change adds $\{s,t\}/2=l^2/4$. Thus each column solves the homogeneous equation above. The kick in coefficient coordinates has direction $v$ and strength $\sqrt{2D}g/\sqrt{lA}$. Preparing by $B(-t_*)$ and finishing by $B(t_*)^{-1}$ in the free margins therefore gives

$$
r_{\rm final}=\sqrt\delta\,r_{\rm initial}+\sqrt\eta\int k(t)j(t)dt.
$$

**Positivity check.** For the single carrier $A=c$, $P=1/4+c^2$. For mix0, $A,C,Z$ are polynomials in $x=\cos(s/2)$, summing cosines of difference frequencies with coefficients $w_iw_j$ times, respectively, $c_j,c_i c_j^2,-c_j^3$. Also $B_1^2=(1-x^2)A_x^2/4$. On each of 32 equal subintervals of $[-1,1]$, expand $A$ and $A^2P$ about its midpoint with the local variable scaled to $[-1,1]$. Constant term minus the absolute sum of all others is a lower bound. [Rational arithmetic](approx_control.py) on the stored decimal weights gives $A>1.39$, $A^2P>14.09$. This is a check over a continuum for these coefficients. It also proves the angular assumptions in §2. The peak core frequency is $O(e^S)$ and $g$ stays bounded for fixed $\delta$, since the Gaussian beats every power of $l$.

## 4. The margins fit

Each margin has width $w=1-t_*=2/(1+e^{S+1})$. On each, $g=0$ and the required matrix $M$ is $B(-t_*)$ or $B(t_*)^{-1}$. Both have norm $O(w^{-1/2})$ by the explicit formula. Here is a constructive bound using positive springs only.

Let $L=C_0(1+|\log w|)/w$ with $C_0$ a sufficiently large constant. Change coordinates by $T=\operatorname{diag}(\sqrt L,1/\sqrt L)$. The singular value decomposition of $TMT^{-1}$ can be written as two plane rotations around $\operatorname{diag}(a,1/a)$ with $1\le a\le C L/\sqrt w$, since the determinant is one. A frequency $L$ produces a clockwise rotation in these coordinates. A pair of successive quarter periods at $L$ and $L/r$ produces $-\operatorname{diag}(r,1/r)$. Choose $n=\max(1,\lceil\log_2 a\rceil)$ and $r=a^{1/n}$, absorb the signs into a rotation and repeat $n$ times. Total time is at most $(4\pi+3\pi n/2)/L$. Since $n=O(1+|\log w|+\log C_0)$ there is room for a final full period at frequency at most $L$ by taking $C_0$ large. The exact gate length is respected.

The [implemented schedule](approx_control.py) starts with a smaller trial $L$ and increases it by factors of 1.25 until the sequence and full turn fit. This respects the same order bound. Arbitrarily fast frequency jumps are an explicit control assumption. Rounding them off without increasing the cap is a separate approximation problem. At the first jump from unit frequency to $L$ the ground-state mean energy immediately becomes $(1+L^2)/4$ in pulse units. The state has not yet moved. This transient demand in the **given construction** is large. No lower bound of this size on every possible construction follows.

The normalized difference $k-\kappa$ has ordinary $H^1(ds)$ norm at most $C(1+S)^m e^{-\sigma^2 S^2/2}$ for some integer $m$. This follows by estimating the two Gaussian tails and the normalization change, which is of second order in tail amplitude. From [26E §1](local-proof.md#1-resolve-the-photon-in-the-interval-coordinate), the variance for a real smear in $s$ is

$$
\frac{1}{4\pi}\int_{\mathbb R} |p|\coth(\pi |p|)|\widehat f_s(p)|^2dp ,
\qquad \widehat f_s(p)=\int f(t(s))e^{ips}ds .
$$

The weight is bounded by a constant times $1+p^2$, so the same error estimate holds for $E$. The combined peak cap grows no faster than $C(1+S)e^S$. Taking $S=\log\Lambda-2\log\log\Lambda$ for large $\Lambda$ gives the required leading term. Together with §2 this proves the limit. The proof applies also if one requires the seed to be passed with precisely the stated attenuation. It gives no sharp second term.

## 5. Bounded net work is compatible with a large temporary energy

The two margin transformations act while the line is disconnected. At the end we have a unit-frequency oscillator and a free line, as at the start. Write $V$ for the vacuum covariance of the normalized pair $k$. The final excess oscillator energy on vacuum input is $W_r=\eta(\operatorname{tr}V-1)/2$. During the active part resolve the solution in the $B(t)$ basis. With $U(t)=k(t)/D(t)$ the displacement times coupling takes the form

$$
gq=\sqrt{\eta\delta/2}\ (U_2,-U_1)\,r_{\rm initial}+
\sqrt2\int P_f(t,u)j(u)\,du,\quad
P_f=\frac{\eta}2\det(k(u),U(t)){\bf1}_{u<t}.
$$

This yields the seed and continuum radiation formulas of [26I §5](receiver-proof.md#5-where-the-switching-energy-goes), now with seed transform of $\sqrt{\eta\delta/2}\,(U_2-iU_1)$ and unit resting frequency. Extend by zero and put $L_d=\partial_t+\partial_u$. Taking both frequency signs for the seed and using $\omega^2\nu\le 4(\omega+\nu)^3/27$ on the positive quadrant gives

$$
W_s\le\frac{\eta\delta}{2}\int |U'(t)|^2dt,\qquad
W_f\le\frac{16}{27}\|L_d P_f\|_2\|L_d^2P_f\|_2 .
$$

All derivatives here use physical time. The smears and their first two derivatives converge uniformly on zero extension to the full Gaussian expressions. Every physical derivative introduces at most polynomial factors in $s$ and exponentials of $|s|$, dominated by the Gaussian. The taper has bounded first and second derivatives in $s$. The same convergence holds for $D,D',D''$ from the area formula and hence for $U$ through order two, since $D\ge\delta$. The diagonal boundary is tangent to $L_d$. Consequently the displayed right sides are bounded. Applying the norm estimates to differences of the radiation amplitudes also proves convergence of the actual energies in the ideal free-endpoint definition. No claim of a regular limiting control follows. The estimates need not be uniform as $\delta$ approaches zero.

[Quadrature](approx_work.py) of the **upper bounds** uses Simpson accumulation of $D$ and time derivatives of the known profiles. Trapezoidal integration of derivatives over the ordered time triangle uses 64 and 128 samples per unit $s$. The integrands vanish on the diagonal. For single4 at $S=4$ the total bound estimates are 23.3307 and 23.3308. They are neither measurements nor certified upper enclosures with numerical errors included. Compare the initial jump energy of about $3.22\times10^6$. Perfectly reversible recovery of control energy is an idealization. The estimates do not bound the sum of all positive increments supplied by a dissipative controller.

## 6. What a counter would report

Assume an independent measurement projecting the final oscillator onto its ground state or the complement. For the normalized pair $Z=\int k j$, set $M=\langle0|Z|1_\beta\rangle$ and $C=\delta I_2/2+\eta V+I_2/2$. The probabilities of **nonempty** are

$$
p_{\rm vac}=1-(\det C)^{-1/2},\qquad
p_{\rm photon}=1-\frac{1-\eta M^\dagger C^{-1}M}{\sqrt{\det C}} .
$$

Indeed the centered vacuum characteristic function is Gaussian with covariance $C-I_2/2$. Commuting the photon operators through the Weyl operator multiplies it by $1-\eta|\xi^T M|^2$. The ground-state overlap integrates this against $e^{-|\xi|^2/4}d^2\xi/(2\pi)$. The second Gaussian moment is $C^{-1}$ times the normalization. If the last calibration is omitted, transform the covariance before adding $I_2/2$ by $B(t_*)$ on the left and its transpose on the right, and transform the photon vector likewise. Free rotation in the remaining margin leaves the projection unchanged. The detector model stops at the independent measurement postulate.

**Checks and error sources.** [Rate solver](approx.py) evaluates $V,M$ first via the stretched-coordinate spectrum above and the transform in [26E](local-proof.md#1-resolve-the-photon-in-the-interval-coordinate), then via the real-space variance including the exterior of the physical support and the physical transition integral in [26I §4](receiver-proof.md#4-finite-comparison-and-incident-quantum-noise). The two smears have opposite parity, so the off-diagonal symmetrized covariance is zero. The FFT uses 64 or 128 points per unit on periods 48 and 64. The real-space calculation uses 16 or 32 Gauss nodes per unit. The [largest probability difference](approx-rates.csv) is below $7\times10^{-10}$. For the fixed full profiles, writing $d,u,v$ for the 26H columns dark, u and v gives $C=(1+\eta d/(1-d))I_2$, $M^\dagger M=(u^2+dv^2)/(1-d)$ up to stored coefficient rounding. This is the benchmark at the same attenuation. At $S=10$ probability discrepancies are below $10^{-12}$. Very small waveform errors for single4 approach floating-point precision. The analytic limit uses neither these digits nor a fit.

An early implementation put the full Gaussian normalization factor $\sqrt{\pi}/\sigma$ upside down in the **distance** reference. It predicted a nonvanishing error around 1.36 for single4 even though the independently normalized waveforms and rates converged. The integrated area fixes $N_0$ in §1. The corrected [table](approx-rates.csv) includes both normalization factors. The [physical ODE](approx-ode.csv) uses DOP853 in $s$ for $q,p,D$, relative and absolute tolerances $10^{-9},10^{-11}$ and the 26I real drive, with three step limits. The basis is used only for the initial and final calibration, independent of propagation. Maximum tested transfer error below $4\times10^{-9}$. Direct products of the [switch matrices](approx-synthesis.csv) reproduce their calibration separately to relative entry error below $5\times10^{-9}$ over both profiles and the nine cutoffs. Printed finite schedules can amplify small control errors. Numerical tests of the continuum and the finite sequences are separate from experimental validation.
