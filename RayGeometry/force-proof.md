# 34E · Static response, excess energy and distance

[Physical picture and decision rule](force.md) · [Prior results](force-protocol.md) · [Code](force.py)

## 1. A finite change of force

Use a convex open ball of controls $x\in\mathbb C^m$, viewed as $2m$ real coordinates. Work in one fixed time unit with energies divided by the reference action times angular frequency. On a common dense form domain let
$$
H(x)=H_0-V(x)
$$
be lower bounded self-adjoint Hamiltonians with real-linear form dependence $V$. Assume differentiable attained ground energies $e(x)$, normalized unique ground rays $\psi_x$, and $e(0)=0$. Expectations below are form expectations. The gap $g(y)$ is a lower bound for the spectrum above the ground at $y$ in a space containing all preparations under consideration.

For each fixed $x$, the affine function $y\mapsto\langle H(y)\rangle_x$ majorizes $e(y)$ and agrees at $x$ by the variational principle. Hence
$$
De(x)[v]=-\langle V(v)\rangle_x,\qquad
\langle H_0\rangle_x=e(x)-De(x)[x].
$$
This does not need differentiability of the ground vector. The force source performs mean work $De(x)[y-x]$ in an ideal instantaneous change. The energy above the new ground is work plus $e(x)-e(y)$, which is nonnegative even when work is extracted. By the spectral theorem,
$$
\begin{aligned}
g(y)(1-|\langle\psi_y,\psi_x\rangle|^2)
&\le R(x,y)=\langle H(y)\rangle_x-e(y)\\
&=e(x)+De(x)[y-x]-e(y).
\end{aligned}
$$
This is the Bregman divergence of the convex function $-e$ evaluated at $y$ relative to $x$. Reverse the settings and take the better upper bound if both gaps are known. The first inequality is [standard certification](force-protocol.md). No bounded upper spectrum is needed for this direction.

For $e\in C^2$, write $v=y-x$. Then $R$ is the integral of $-D^2 e(x+tv)[v,v]$ with weight $1-t$ from 0 to 1. Thus $0\le-D^2e\le 2g_* I$ in real coordinates and $g(y)\ge g_*>0$ suffice for the unit distance inequality. Pointwise curvature and gap control with $-D^2e(x)\le 2g(x)I$ also suffice locally in the infinitesimal limit if a continuous positive gap bound is available. Partition a compact segment finely, use the uniform continuity and positive minimum of that bound, and sum the resulting chord lengths by the triangle inequality. The chord is a constant multiple of Hilbert–Schmidt distance of projectors.

## 2. When both inputs to the clock theorem follow

Assume the stronger calibration $e(x)=-\|x\|^2$ throughout the ball, $g(x)\ge1$, and covariance
$$
e^{-itH_0}H(x)e^{itH_0}=H(e^{-it}x).
$$
Then $R(x,y)=\|x-y\|^2$ and $\langle H_0\rangle_x=\|x\|^2$. The spectral bound gives chord contraction. Uniqueness of the ground gives ray covariance. Since $H_0\ge0$, [34A](clock-proof.md) applies with $A=I$. In the vacuum-positive gauge,
$$
\langle\psi_x,\psi_y\rangle=
\exp\big[-(\|x\|^2+\|y\|^2)/2+\langle x,y\rangle\big].
$$
The covariance concerns a whole family of driven Hamiltonians. A static force along one real direction alone does not supply it. Independently normalized quadratures, conversion from the measured signal to force, positive clock, pure ground preparation, linear coupling, response over a ball and a calibrated gap all carry physical content. Replacing a measurement of distances with these requirements need not reduce the number of assumptions.

For $e(x)=-\langle x,Ax\rangle$ with unequal frequencies and the matching clock, the elementary bound gives $d^2\le\langle x-y,A(x-y)\rangle/g(y)$. A global smallest frequency can be much too small to supply the unit coefficient. A gapless continuum can make this test vacuous. Adding an inaccessible independent spectator of splitting $\epsilon$ makes the full gap at most $\epsilon$ without changing any prepared overlap. A degenerate ground only bounds leakage from the whole ground space. For example, encoding orthogonal labels in a free zero-energy doublet costs nothing. None of these examples by itself decides whether the gap is necessary for the inference in §2.

