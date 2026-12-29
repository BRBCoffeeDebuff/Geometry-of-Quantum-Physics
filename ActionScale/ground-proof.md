# 33S · A mean value law from a one-sided clock

[Explanation](ground.md) · [Literature and fixed comparison](ground-protocol.md) · [Checks](ground.py)

## 1. Theorem on a rotating plane

Let $z$ range over an open disk centered at zero. Assign a unit ray in complex Hilbert space to each label. Write $p(z,w)=|\langle\psi_z,\psi_w\rangle|^2$. Require

1. $p(0,z)\to1$ at zero, and nearby pair probabilities throughout the disk depend only on $w-z$ (for differences shorter than some fixed positive length).
2. A strongly continuous unitary clock $U_t=e^{-itH}$ advances rays by $z\mapsto e^{-it}z$, in radians of the physical oscillator. On the closed prepared span $H\ge0$ and $\ker H=\mathbb C\Omega$ for the unit reference $\Omega=\psi_0$. The reference energy has been subtracted.

Then for some $\nu\ge0$ the vacuum-positive gauge exists on the whole disk and
$$
\langle\psi_z,\psi_w\rangle
=\exp[-\nu(|z|^2+|w|^2)/2+\nu\bar z w].
$$
The coefficient converts the chosen amplitude squared into dimensionless cost. The constant family at $\nu=0$ is allowed. Conversely ordinary coherent states of amplitude $\sqrt\nu z$ with the number clock satisfy the assumptions. No translation operator is assumed. Dependence only on a local difference is an exact continuum premise.

## 2. Why the circular mean is fixed

Near the origin choose $\psi_z$ with $\langle\Omega,\psi_z\rangle=\sqrt{p(0,z)}>0$. This gauge removes the projective freedom of time advancement since $U_t\Omega=\Omega$. The ray distances are continuous by the difference law and continuity at zero, using the Hilbert–Schmidt norm of the difference of projectors. Clock covariance makes $p(0,z)$ radial. Define the continuous radial function $F(z)=-\log p(0,z)$ on a small disk.

On these kets $U_{2\pi}$ acts identically. By the spectral theorem their energies are nonnegative integers in the chosen units. For small positive $r,s$ and spectral projections $P_n$ use
$$
A_{rs}(\zeta)=\sum_{n\ge0}\langle P_n\psi_r,P_n\psi_s\rangle\zeta^n.
$$
At $\zeta=e^{-it}$ this is the rotating overlap. A **single** ground gives constant term $a=\sqrt{p(0,r)p(0,s)}$. The sum of absolute values of all other coefficients is at most $\sqrt{(1-p(0,r))(1-p(0,s))}$ by Cauchy–Schwarz. Choose both probabilities above $1/2$ and $r+s$ within the difference domain. The series converges absolutely on the closed disk and $|A-a|<a$ there. Hence the real part of its analytic log has the continuous boundary mean $\log a$. Using the squared modulus on the boundary yields
$$
\frac1{2\pi}\int_0^{2\pi}F(r-se^{it})\,dt=F(r)+F(s). \tag{1}
$$
This uses no exchange of limits in an energy moment. A ground degeneracy changes the constant term. An excited reference can put negative powers into the series.

## 3. The only continuous radial cost

By radiality, (1) holds for a small complex center $x$ in place of $r$. Integrate it against the radii of a smooth radial probability density $\rho$ supported in a sufficiently small disk. Then $(F*\rho)(x)=F(x)+c_\rho$ there. The left side is smooth. Expand (1) at small $s$ to get
$$
F(x)+s^2\Delta F(x)/4+o(s^2)=F(x)+F(s).
$$
Comparing with $x=0$ gives $\Delta F(x)=\Delta F(0)$. Subtract $\nu|x|^2$ for $\nu=\Delta F(0)/4$. The remainder is radial harmonic and zero at zero, so vanishes by the mean value property. Nonnegativity implies $\nu\ge0$.

