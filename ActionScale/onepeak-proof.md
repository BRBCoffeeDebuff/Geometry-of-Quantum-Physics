# 33N · A single peak and the cost of forcing a zero

[What the receiver reports](onepeak.md) · [Frozen comparison](onepeak-protocol.md) · [Two-time proof](retain-proof.md)

## Source and measurement are different resources

In the dimensionless units of [33M](tent.md), let
$$
q(t)=B(1-|t|)_+,\qquad B=\sqrt{3/2},\qquad \|q\|^2=1 .
$$
The input is a coherent displacement $\theta q$. The two deadlines are 0 and 1, giving squared prefix norms $1/2$ and 1. No independent second channel is added. The required signed field for unit amplitude is
$$
v(t)=\sqrt{6/\pi}\left(\sqrt{(t+1)_+}-2\sqrt{t_+}+\sqrt{(t-1)_+}\right).
$$
This is the causal half derivative, obtained by integrating the two constant slopes. It increases up to 0, decreases from 0 to 1 and increases from 1 to zero at infinity, as is seen directly on the first two intervals and by the negative integral formula in 33M beyond 1. Its absolute peak is $\sqrt{6/\pi}=1.38198$ in units $\sqrt\hbar/\tau$. Its energy, by [33K's spectral kernel](overlap-proof.md) for a unit triangular hat, is $B^2\,4\log 2/\pi=1.32381$ in units $\hbar/\tau$. For the experimental signs $\theta=\pm.5$ the voltage is halved in magnitude, energy quartered and mean photon number .25. The field has a negative tail with .03138% of the energy after time 12. Do not discard the tail in an action calculation. A compensating continuation can be designed after the second deadline, but changes the full source cost.

For the two directions of [33L](retain-proof.md) the normalized early one is $g_1=\sqrt2 P_1 q$ with $P_1$ projecting before time 0. The late one is $g_2=q$. The half profiles on the positive time axis are $\sqrt3(1-x)$ on $(0,1)$. The overlap of the quarter-turned early direction with the late one is $c=d/\sqrt2$, with
$$
\begin{aligned}
d&=\frac3\pi\int_0^1\int_0^1\frac{(1-x)(1-y)}{x+y}\,dx\,dy\\
&=\frac3\pi\int_0^1 (1-x)\big[(1+x)\log(1+1/x)-1\big]\,dx\\
&=(4\log2-1)/\pi =.5642325\ldots .
\end{aligned}
$$
Integrate the logarithmic term by parts with primitive $x-x^3/3$ for $1-x^2$. The common boundary point has zero measure and the double kernel is integrable. This yields $c=.39897264$ and
$$
\min(r_1,r_2)\le\cos\left(\tfrac12\arcsin c\right)=.97902064\ldots .
$$
This is an **upper bound**, and a sharp symmetric frontier is not required here. One real pair suffices. Taking the lesser of two marginal responses is valid even if the late analysis discards some early information, since a summary cannot exceed the joint Fisher information.

The full template has finite energy. The early matched *measurement mode* has a jump at 0. Its Fourier transform has a nonzero leading $1/\omega$ term from that jump, so its mean angular frequency $\int|\omega||\hat g_1|^2d\omega/(2\pi)$ is infinite. Its real action norm is one. This distinction prevents interpreting the exact early optimum as a finite-cost device. It also means that completing the physical pulse at 0 by setting the filtered coordinate immediately to zero would require infinite field energy, consistent with [33H](credit-proof.md). The full waveform never makes that jump. Causality of the measurements extends to this early direction by density as in 33L.

## Why the shrinking dip fails to reproduce the source cost

Let $q_a$ be the two peaks of 33M, and let $u_a(t)=q(t/a)$. Direct substitution gives
$$
q_a=\frac{q-u_a}{1-a},\qquad \|q_a-q\|^2=a.
$$
For example $\|u_a\|^2=a$ and $(q,u_a)=a(3-a)/2$ by integration on $[0,a]$. The response parameter converges by boundedness of $J$. The energy behaves differently. The half derivative scales as
$$
D^{1/2}u_a(t)=a^{-1/2}v(t/a).
$$
This pulse has the same squared norm $E$ as $v$ for every $a$. Its inner product with $v$ vanishes in the limit, since the absolute value is at most $\sqrt a\,\|v\|_\infty\|v\|_1$. Here $v$ is bounded and has $O(t^{-3/2})$ decay. Therefore
$$
\lim_{a\downarrow0} E(q_a)=2E(q),\qquad
\lim_{a\downarrow0} E(q_a-q)=E(q).
$$
$E$ is the squared norm of the half derivative. A shrinking dip carries a finite extra energy at ever higher characteristic frequencies even though its action disappears. The field peak diverges. **Deleting the dip before forming the field removes that extra energy.** The two lobes separately have a jump at the deadline if extended by zero. The jumps cancel in the single continuous source. This corrects the tentative expectation that the limiting shape itself would be physically inadmissible.

[Notch table](onepeak-notch.csv) at $a=1/4096$ gives squared action distance .00024414, total energy 2.64434, energy in the difference 1.32446 and field peak 87.09. [Source calculation](onepeak-data.csv) compares direct time integration to the Fourier result and a nested integration to the overlap. The differences are below $10^{-5}$. These deterministic checks use the common line conventions. They do not independently establish those conventions in nature.

## Two finite linear meters

Choose separate single voltage tests ending at the appropriate deadlines, as in 33K. Use triangular basis functions of width $2h$ centered at $t_j$, a listening interval of length 64 and $h=1/64$. The [weights](onepeak-weights.csv) come from the voltage mean and covariance alone. The field integrals on each basis function follow by taking a second difference of the second primitive of the waveform, using $(4/15)x_+^{5/2}$ for $\sqrt{x_+}$. The normalized response relative to the separate slope limit is the single quadrature shift per unit amplitude divided by $2a_j$.

For a voltage smear $\eta$ of unit vacuum variance the real action mode is $D^*\eta$ in the notation of 33K. Its squared frequency-weighted norm is
$$
\int\omega^2|\hat\eta|^2\,\frac{d\omega}{2\pi}
=\int|\eta'|^2dt=\sum_j(\eta_{j+1}-\eta_j)^2/h ,
$$
which is the first angular-frequency moment of the **action mode**. The endpoints of the smear are zero. In units $1/\tau$, [finite moments](onepeak-meter.csv) are 6.0344 and 1.3271, with normalized responses .995809 and .997031. The early moment grows as the grid resolves the abrupt endpoint. Shorter windows and coarser meshes fail the chosen .993 target in several rows. Finite mean frequency does not imply compact frequency support or a particular switching cost.

The [additional finite-pair check](onepeak-joint.csv) uses the real inner product of the two modes, .70617, as their correlation in a classical Gaussian readout. Their imaginary inner product is
$$
(JD^*\eta_1,D^*\eta_2)=\int\eta_1(t)\eta_2'(t)\,dt=.39973
$$
because $-i\operatorname{sgn}(\omega)|\omega|=-i\omega$ and integration by parts changes the sign. This is the quadrature commutator divided by $2i$. The two finite meters are individually meaningful, yet their sharp quadratures have no joint measurement. No requirement that a measuring device access two noiseless quantum values was assumed in deriving the bound.

## What a violation would mean

The error calculation presupposes **linear** mean responses to $\theta$ with parameter-independent unit Gaussian variances. Under this condition the difference of means at $\theta=\pm.5$ is exactly the slope. The joint output need not have independent components, and sampling is by whole records. For a nonlinear or non-Gaussian receiver, a calibrated score analysis is needed. A secant of a nonlinear response need not equal a local derivative. Confirm transfer linearity and constant noise before using this design.

The classical comparator grants simultaneous, undisturbed access to a Gaussian process with the vacuum symmetrized covariance. Applying the two finite tests to that process gives minimum response .99580874. With the .007 simultaneous allowance of 33L the classical prediction reaches down to .98880874 while the quantum **upper** bound reaches up to .98602064. Their remaining separation is .00278810. This finite-pair comparison was computed after fixing the two separate meters. It is a prospective refinement, with no testing on observed data. The 99% calculation covers the two responses of this design alone. It requires independent launches and prior systematic control, including the shape of the pulse entering the receiver. A template error that changes $c$ must be propagated through the ceiling as well.

Both calculations presuppose the same incident field and calibration. An unspecified classical detector may introduce extra noise and evade the conflict. A real receiver can easily fall below both ideal classical values. An observation above the quantum ceiling would first call for checks of the single preparation, causality, transfer, input-state specification and noise calibration. The temporal geometry and conventional quantum optics have identical predictions here.
