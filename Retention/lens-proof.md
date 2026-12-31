# 31L · Recovering a static spherical metric with two angular scans

[Reader's explanation](lens.md) · [Prior work and test specification](lens-protocol.md) · [Numerical code](lens.py)

## Claim and measurements

Assume a static, spherically symmetric, regular transparent ball. Normalize the static time coordinate t to the boundary clock, fix boundary areal radius B, and use c = 1. Inward proper radial distance l from the boundary defines a dimensionless coordinate $x=\int_0^l dl'/R(l')$ with R the areal radius. The metric is

$$
ds^2=-N(x)^2 dt^2+R(x)^2(dx^2+d\Omega^2),\qquad N(0)=1,\ R(0)=B.
$$

Here x runs from zero to infinity at a regular center. A common local rescaling of all spatial lengths leaves x unchanged. This has a useful consequence. The two effective spatial metrics below share this same depth parameter, even when their effective radii differ.

Launch null geodesics and timelike geodesics of one fixed boundary speed $0<v<1$. Use known local angles $\theta$ to the inward normal. For each family measure $\Delta(b)$, the positive total polar angle swept between entry and first return, with $b=B\sin\theta$ and $0<b<B$. We assume all directions, known branch and winding, negligible recoil, no nongravitational forces, and no time variation. Exit coordinates modulo $2\pi$ alone can omit winding information. This is a classical geodesic or eikonal experiment. It presumes no holographic duality.

**Conditional recovery.** Define
$$
U=R/N,\qquad V=U\,\frac{\sqrt{1-(1-v^2)N^2}}{v}.
$$
Suppose both are positive, strictly decreasing from B toward zero as x increases, with nonzero derivative at finite x and regular center limits. Then the two angular curves determine N and R in the coordinate x. No mass, measured time of flight, action, density profile or pressure model is needed. If B is unknown the ratio $R/B$ is still determined. This uses the [Jacobi metric, angle inversion and two-energy principles](lens-protocol.md). It makes no priority claim for them.

## Two derivations of the forward rule