## 3. Standards and controls

* For $H_0=a^\dagger a$ and $V(z)=z a^\dagger+\bar z a$, complete the square in $a-z$. The normalized displaced vacuum with components $e^{-|z|^2/2}z^n/\sqrt{n!}$ gives the stated overlap directly. A classical complex spring $|b|^2-2\operatorname{Re}(\bar z b)$ minimized at $b=z$ gives the same excess without a discrete level measurement.
* On the first two levels put $s_z=\sqrt{1+4|z|^2}$. Diagonalization gives $e(z)=(1-s_z)/2$, gap $s_z$, free mean $(1-1/s_z)/2$, and
  $$F_{xy}=\tfrac12\left[1+\frac{1+4\operatorname{Re}(\bar x y)}{s_xs_y}\right].$$
  Only one excited level is available, so the spectral inequality is exact. The two real eigenvalues of $-D^2 e$ are $2/s_z^3,2/s_z$, at most 2. Thus a linear drive and a distance bound still permit a saturable mean. A third level at energy 2 with adjacent link strengths 1 and 10 preserves both the gap and quadratic coefficient at the origin. The [scan](force-link.csv) loses both calibrations away from zero. It tests the origin-only inference.
* Replacing $z$ in the oscillator drive by $f(z)=ze^{i\kappa |z|^2}$ keeps the entire spectrum, free mean and covariance. It violates affine coupling. The exact excitation probability is $1-e^{-|f(x)-f(y)|^2}$. For $.5,.6$ and $\kappa=4\pi$ this is 0.391994 against a proposed bound of 0.01. See the [twist control](force-twist.csv) and [34A](clock-checks.md). Energy-preserving rephasing of a classical label is enough to spoil the inference. A contraction proof based on data processing would require a bound on distinguishability *before* encoding.

## 4. Reproducing the test

The [table](force-data.csv) uses 24 oscillator levels and a separate two-level matrix. Columns e0 and e1 refer to settings, energy is the free mean, bound is excess divided by gap, and spin marks the two-level alternative. [Basis refinement](force-cutoff.csv) compares energies, gaps, excess, free mean and probability against the direct formulas to $10^{-8}$ at the last cutoff. On the withheld quarter rotation probabilities are 0.606531 and 0.75. For $0.25i$ to $0.72-0.17i$ they are 0.499174 and 0.707851.

For a linear ramp $z(t)$ over duration $\tau$, the displaced oscillator solution stays coherent. Substituting its number coefficients in Schrödinger's equation up to a common phase gives $\dot b=-i(b-z)$, $b(0)=x$. Integrating $\dot{(b-z)}=-i(b-z)-\dot z$ gives
$$
|b(\tau)-y|^2=|x-y|^2\left(\frac{\sin(\tau/2)}{\tau/2}\right)^2.
$$
The final ground probability is the exponential of minus this quantity. Even a finite switch at $2\pi$ returns exactly to equilibrium by cancellation. The [DOP853 calculation](force-time.csv) propagates full vectors, with relative and absolute tolerances $2\cdot10^{-12}$ and $2\cdot10^{-14}$. It agrees within $10^{-8}$ on the sampled durations at cutoff 18. A separate [midpoint exponential calculation](force-steps.csv) at dimensions 2 and 14 missed that target at duration 2 with 4,096 steps (errors $1.31$ and $1.39$ times $10^{-8}$). Retaining these failures and doubling to 8,192 gives errors below $3.5\cdot10^{-9}$. These are deterministic checks. They contribute zero experimental trials.

For probabilities $p<q$, the threshold $(p+q)/2$ leaves margin $h=(q-p)/2-.005$. Each simple model has one designated rejection tail. Use $\lceil\log(100)/(2h^2)\rceil$ trials for error at most .01 from Hoeffding under the stated bias bound. The [instrument conditions](force.md) include missed trials. Additional settings need a fresh allocation of error if treated as tests.
