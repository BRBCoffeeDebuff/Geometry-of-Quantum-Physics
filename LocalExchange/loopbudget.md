# 86B · When does geometry fix a current?

[Index](README.md) · [Prior work and test design](loopbudget-protocol.md) · [Program](loopbudget.py) · [Data](loopbudget-data.csv) · [Integration checks](loopbudget-trials.csv) · [Replay](README.md#replay)

Suppose a recorder gives us every wave amplitude and its phase throughout the experiment. Remove one link. If that disconnects two parts of the apparatus, we can infer the current on the missing link by adding up all the changes on one side in the original experiment. When there is another way around, some circulation can escape this accounting.

**A shortest history of the wave puts the same length on all its realizations.** Choosing the weakest couplings is a separate physical rule. In [86A](lastlink.md) it divides delivery equally between the two links. Weight one coupling differently and that prediction changes.

![The same wave admits reverse flow with enough drive budget](loopbudget.png)

At twice the least squared drive, the store can contribute anything from $-0.02768$ to $0.52768$ of the initial total while the pad gains exactly $0.5$. Negative means that over this interval more flows back to the store along that link than flows out. The two earlier examples lie **inside** the interval.

## The current that the measurements fix

Take $i\dot z=Hz$ with $H$ Hermitian, a fixed mode basis, complex couplers on permitted undirected edges and adjustable diagonal entries. Set $p_i=|z_i|^2$ with sum one. For now all are positive. Orient each edge $e$ from $j$ to $i$ and use the incidence matrix $B$ with $+1$ at $i$ and $-1$ at $j$. Then

$$
j_e=2\operatorname{Im}(\bar z_i H_{ij}z_j),\qquad Bj=\dot p .
$$

**Every** solution of this continuity equation is attainable on the same complex trajectory if one driver exists. Given a real change $h$ with $Bh=0$, add

$$
\Delta H_{ij}=\frac{i h_e}{2\bar z_i z_j},\qquad
\Delta H_{ji}=\overline{\Delta H_{ij}}.
$$

Multiplying the changed wave equation at site $i$ by $\bar z_i$ gives zero change by cancellation of incoming and outgoing currents. Conversely the difference of any two currents must have zero divergence. A bridge has fixed current by summation across a cut. Any edge on a cycle admits a nonzero circulation, so uniqueness holds precisely on bridges. A link with a zero endpoint population has zero instantaneous current for finite couplings. Apply the cycle test to the remaining occupied graph. At a zero, the amplitude equation also constrains how an empty mode starts to fill. One may not divide by that amplitude. On a time interval, regular changes can always be localized inside a region of positive support.

## A sharp bound assuming a calibrated cost

Use $K=\int\mathrm{tr}(H^2)/2\,dt$, in inverse time for angular-frequency generators. It can be determined by independent spectroscopy or calibrated controls. It need not equal electrical power consumed. Suppose there is a finite-cost realization and positive support almost everywhere on the fixed graph. Allow square-integrable controls without separate peak limits.

Rotate the basis at each time to make $z$ real for evaluating the algebraic equation $Hz=i\dot z$ at that instant. Rotate both sides as vectors. There is no differentiation of the new basis. The real symmetric part of the rotated $H$ fixes phase motion and the imaginary antisymmetric part fixes $\dot p$. They have additive squared costs. The latter costs $\sum_e j_e^2/c_e$ per time with $c_e=4p_i p_j$. The real part can be minimized independently by least squares. Let $K_*$ include both minima. For $C=\mathrm{diag}(c)$ and $L=BCB^T$, the minimum current cost solution and its edge uncertainty factor are

$$
j_*=CB^T L^+\dot p,\qquad
s_e^2=c_e(1-c_e b_e^T L^+ b_e),
$$

where $+$ is the pseudoinverse and $b_e$ column $e$ of $B$. Feasibility requires zero summed $\dot p$ in each component. The formula for $j_*$ follows by the constraint and orthogonality to all circulations in the inverse-conductance norm. On the complete graph it simplifies to $\dot p_i p_j-p_i\dot p_j$, verified by summing and dividing by $c_e$ to get potential differences.

For $K\le K_{\max}$ the exact range for one link is

$$
\int j_{*,e}\,dt\ \pm\
\sqrt{(K_{\max}-K_*)\int s_e^2\,dt}.
$$

Indeed $P=I-C^{1/2}B^TL^+BC^{1/2}$ projects onto the null space of $BC^{1/2}$. Write the excess current as $C^{1/2}v$ with $Pv=v$. Its additional cost is $\int\|v\|^2dt$. The edge integral pairs $v$ with $P C^{1/2}e_e$ where $e_e$ is a coordinate vector. Its squared norm at each time is $s_e^2$ by idempotence. Cauchy–Schwarz gives the interval and taking $v$ proportional to that vector field attains both ends and every intermediate value. If the vector field vanishes the interval collapses. Isolated zero populations can be omitted in the integral. Unbounded rates, extra constraints on phases or a fixed Hamiltonian require attention to the allowed control class.

## Check on a single loop

For the real 86A trajectory there is no phase cost. The one-dimensional circulation freedom is precisely $\lambda(t)$ there. The cost density and the store contribution are

$$
\tfrac12+2(\lambda-\tfrac12)^2,\qquad
Q=\int_0^{\pi/2}\lambda(t)\sin t\cos t\,dt.
$$

Thus $K_*=\pi/4$. With $K_{\max}=\pi/2$, the extrema use $\lambda=1/2\pm\sqrt2\sin t\cos t$, since $\int\sin^2t\cos^2t\,dt=\pi/16$ on this interval. They give $Q=1/4\pm\pi/(8\sqrt2)$. A constant $\lambda$ alone misses both. Charging $r>0$ times as much for the direct edge changes the cost density to $\lambda^2+r(1-\lambda)^2$. The least drive now has $\lambda=r/(1+r)$. No optical time or phase length picks $r$.

The full six-mode calculation fits the real and imaginary parts of the Schrödinger equation directly in an orthonormal basis of Hermitian matrices. The minimum and unit-slack radii agree with the graph formulas within $10^{-9}$ for a tree, a loop with a tail and a held-out network with several loops. Disconnecting the changing last node leaves residual 1.68. Its two least-squares outputs in the table are invalid as physical currents. Independent adaptive evolution for the triangle keeps the prescribed trajectory within $7\times10^{-12}$. Simpson quadrature first failed the requested precision at 21 and 81 points. Refining to 321 reduced integral error below $1.3\times10^{-11}$. The tables retain all three.

Ordinary coupled waves and single-excitation amplitudes give this same result. To test an inferred interval, calibrate the drive bound on independent probes and estimate the link separately, for example by controlled interruption. Compare the entire measurement interval with the union of allowed intervals over path and calibration errors. Disjointness rejects those premises. Differentiating noisy powers near an empty mode is especially unstable. This calculation uses exact input functions. It offers no evidence of a new law that minimizes drive.
