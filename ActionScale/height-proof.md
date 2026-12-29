# 33U · Mean energy, harmonic smoothing and the vacuum probability

[Reader explanation](height.md) · [Prior work and fixed design](height-protocol.md) · [Numerical checks](height-checks.md)

## 1. Two independent paths

Let $x$ be a real $H^1(\mathbb R)$ waveform in action-normalized coordinates. Write $A=|D|$ for multiplier $|\omega|$, $R_t x(s)=x(s+t)$ and
$$
x_u=e^{-uA}x,\quad Q(u)=\|x_u\|^2,\quad
C(u)=(x_u,A x_u),\quad v(u)=\|A x_u\|,\qquad u\ge0.
$$
The parameter $u$ is the depth of the harmonic extension into a half-plane. It has units of time. $Q$ is a dimensionless action, $C$ an angular frequency, $v$ an inverse time. With [33G–H calibration](boundary-proof.md) using the causal half-integral of a power-normalized signed wave divided by the square root of an action unit, $C$ is the wave energy divided by that unit. The normalization is input. The time shift and the depth derivative are orthogonal in the real label space with the same norm $v(u)$. In Fourier coordinates their multipliers are $i\omega$ and $-|\omega|$. Also
$$
Q'=-2C,\quad C'=-2v^2,\qquad Q(\infty)=C(\infty)=v(\infty)=0.
$$
These follow from Plancherel and dominated convergence. There is no stationary $L^2$ vector on the open time axis.

Consider the rays prepared at the labels $x_u$, and a vacuum $\Omega$ approached in ray distance as $u\to\infty$. Assume each time shift advances the prepared ray by $e^{-itH}$ with self-adjoint $H$ and $H\Omega=0$ after subtraction. Write $P_u$ for its unit rank projector and $d(P,P')=\sqrt{1-\operatorname{Tr}(PP')}$ for the pure-state distance, the Hilbert–Schmidt chord divided by $\sqrt2$. Assume only these upper speed bounds at every finite $u$:
$$
\limsup_{h\to0}\frac{d(P_u,P_{u+h})}{|h|}\le v(u),\qquad
\limsup_{t\to0}\frac{d(P_u,e^{-itH}P_ue^{itH})}{|t|}\le v(u).
\tag{1}
$$
Use the right limit at the boundary for depth. These are local statements about different preparations and time translations. One sufficient condition is $d(P_y,P_z)\le\|y-z\|$ for nearby labels. Common-offset probabilities and the directional weak calibration of [33T](pulse-proof.md) also suffice for a continuous encoding: along each straight segment the local speed bound integrates to the chord bound. Continuity here is in label norm. Exact vacuum probabilities, a coherent realization and equal division are absent.

## 2. Result

Put $E(u)=\operatorname{Tr}(P_uH)$ in the indicated pure-state sense. Then
$$
-C(u)\le E(u)\le C(u).
$$
If **one** boundary mean reaches the upper bound $E(0)=C(0)$, then for all $u$
$$
E(u)=C(u),\qquad
p_u=\langle\Omega,P_u\Omega\rangle=e^{-Q(u)} .
\tag{2}
$$
The conclusion allows $H$ unbounded and a degenerate vacuum. It even holds without a spectral lower bound under the stated clock and vacuum limit. Positivity of physical energy would exclude the negative endpoint. The hypotheses include speed information along a continuum of separately prepared pulses.

## 3. Proof including regularity

