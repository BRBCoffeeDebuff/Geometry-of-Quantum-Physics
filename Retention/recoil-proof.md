# 31M · What a phase match fixes

[Reader's explanation](recoil.md) · [Prior work and predeclared checks](recoil-protocol.md) · [Code](recoil.py) · [Record](README.md)

## 1. Put two independent instruments on the same event

Use four-vectors $P=(E/c,\mathbf p)$ and $K=(\omega/c,\mathbf k)$, signature $+---$. Phase is $\omega t-\mathbf k\cdot\mathbf r$. A phase instrument measures fringes against a reference. Momentum would require a separate mechanical calibration. The ratio of corresponding components has dimensions of action for angular frequency in radians per second. Equating the spacetime gradient to the mechanical momentum in advance would beg the question.

If the only vector available is a future timelike momentum, a covariant assignment of a gradient gives $P=\kappa K$. In the rest frame every rotation fixes the momentum, so the spatial gradient is zero and the positive rest frequency $\Omega$ gives $\kappa=mc^2/\Omega$. Equivalently assume a spatially uniform carrier in that frame. For aligned vacuum null momentum and null gradient the proportionality is immediate. Even without specifying alignment, a covariant vector built from a single null vector lies on its line. Rotations around the ray remove transverse components and null rotations fixing the ray remove the opposite null component. Equivalently use null coordinates in which the ray has only a plus component. A null rotation shears the transverse coordinates by a free vector times the minus component. Invariance forces that minus component to vanish.

A single-valued covariant law with no further labels makes the ratio constant on each orbit, since the Lorentz group acts transitively there. Its value can differ between orbits. Even for null waves an intensity, packet envelope, occupation or apparatus velocity supplies extra data. For a freely scalable plane-wave pulse it would be unjustified to claim its *total* momentum is fixed by its carrier. A rest mass alone supplies no rest-frame phase meter. These limitations also apply to the inference of one-particle phases from scattering.

## 2. Four participating components

Order incident light, initial target, outgoing light, recoiling target. Assume each has a positive (possibly different) ratio. Write

$$
A=(K_1,\ K_2,\ -K_3,\ -K_4),\qquad
A\mathbf 1=0,\qquad A\boldsymbol\kappa=0.
$$

The first equality to zero is **unit phase matching**. A translation-invariant local product $a_1 a_2 a_3^* a_4^*$ has a constant carrier phase in spacetime precisely then. Selecting that product, ignoring finite bandwidth and specifying which components participate are dynamical inputs. The second equality to zero is **closed energy and momentum balance**. Neither follows from the other when the ratios are free.

**Claim.** These two vector equations force all four ratios equal exactly when $A$ has rank three, if the ratios are otherwise unrestricted. A target at rest and incident and outgoing rays at a nonzero angle smaller than $\pi$ suffice.

**Proof.** The first three columns in that case are independent by the two independent spatial directions and the nonzero purely temporal column. The unit match removes the fourth. A one-dimensional kernel consists of multiples of $\mathbf 1$. In a larger kernel add a small multiple of a nonconstant kernel vector to $\mathbf 1$ while preserving positivity. Invertible changes of inertial frame preserve the rank. For measured mismatches define $g$ as the minimum of $\|Av\|_2$ over unit vectors orthogonal to $\mathbf 1$. With $\bar\kappa$ the mean, the triangle inequality gives

$$
g\,\|\boldsymbol\kappa-\bar\kappa\mathbf 1\|_2
\le \|A\boldsymbol\kappa\|_2+|\bar\kappa|\|A\mathbf 1\|_2 .
$$

These norms are in a fixed laboratory frame. Measurement bounds must include phase and momentum errors and the error in $g$. At $x=.35$ below, $g$ in reference units falls from .2823 at $90^\circ$ to .000310 at $179.9^\circ$. The small singular value matters even before the rank changes.

**Shorter proof with a stronger premise.** If each species keeps its ratio, subtract the two balances to get $(\kappa_L-\kappa_M)(K_1-K_3)=0$. Any nonzero transfer suffices, even backscatter. For the nonforward case the equality of the two target ratios alone also suffices, since the different light directions give independent four-vectors after subtracting $\kappa_M A\mathbf1$. Unchanged target rest mass and equal *proper* carrier frequencies imply this equality. The laboratory frequencies normally differ.

Each such reaction links calibrations. Propagation along a chain requires reuse of the same ratio at each shared component. Disconnected components can keep separate scales. All ratios can be multiplied together by a common positive factor without changing either zero. Once a physical target mass and an independent rest carrier frequency are fixed, they calibrate the shared value. This is a conditional way to fix the energy of one participating packet. The premise that a single target couples to exactly one such packet is consequential.

## 3. Break one condition at a time

Use $mc=1$ for momentum units and $mc^2=1$ for energy units. The [controls](recoil-controls.csv) keep the same scattering kinematics except where indicated.

* Forward elastic propagation has no exchange. Both species can have arbitrary distinct constant ratios.
* Backscatter has rank two. Start with the **measured momenta** $P_1=x(1,1)$, $P_2=(1,0)$, $P_3=y(1,-1)$ and $P_4=P_1+P_2-P_3$ with $y=x/(1+2x)$. For $v=(1,-2x,-1-2x,0)$ the signed sum of $v_iP_i$ vanishes. Thus $K_i=(1+.05v_i)P_i$ is matched at $x=.35$ with positive unequal ratios. Both massive momenta have invariant mass one. The two proper carrier frequencies differ. This example fails if a fixed matter clock is required. The first attempted numerical control perturbed $P_i/K_i$ linearly at fixed $P_i$ and failed the match. It is the reciprocal that must be perturbed linearly.
* A second harmonic changes $A\mathbf1=0$ to $An=0$ with $n=(2,1,1,1)$. Halve the incident carrier vector at the same incident momentum. Then rank three gives $\boldsymbol\kappa\propto n$. Counting two input packets would restore a common ratio *per packet* by specifying the packet count.
* A five percent change of both light ratios at fixed momenta breaks the unit match. At fixed matched phases the same change requires unaccounted momentum. A common 18 percent gain on all ratios leaves both balances intact. An external support, binding energy, or further radiated wave can invalidate a four-component analysis.

## 4. Equality of exchanged actions without a smallest exchange

Take four *classical* canonical complex amplitudes, $I_j=|a_j|^2$ in a chosen action unit. Use the same resonant $K_j$ as the matched right-angle case. In the rotating frame take $H=g(a_1a_2a_3^*a_4^*+\mathrm{c.c.})$, $i\dot a_j=\partial H/\partial a_j^*$. In physical units $g$ has units of inverse action per time. These are coupled modes, with no isolated particle requirement. Direct differentiation gives

$$
(\dot I_1,\dot I_2,\dot I_3,\dot I_4)=
2g\,\operatorname{Im}(a_1a_2a_3^*a_4^*)\,(-1,-1,1,1).
$$

Consequently $\sum_j K_j I_j$ is constant. This is the free mode four-momentum in the specified normalization. The interaction Hamiltonian is also constant and is zero in the following family. Choose units with $g=1$, $a_1=a_2=A$, $a_3=B$, $a_4=-iB$, $A,B$ real. Then $\dot A=-AB^2$, $\dot B=A^2 B$. For $A^2+B^2=1$ and $B(0)^2=u$,

$$
B(t)^2-u=\frac{u}{u+(1-u)e^{-2t}}-u .
$$

This is a continuous interval of possible transfers at one fixed time. In particular it vanishes at zero seed, becomes positive at arbitrarily small positive seed, and peaks at $\tanh(t/2)$ for $u=1/(1+e^t)$. It is also zero for zero coupling. Varying the duration works even at a fixed nonzero seed. There is no elementary action increment in these equations. Matching and conservation alone are too weak to produce one. This counterexample concerns the inference from the balances. Its four initially populated classical modes do not replicate a free electron struck by a single photon.

## 5. What can two angles actually test?

The target is initially free and stationary. Let $x=E_\mathrm{in}/mc^2$, $y=E_\mathrm{out}/mc^2$ for the two light legs, $\theta$ the light deflection, $\phi$ the magnitude of the recoil angle from the incident ray on the opposite side. Massless light dispersion, the unchanged target mass shell and energy and momentum closure give

$$
\sqrt{1+x^2+y^2-2xy\cos\theta}+y=1+x,
\qquad y=\frac{x}{1+x(1-\cos\theta)} .
$$

Resolve the recoil parallel and transverse to the incident ray. For $0<\theta<\pi$,

$$
\tan\phi=\frac{y\sin\theta}{x-y\cos\theta}
=\frac{\cot(\theta/2)}{1+x},\qquad
x=\cot(\theta/2)\cot\phi-1 .
$$

There is no frequency law here. With an independent angular frequency $\omega$ the inferred incident action is $xmc^2/\omega$. A single shared ratio with a matter clock predicts $x=\omega/\Omega$ if $\Omega$ is measured independently. Standard single-photon recoil gives $x=\hbar\omega/(mc^2)$ and adds a scattering law. A packet with arbitrary action $I$ instead gives $x=I\omega/(mc^2)$ when its total momentum is null and the entire event really does close on the same four legs. Geometric optics applied to a finite beam need not satisfy those premises. At $\theta=0$ the recoil direction is undefined. At $\pi$ the two angles alone lose energy sensitivity.

**Interpretation.** The angular comparison tests the combination of an energy assignment and closed kinematics. It cannot by itself check all four phase gradients, prove sharp transfer in *other* events, or recover the angular distribution. A monochromatic carrier does not by itself fix the total energy in a pulse. If an angular frequency is inferred from the same recoil data, the comparison is circular. The matter rest phase is especially demanding. A transition measures a frequency difference. Assigning the absolute rest frequency by $mc^2/\hbar$ would turn this into a consistency test of ordinary recoil.

## 6. Prospective measurement and error budget

This is a sensitivity calculation. Existing recoil and tracking measurements in the [search record](recoil-protocol.md) do not certify these tolerances. Use an independently characterized weak narrow beam with an incident direction, an independently calibrated target mass and reference energy ratio .35. For electrons this corresponds to about 179 keV under the ordinary calibration. One trial is one scheduled launch. Measure the outgoing ray direction and the initial recoil track before subsequent scattering. Angular acceptance and coincidence timing must be fixed in advance. Use external alignment tracks, independent line references, a target momentum survey, weak-source intensity scans, an empty-target run and time-shifted coincidences to bound errors, backgrounds, multiple arrivals and misassociation. A bound or moving target, extra radiation, multiple scattering, finite divergence and poor tracking can dominate. An ionized atom with an unobserved recoiling ion is not a closed two-body event.

Score one flag only for a uniquely paired record with reported $\theta$ from 60 to 120 degrees, forward recoil $0<\phi<\pi/2$, and $|\hat x/x_\mathrm{ref}-1|>.025$. Keep every other attempt with score zero and a reason. For power require clean pairs *remaining inside the reported range* with probability at least .01 per launch. The occurrence of a true angle just inside the acceptance boundary alone does not ensure this. The simulation stays five degrees away. A hardware test would need an independently justified lower bound including edge losses, tracking efficiency, dead time and vetoes. With no such calibration the power claim is withdrawn.

For true $x=.35$ or $.3675$, allow .0005 rad errors in each reported angle. On the enlarged angle range along the measurement error segment,

$$
|\partial_\theta\log(1+x)|=1/\sin\theta,\qquad
|\partial_\phi\log(1+x)|=2/\sin(2\phi).
$$

For recoil, bound $\phi$ by evaluating its monotone formula at the extreme true angles and energies, then expand by .0005 on both sides. Multiplying the sum of the derivative maxima by .0005 and exponentiating bounds $|\hat x-x|$ by .002704. With a further .002 relative error in the independent reference, the null discrepancy is below .00975 and the shifted discrepancy exceeds .0401. A **shared** five percent calibration error lies outside these assumptions and can mask the shift completely.

Let $F$ be the total flags in 8,192 independent attempts. Predeclare rejection at $F\ge25$. If all defects together create false flags with probability at most .001 per attempt under the null, the exact binomial upper tail is at most $1.74\times10^{-6}$. If at least .01 per attempt are guaranteed to flag under the specified shift, the miss probability is at most $4.07\times10^{-14}$. Independent nonidentical trials also satisfy these bounds by coupling to uniforms. These are conditional on the nuisance bounds, with no allowance for estimating them from the same records. A joint calibration guarantee must fit inside the remaining error budget. For example zero false flags in 5,296 independent representative negative controls gives a one-sided 99.5% upper bound below .001. Transport to the test population is a separate premise. Correlated drift requires a different analysis. A null excludes only this detectable shift under the stated power conditions. Rejection challenges the combined calibration, closure and action model. It would not localize the cause to the action constant.

## 7. Numerical checks and reproduction

Follow the [pinned environment](README.md#replay), then run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B Retention/recoil.py
MPLBACKEND=Agg python3 -B Retention/recoil_plot.py
~~~

* [Direct energy roots](recoil-data.csv) use a bracketed scalar solve, reconstruct the recoil, then compare with both analytic relations. The largest energy-formula difference is $6.7\times10^{-16}$. Both held-out angles and the held-out .61 energy ratio passed. The kernel calculation uses matched synthetic phases, a linear algebra check with no independent experimental information. Blank cells mark degenerate angular inversion.
* [Classical waves](recoil-modes.csv) use a direct complex DOP853 integration at relative tolerance $10^{-12}$ and absolute tolerance $10^{-14}$, independently checked with fixed-step RK4 and the analytic curve. The maximum absolute action error vs the curve was below $1.5\times10^{-13}$. Maximum RK4 discrepancy in the four actions fell from $2.66\times10^{-6}$ at eight steps to $7.24\times10^{-10}$ at 64. The 101 seeds are a parameter grid.
* [Design bounds](recoil-design.csv) and [simulated launch counts](recoil-test.csv) use the two frozen seeds. Paired scenarios reuse errors and successful launches within each run. The count bands are equal-tailed binomial ranges at 99.5% each, hence at least 99% simultaneous coverage for two runs. Under the simulated bounded errors the counts also give all shifted flags. There were 119 clean pairs out of 8,192 and 389 out of 32,768. All flagged for the injected shift with an independent reference, none with a shifted reference or in the null. The second run checks sampling only. The assumed .012 pair rate, uniform angle law and absence of false flags are simulation choices, with no claim to an electron cross section.
* The single angle test was fixed before the simulation. Other ratios, boosts, harmonic, amplitude and gain variations test identities or failure modes. No multiplicity of discovery tests is hidden in those scans.