**The geometric route.** The spatial optical metric has coefficient $U^2$ multiplying $dx^2+d\Omega^2$. By [Gibbons Eq. (2.11)](https://arxiv.org/pdf/1508.06755) the corresponding timelike Jacobi metric multiplies the optical one by $E^2-m^2N^2$. Remove the constant $E^2 v^2$. Since $m^2/E^2=1-v^2$ at the boundary, the new coefficient is $V^2$. A geodesic of either effective metric with radius function W conserves $W\sin\psi=b$, where $\psi$ is the local path angle with the radial direction. At the turning point $W=b$. A half path has $|d\varphi/dx|=b/\sqrt{W^2-b^2}$.

**Direct conventional route.** Choose the equatorial plane. With conserved $E=N^2\dot t,\ L=R^2\dot\varphi$ and norm $-m^2$ in an affine momentum convention, $R^4\dot x^2=U^2(E^2-m^2N^2)-L^2$. For the timelike family $L/E=vb$. For light use $m=0,\ L/E=b$. Division gives the identical angle formula. A path is stationary for the corresponding spatial length functional. Global minimality is unnecessary. Nothing selects one detector out of competing wave amplitudes.

## The inverse in three steps

1. For either scan write $x_W(u)$ for the depth at which $W=u$. Monotonicity gives
$$
\Delta_W(b)=2b\int_b^B\frac{-x_W'(w)}{\sqrt{w^2-b^2}}\,dw,\qquad
x_W(u)=\frac{1}{\pi}\int_u^B\frac{\Delta_W(b)}{\sqrt{b^2-u^2}}\,db.
$$
To prove the second equality insert the first and interchange nonnegative integrals. The inner integral is $\int_u^w 2b\,db/[\sqrt{w^2-b^2}\sqrt{b^2-u^2}]=\pi$ by linear substitution in $b^2$ and the arcsine integral. The remaining integral is $x_W(u)-x_W(B)$. The zero of x is the same physical surface for both scans. Flat space gives $\Delta=2\arccos(b/B)$ and $x=\log(B/u)$.

2. Invert the two strictly decreasing functions of u. **Match x**, giving $U(x),V(x)$ at equal depth. Dividing at equal argument b in the raw data would compare the turning shells of two different geodesics.

3. The lapse and radius follow algebraically,
$$
N(x)^2=\frac{1-v^2[V(x)/U(x)]^2}{1-v^2},\qquad R(x)=N(x)U(x).
$$
The static mass function, if sought under Einstein gravity, would be $m=R[1-(d\log R/dx)^2]/2$. This last operation differentiates data and is less stable. We do not claim a precision on inferred energy density from a precision on the clock rate.

As $v\to1$ the second family becomes the first and the inversion degenerates. For v zero there is no incoming directed beam. The reconstruction uses the known speed relative to a boundary observer. For an incorrectly assigned speed w one instead infers $N_{\rm wrong}^2=[1-w^2(V/U)^2]/(1-w^2)$, giving the same angular data where the expression is positive and interpreted with that speed. Other exterior data can impose additional restrictions. At fixed v the factor of rest mass cancels exactly. A change of mass at the same initial speed has no effect on the angles.

## Where the method fails

* Light alone fixes U and permits common local rescalings. At fixed massive speed alone one can hold V fixed while varying N smoothly near a regular baseline, taking $R=vNV/\sqrt{1-(1-v^2)N^2}$ and leaving a neighborhood of both ends untouched. These are kinematic examples without fixed matter physics.
* In the final [31J geometry](light-proof.md) let r be its original coordinate, with $N_0(r)$ the undeformed lapse divided by its value at 1. Then $N=e^u N_0,\ R=e^u r,\ U=r/N_0$ and $x=\int_r^1 ds/(s\sqrt f)$. For $D=r\nu'_0$, where $\nu'_0=d\log N_0/dr$, one has $D\le(5/48)/(.79)<.132$. Setting $\mu=(1-v^2)N^2$ gives
$$
\frac{d\log V}{d\log r}=1-\frac{D+\mu r u_r}{1-\mu}.
$$
At $v=.8$ and .99, $\mu\le .36 e^{.0002}$ and $|r u_r|<.001334$. The right side is greater than .79. Optical monotonicity follows from $1-D>0$. At $v=.25$, the boundary value is $1-.125/.25^2=-1$. An interior maximum occurs and the one-branch formula no longer applies. No claim that every other reconstruction fails in that case.
* **Actual finite-aperture ambiguity.** In this pair the deformation stops at r = .8. There $U=.823336...$ and $V=.836177...$ for v = .8. Observing only $b\ge .86$ gives identical light and massive returns across the entire observed set. Neither family enters the deformed region. This is an exact failure, independent of measurement noise.
* If the region were time dependent, energy would generally cease to be a conserved label and two static maps would no longer describe the experiment. Comparing the two final states does not recover the chronology or the identity of a microscopic carrier.

## How angular errors propagate

If $|\delta\Delta|\le\epsilon$ pointwise for a family, the inverse integral gives

$$
|\delta x_W(u)|\le \epsilon\,\operatorname{arcosh}(B/u)/\pi .
$$

This controls the *depth* error at fixed effective radius. On a band with $|d\log W/dx|\le C$ the induced log-radius error at fixed depth is at most C times the preceding bound, evaluated over the reconstructed radii in that band. For the log-ratio error $\delta=\Delta\log(V/U)$, the exact inferred difference of squared lapses is
$$
-\frac{v^2(V/U)^2}{1-v^2}(\exp(2\delta)-1).
$$
The factor explains the penalty for approaching light speed. A finite set of rounded samples does not certify a pointwise error between samples. The table below reports the numerical experiment, with no general resolution bound inferred from it.

## Independent experiments in the model

[Code](lens.py) uses the final static 31J geometry, B = 1. The log lapse before the conformal change, normalized at the boundary, has the useful primitive
$$
\log N_0=-\tfrac18\log(f/.8)+\frac{1}{8\sqrt{.95}}
\left[\arctan\frac{.6r^2-.5}{\sqrt{.95}}-\arctan\frac{.1}{\sqrt{.95}}\right].
$$
The truth comparison uses the previously integrated lapse and adaptive integration of x. Forward angles are calculated by turning-point bisection followed by Gauss quadrature in $\sqrt{(r-r_{\min})/(1-r_{\min})}$. A local integral of the logarithmic slope avoids numerical subtraction close to a turning point. Independent Hamilton evolution uses $-p_t=1$ and stops at the first outward crossing with no input turning radius. With $-N^2dt^2+H^2dr^2+R^2d\Omega^2$ the Hamiltonian is $(-1/N^2+p_r^2/H^2+L^2/R^2)/2$. We check reversal of the radial momentum. Coordinate flight times are recorded but never used by the inverse.

The inverse uses only [angle tables](lens-angle.csv), B and the calibrated speed. Sample uniformly in $\theta$, cubic-interpolate the angle curve and substitute $b^2=u^2+(B^2-u^2)\sin^2 y$ for the inverse integral. Root finding then matches the depths. The claimed precision is for smooth simulated examples.

| Check | Result |
|---|---|
| [Direct rays](lens-direct.csv), six impacts, four profiles, three speeds | Largest angular difference from the Hamiltonian solver falls from $3.45\times10^{-8}$ to below $3.6\times10^{-12}$ rad at quadrature orders 24 and 256 |
| [Separate refinements](lens-refine.csv), positive profile at .8 | 32 direction intervals give $2.77\times10^{-7}$ maximum lapse or radius error or less. With 512 intervals the 32-point inverse gives $2.35\times10^{-7}$ or less. The refined result is below $10^{-12}$ |
| [Recovered profiles](lens-data.csv), six depths | Error below $3.1\times10^{-12}$ across all profiles at speeds .8 and .99, including the held-out .000073 |
| [Additional rounded-data diagnostic](lens-rounded.csv), 100 depths | Rounding each sampled swept angle to one microradian before interpolation gives maximum absolute lapse errors $1.43\times10^{-7}$ at .8 and $3.86\times10^{-6}$ at .99 or less. This rounding comparison was added after the planned precision checks |
| [Wrong speed](lens-speed.csv) | Entering .79 instead of .8 biases the inferred lapse by .00466 near depth .75, far larger than the deformation |
| [Turning profiles](lens-turn.csv) | .25 fails the monotonicity hypothesis. No single-branch inversion reported |

The [figure](lens.png) plots the inferred lapse relative to the true common baseline at the same depth, indexed by the changed body's areal radius. Baseline normalization of the plot is for display only. The inversion requires no baseline. The full angular grid has 512 intervals and is not 512 independent trials.

## One predeclared instrument comparison

Set $\sin\theta=.55$ and launch neutral noninteracting probes at .8 c through the static baseline and the positive deformation. The [direct solver](lens-direct.csv) predicts total swept angles 2.44832753 and 2.44841312 radians. The difference is approximately $85.595$ microradians. The matched light comparison gives exactly zero. Hold boundary radius and clock fixed, independently calibrate velocity and direction at entry, position resolution at exit, static material state, timing and absence of nongravitational deflection. Record every exit, label, winding, time and failure. Missing exits or unknown windings invalidate the following forecast. The availability of such a compact, material-transparent apparatus has not been established.

For 512 independent attempts each, per-return Gaussian RMS 50 microradians and an independently verified combined bias at most 5 microradians, the standard error of the contrast is 3.125 microradians. Absolute mean difference above 20 microradians challenges equality of the two trajectories. Under the projected shift a null would challenge this calibrated pair or the propagation model. [Worst-case tails](lens-test.csv) give two-sided size below $7.94\times10^{-7}$ and miss below $4.7\times10^{-84}$ conditional on the Gaussian assumptions. These extreme tails are analytic forecasts only. Poor alignment or weak material forces would dominate them. Independent simulations with seeds 3112001–2 at 512 and 2,048 trials meet 99% joint normal bands. No other angles have a decision cutoff. [Replay](README.md#replay) also checks the flat chord to $10^{-9}$.

**Simplicity.** The conventional Hamilton equations and the geometric construction require the same two radial functions, radius calibration, incidence and one speed ratio. Two one-dimensional integrations recover the missing functions from the boundary scans in this restricted class. The construction removes the need to prescribe pressures in a static geometric inverse problem. It neither explains probability nor produces energy spacing. A massive body is a physical extra probe. Its trajectory is insensitive to its absolute rest mass. A quantum matter-wave phase would require an additional relation of mass and motion to phase.