**Clock.** Let $\mu$ be the energy probability measure of a representative ket at depth $u$. The squared second distance in (1) equals
$$
\iint (1-\cos(t(\lambda-\lambda')))\,d\mu(\lambda)\,d\mu(\lambda').
$$
After dividing by $t^2$, Fatou gives $\frac12\iint(\lambda-\lambda')^2\,d\mu\,d\mu'\le v^2$. Finiteness implies a finite second moment by fixing one finite $\lambda'$ with finite inner integral. Thus each ket belongs to the operator domain, and the clock speed is the standard deviation $\sigma_u=\|(H-E)\psi_u\|\le v(u)$. This uses no differentiability of the whole preparation map.

**Depth.** The first bound gives $d(P_a,P_b)\le\int_a^b v(s)\,ds$. For instance apply the upper right derivative comparison to the real function $d(P_a,P_s)$ on the segment. Continuity follows from (1), and subtracting the integral plus an arbitrarily small positive linear term gives the comparison. The projector curve is locally Lipschitz into a Hilbert space. It admits locally Lipschitz unit lifts by normalizing $P_u\psi_a$ near $a$. Rephase by integrating the purely imaginary vertical component of the derivative to obtain a horizontal lift with $\langle\psi,\dot\psi\rangle=0$ almost everywhere. Its speed agrees with the chord speed, since $\|\dot P\|_{\rm HS}^2=2\|\dot\psi\|^2$. Lipschitz Hilbert curves are differentiable almost everywhere on an interval. In particular $\|\dot\psi\|\le v$ there.

**Mean energy.** For any two unit domain vectors $\psi,\phi$,
$$
|E_\psi-E_\phi|\,|\langle\psi,\phi\rangle|
\le(\sigma_\psi+\sigma_\phi)\sqrt{1-|\langle\psi,\phi\rangle|^2}.
\tag{3}
$$
Subtract the two centered matrix elements of $H$ and use that each centered vector is orthogonal to its own ket. Thus $E$ is locally Lipschitz. Taking $\phi=\Omega$ proves $E(\infty)=0$. Locally $\|H\psi_u\|$ is bounded by the bounds on $E,\sigma$. For $u'\to u$, $H\psi_{u'}$ converges weakly to $H\psi_u$ by first testing against domain vectors, then using density. The two-term difference of the expectations therefore gives, almost everywhere,
$$
E'=2\operatorname{Re}\langle\dot\psi,(H-E)\psi\rangle,\qquad |E'|\le2v^2 .
$$
The weak convergence suffices since the difference quotient of the kets converges in norm. Integrating to infinity proves the bound.

**Saturation.** The deficit $D(u)=C(u)-E(u)$ is nonnegative and nonincreasing. More precisely
$$
-D'=2v^2+E'
=(v^2-\|\dot\psi\|^2)+(v^2-\sigma^2)
+\|\dot\psi+(H-E)\psi\|^2 .
\tag{4}
$$
Each summand is nonnegative. If $D(0)=0$, all vanish almost everywhere. In particular $\dot\psi=-(H-E)\psi$. This is the normalized imaginary-time equation of [Hackl et al., Eq. 158](height-protocol.md). It is a conclusion about the smoothing path. No actual propagation into an extra time has been assumed. Differentiating the vacuum probability gives $p'=2E p$, using $H\Omega=0$. Since $Q'=-2C$ and $E=C$, $p e^Q$ is constant. Its limit is 1. This argument never divides by a possibly zero overlap.

## 4. Scope and near equality

If the hypotheses and equality hold for every pulse, the vacuum law holds on the whole domain. A common-offset law on probabilities then yields the pair law by shifting one input to zero whenever the difference is covered. On a local ball use [33R, farther pairs](divide-proof.md#farther-pairs). With continuous preparation on $L^2$ extend from dense $H^1$ labels. [33Q](rigid-proof.md) gives the phase with the lower-bounded advancing clock. Equality on one preparation alone supplies none of the other pair comparisons.

Write $\epsilon=D(0)$ and $r=\dot\psi+(H-E)\psi$. Equation (4) gives $\int_0^\infty\|r\|^2du\le\epsilon$ and $0\le C-E\le\epsilon$. Thus $|p'-2Cp|\le 2\epsilon+2\|r\|$. Integrate the difference from the target $e^{-Q}$ backwards over any finite depth $S$. The integrating factor $e^{-\int_0^u2C}$ is at most one. Hence
$$
|p_0-e^{-Q(0)}|
\le |p_S-e^{-Q(S)}|+2S\epsilon+2\sqrt{S\epsilon}.
\tag{5}
$$
With the additional straight-segment chord bound from $x_S$ to zero the first term is at most $\min(1,Q(S))$, since both probabilities lie in $[1-Q(S),1]$. Otherwise retain the measured terminal error. This estimate can be loose. It keeps the two speed bounds exact and does not give robustness against arbitrary unknown violations of them.

A stationary label component would survive smoothing and invalidate the vacuum endpoint. A frequency gap is unnecessary. If $H\ge0$ the same argument also gives the familiar monotone normalized energy descent at equality. No statement here derives the action unit, the ray probability rule, the family of physical preparations or the detector record.