The local difference law now gives Gaussian projector Gram matrices on every short line interval in the disk. [33R §1, farther pairs](divide-proof.md#farther-pairs) extends their probabilities to any pair along the line. In particular the positive gauge is global. [33Q](rigid-proof.md) gives the phase directly. An independent short route avoids that classification. The boundary modulus just found agrees with that of
$$
A^*_{rs}(\zeta)=e^{-\nu(r^2+s^2)/2+\nu rs\zeta}.
$$
Here the superscript denotes a candidate function. For arbitrary radii the actual $A$ still has the same constant by ground uniqueness. The ratio $A/A^*$ is analytic, continuous on the closed disk, has unit boundary modulus and equals 1 at zero. The maximum principle makes it 1, even without a prior zero exclusion for these larger radii. Rotate both labels to finish. The clock orientation fixes the sign of $\operatorname{Im}(\bar z w)$.

## 4. A counterexample with extra ground states

Put $d=|z-w|$. In a countable family of coherent modes use the amplitudes
$$
b_0(z)=\sqrt{.2}(J_0(4r)-1),\quad b_*(z)=\sqrt{.3}z,\quad
b_n(z)=\sqrt{.4}J_n(4r)e^{in\phi}\quad(n\ge1),\qquad z=re^{i\phi}.
$$
Here $J_n$ are Bessel functions. Assign energies $0,1,n$ to these modes and sum the energy-weighted number operators. This clock is nonnegative and advances each amplitude as required. To verify the cost, expand $e^{4ir\cos(\theta-\phi)}-1$ in angular Fourier modes. Its constant is $J_0(4r)-1$ and the two nonzero harmonics at $\pm n$ have identical squared differences between labels. Parseval with weight .2 gives
$$
\sum_j|b_j(z)-b_j(w)|^2
=.3d^2+.2\int_0^{2\pi}|e^{4i\operatorname{Re}(e^{-i\theta}z)}
-e^{4i\operatorname{Re}(e^{-i\theta}w)}|^2\,\frac{d\theta}{2\pi}
=.3d^2+.4(1-J_0(4d)).
$$
The probability is the exponential of minus this cost. The quartic coefficient is nonzero. The energy-zero projection of a prepared ket is a nonzero multiple of the coherent ket in mode 0 with all moving modes empty. As $r$ varies these projections are not collinear. They belong to the prepared span by time averaging. Thus even restricting to the span cannot restore uniqueness. Deleting $b_0$ restores a simple ground but breaks the common-offset law. The [computed cost discrepancy](ground-modes.csv) reaches .29233 in the opposite pair at radius 1.2.

For equal radii the mean in (1) minus its right side is $-.4(1-J_0(4r))^2$ by averaging the two plane waves independently. The [mode cutoff](ground-modes.csv) and [separate circle quadrature](ground-angular.csv) agree with the radial formula to $10^{-8}$ by 32 modes and 256 angles on all four pairs. These are deterministic checks of a pure-state construction.

## 5. Independent failures

* [33R](divide-proof.md#3-remove-one-premise) gives a third harmonic with a unique ground and a Gaussian vacuum comparison. The shifted pair detects its broken common-offset law.
* The displaced number-one state has the common-offset law and a lower-bounded generator, yet its reference is excited. On the circle its additional cost is $-2\log|1-2r^2+2r^2\cos t|$. Writing $A=1-2r^2$, $B=2r^2$, the mean of the log is $\log((A+\sqrt{1-4r^2})/2)$ for $r\le1/2$, and $\log(B/2)$ above. This follows by factoring $B\zeta^2/2+A\zeta+B/2$ on the unit circle, where each factor $\zeta-a$ contributes $\log\max(1,|a|)$. Boundary zeros are integrable. [Midpoint quadrature](ground-log.csv) passes $10^{-8}$ below the onset of zeros. It misses by .0000423 at $r=.5$ even with 65,536 angles. No equally precise claim is made there.
* Reversing the clock orientation conjugates the kernel without changing the tested probabilities. Independent information about the direction of physical time remains necessary.

One oscillator has a periodic label orbit. A pulse translating on an infinite time axis need never revisit any label. Equation (1) relies on the **geometry of that orbit**, even with exactly the same lower spectral condition.
