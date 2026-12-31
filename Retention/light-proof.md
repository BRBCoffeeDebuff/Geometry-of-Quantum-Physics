# 31J · Identical optical records with opposite local fluxes

[Reader's explanation](light.md) · [Literature and frozen comparison](light-protocol.md) · [Reproduction](README.md#replay)

## Result

Consider minimally coupled classical Maxwell theory in four spacetime dimensions, neglecting backreaction. Sources and instruments are in an exterior collar. Matter is transparent and electrically neutral with the vacuum constitutive law. In this class there are spherical, asymptotically flat, horizon-free histories with the following properties.

1. They agree initially and on the whole exterior throughout. They agree on the proper time of the center and of a specified worldtube with constant area.
2. Every permitted electromagnetic source gives the same exterior field and all exterior null ray observations agree.
3. Their Einstein stress tensors satisfy the dominant energy condition (DEC). The integrated locally measured energy crossing the marked tube can have **either sign or be zero**. Its enclosed Misner–Sharp mass changes accordingly.

The histories have different internal stresses. The claim is about identifiability from the stated measurements, with unknown matter physics. It would be incorrect to infer nonuniqueness of the Einstein initial value problem with all matter equations and data fixed.

## The optical reason

Replace g by $\tilde g=e^{2u}g$ with real u vanishing in the observing region. The Hodge star on p-forms scales by $e^{(4-2p)u}$. In particular the equations $dF=0,\ d{*}F=J$ for the electromagnetic two-form F and fixed source three-form J are identical. This is the [established conformal invariance](light-protocol.md). Equivalently the tensor density $\sqrt{-g}\,g^{ac}g^{bd}$ acting on F is unchanged. The retarded problem with the same incident data therefore gives the same coordinate two-form everywhere, including during a time-dependent change. Converting F to readings uses identical frames in the common exterior. The local fields measured by observers inside the changed region can differ.

Null curves and causality agree. Null geodesics have the same paths, generally different affine parameters, and the same endpoint times and angles for exterior clocks. Endpoint frequency ratios for the same wavefronts agree as well. Thus a minimum of optical travel time, all stationary arrivals or a coherent sum of electromagnetic waves each lacks the information distinguishing this pair. Completeness of a quantum boundary algebra would be a much stronger premise.

## A regular matter example

Use $G=c=1$, signature $-+++$ and lengths in units of the outer radius. For $0\le r\le1$ set

$$
g=-N^2dt^2+dr^2/f+r^2d\Omega^2,\quad
m=.25r^3-.15r^5,\quad f=1-2m/r,\quad
\nu=\log N,\qquad \nu'=\frac{m}{r^2 f}.
$$

Match to Schwarzschild mass .1 at 1 with $N(1)=\sqrt{.8}$. Both m and its derivative match there and the lapse and radial extrinsic curvatures agree. No thin shell is needed. Density is continuous with a slope change at the surface. The material interior is smooth in space. At the center $m=O(r^3)$, $f=1+O(r^2)$ and $N'=O(r)$. The static spherical Einstein equations or direct substitution give

$$
8\pi\rho=2m'/r^2=1.5(1-r^2),\qquad
p_r=0,\qquad p_t=\rho r\nu'/2 .
$$

Thus the radial and tangential stresses differ even before the change. $f\ge 19/24>.79$ and $N\ge \sqrt{.8}\exp[-.25/(2\cdot.79)]>.76$. These estimates follow by minimizing f and integrating $\nu'\le .25r/.79$.

Write $R=.5,\ w=.3,\ z=(r-R)/w$. Set

$$
u=\alpha s(t)\phi(z),\qquad
\phi(z)=z\exp[1-1/(1-z^2)]\quad (|z|<1),
$$

with $\phi=0$ elsewhere. For $x=t/10$ between zero and one, take $s=10x^3-15x^4+6x^5$, extended by 0 before and 1 after. This profile is twice continuously differentiable in time. Test $|\alpha|\le10^{-4}$. The deformation vanishes with all spatial derivatives near the center and exterior. At r = R, $u=u_t=0$ and $u_r=\alpha s/w$. The new areal radius is $\tilde r=e^u r$, strictly increasing on each slice by the derivative bounds below. In particular r = R is the same physical area in each history. The center, marked tube and boundary clocks all agree. This is a prepared internal change with a prescribed time profile. No outside trigger or superluminal synchronization is inferred.

## Analytic stress and energy check

Set $\tilde T=\tilde G/(8\pi)$. Its divergence vanishes in the new geometry by the contracted Bianchi identity. Use the four-dimensional identity

$$
\tilde G_{ab}=G_{ab}-2\nabla_a\nabla_bu+2u_a u_b
+g_{ab}\big(2\Box u+\nabla^c u\nabla_c u\big).
$$

To show a uniform DEC, use an orthonormal frame for the base metric. Put $X=u_t/N,\ Y=\sqrt f\,u_r$. The independent Hessian entries are

$$
H_{00}=u_{tt}/N^2-f\nu'u_r,\quad
H_{11}=fu_{rr}+f'u_r/2,\quad
H_{22}=H_{33}=fu_r/r,\quad
H_{01}=\sqrt f(u_{tr}-\nu'u_t)/N.
$$

In the rescaled orthonormal frame denote $8\pi e^{2u}$ times the density, pressures and signed outward flux by $D,P_r,P_t,J_o$, with flux equal to minus the covariant time-radial component. Direct substitution gives

$$
\begin{aligned}
D&=8\pi\rho-2H_{11}-4H_{22}+3X^2-Y^2,\\
P_r&=-2H_{00}+4H_{22}-X^2+3Y^2,\\
P_t&=8\pi p_t-2H_{00}+2H_{11}+2H_{22}-X^2+Y^2,\\
J_o&=2(H_{01}-XY).
\end{aligned}
$$

A sufficient condition is $D\ge\max(|P_r|,|P_t|)+2|J_o|$. Indeed for every future observer with spatial velocity of norm at most one the measured energy current, divided by the common boost factor, has time component at least $D-|J_o|$ and spatial norm at most $\max|P_i|+|J_o|$.

**Bounds between grid points.** For $v=1/(1-z^2)\ge1$, the first and second derivatives of $\phi$ are $e^{1-v}(1-2z^2v^2)$ and $ze^{1-v}(-6v^2-8z^2v^3+4z^2v^4)$. Using $\max v^j e^{1-v}=j^j e^{1-j}$ for integers $j\ge1$ gives $|\phi|\le1,\ |\phi'|<4,\ |\phi''|<90$. Also $|s'|\le .1875,\ |s''|\le .06$. Consequently throughout $.2<r<.8$,

$$
|u_r|<.001334,\quad |u_{rr}|<.1,\quad |u_t|<.000019,\quad
|u_{tt}|\le .000006,\quad |u_{tr}|\le .00025 .
$$

Use $|f'|\le 1,\ |\nu'|<.32$ and $8\pi p_t\le1.5(.25)r^2(1-r^2)/(2\cdot.79)<.060$. Then $|H_{00}|<.00045,\ |H_{11}|<.10067,\ |H_{22}|<.00667,\ |H_{01}|<.00034$. With $8\pi\rho\ge.54$ on this support these yield $D>.311$, $|P_r|<.028$, $|P_t|<.276$ and $|J_o|<.0007$. The strict DEC follows. Elsewhere the undeformed stress obeys it directly. In addition the radial norm of the areal-radius gradient is positive since $f(1+ru_r)^2-r^2u_t^2/N^2>0$. The conformal change cannot create an event horizon in this regular causal geometry.

**Failed variants.** The [flat base](light-mesh.csv) violates even nonnegative energy density. At R and the end of the ramp the flat-space density times $8\pi$ is $-4\alpha/(wR)-(\alpha/w)^2$ for positive $\alpha$. This is consistent with [conformal rigidity from focusing](light-protocol.md). The actual base has positive null curvature in the changed region. A deformation of .03 on the material base also fails, reaching a sampled $8\pi\tilde\rho$ below −8.5.

## What really crossed the marked sphere?

Use the invariant spherical mass $\tilde m=\tilde r(1-\tilde g^{ab}\partial_a\tilde r\,\partial_b\tilde r)/2$. At r = R put $K=\sqrt{f(R)}(1+R\alpha s/w)$. The enclosed mass, local outward flux per area and local proper time there satisfy

$$
\tilde m_R=R(1-K^2)/2,\quad
j_o=\frac{\sqrt{f(R)}}{4\pi N(R)}\frac{\alpha s'}{w},\quad
d\tau=N(R)dt .
$$

Thus the time-integrated local outward energy and mass change are related by

$$
Q_o=\int 4\pi R^2 j_o\,d\tau=R^2\sqrt{f(R)}\,\alpha/w,\qquad
d\tilde m_R=-K\,4\pi R^2j_o\,d\tau .
$$

This compares two distinct observables. The changing K weights the local flux when computing the mass loss. There is no area work at this fixed surface. The signal changes sign when $\alpha$ changes sign. The [worked values](light-data.csv) give $Q_o=7.878196\times10^{-5}$ and mass loss $7.448537\times10^{-5}$ for $\alpha=.0001$ from an initial .0265625. All masses and integrated energies scale as lengths. Flux scales as inverse length squared. The exterior stays at .1 throughout. The common exterior time normalization and the initial choice of the areal tube make the difference physically meaningful. It cannot be removed by changing the radial coordinate. The flux is a redistribution in the prescribed matter, **not** absorption of the test radiation.

At a fixed radius the signed outward proper acceleration is $e^{-u}\sqrt f(\nu'+u_r)$. At R the final change is therefore $\sqrt{f(R)}\alpha/w$. With this profile the accelerometer actually gives $Q_o=R^2\Delta a$. This relies on the fixed tube, common local clock and zero change of u on that tube. The acceleration alone need not determine the complete density profile.

**One hypothetical decision.** Prepare independent realizations of the baseline and the prescribed positive deformation. Use 128 each. Hold a negligible probe at the same areal radius and keep the initial time reference. Measure its radial support force per calibrated test mass after settling. Record position, orientation, pulse controls, material motion, exterior reference, all sensor outputs and failures. Reverse the probe axis and compare in the unchanged region to bound offset, calibrate actuator force and inertia independently, and verify negligible backreaction. The dominant systematic is a change in the force or location of the support unrelated to gravity. Require independent bounds on the combined bias of .00003 in inverse-radius units. The expected contrast is .000315128. With independent Gaussian noise .0002 RMS per reading, the standard error is .000025. Above .00015 challenge a nonpositive contrast. A lower result challenges the proposed example and its calibration. Unreported readings invalidate the assumed law. The [tails](light-test.csv) are bounded by $7.94\times10^{-7}$ and $3.24\times10^{-8}$ respectively. No other hypothesis is selected using samples. This is an idealized sensor forecast, not evidence for a realizable material or a new force.

## What additional physics changes the answer?

The counterexample lets anisotropic stresses and radial energy currents be set by the desired geometry. The resulting stress is locally conserved and has causal energy flow, but these are weaker requirements than equations of motion for a stable material. A proof of actual realizability would need such equations, their characteristic speeds and preparation of the controls. The common initial geometry and stress do not specify hidden control states. One can prearrange the profile. The construction supplies no spontaneous detector decision.

In a **static, isotropic** fluid a useful restriction is already known. Suppose the complete optical geometry is given in radial optical distance l, including a common smooth match to the same exterior. Write

$$
ds^2=y(l)^{-2}[-dt^2+dl^2+S(l)^2d\Omega^2].
$$

Here $y=1/N$. The difference of radial and tangential Einstein components vanishes exactly when

$$
y''-\frac{S'}{S}y'-\frac{1-(S')^2+SS''}{2S^2}\,y=0 .
$$

This is [Boonserm & Visser, Eq. (153)](light-protocol.md). Equal exterior and no junction layer fix y and its first derivative at the matching sphere. Uniqueness for this linear ODE wherever $S>0$ then eliminates a distinct conformal factor. At a regular center continuity supplies the endpoint. The theorem assumes a known optical geometry and isotropy. A limited set of rays need not identify S. The condition $p_r=0$ everywhere would also be extra information. In areal coordinates it fixes the radial lapse derivative once m is supplied. The deformed examples need not retain $p_r=0$.

Other possible changes are interior matter signals, nonminimal constitutive laws, a probe with rest mass and a measurement of the gravitational field generated by the probing waves. The [vacuum Einstein–Maxwell inverse theorem](light-protocol.md) uses gravitational response. No such response is included here. Ordinary classical electrodynamics explains the coincidence directly. Canonical quantization or a quantum boundary account would require additional assumptions about states, stress renormalization and the observable algebra. No conclusion about indistinguishability for all quantum observations follows. The free parameter $\alpha$ tunes the transported energy continuously. Boundary optics alone has neither selected an outcome nor fixed a unit of action.

## Independent checks and errors

[Source](light.py) and [figure](light_plot.py) replay with the pinned environment. Grid values are diagnostics. The analytic identities apply to all input waves.

* The [metric calculation](light-metric.csv) takes first and second derivatives of the four-metric by centered finite differences, forms Christoffel symbols and Ricci contractions directly and compares the result with the transformed stress. On six spacetime samples for each of four profiles, maximum errors in the scaled physical components fall from $5.26\times10^{-5}$ at spacing .008 to $1.36\times10^{-8}$ or less at .001. The independently differenced acceleration is within $5.61\times10^{-8}$. The [stress mesh](light-mesh.csv) refines the radial and temporal sampling separately from the derivative steps. The [flux history](light-flow.csv) uses 101 display times. Integrated local energies at 512 intervals agree to $5\times10^{-15}$.
* [Ray segments](light-ray.csv) cross the changed region along monotone branches at impact parameters 0, .14 and .22. In $-A^2dt^2+B^2dr^2+C^2d\Omega^2$, integrate $dt/dr=(B/A)/\sqrt{1-b^2 A^2/C^2}$ and $d\varphi/dt=bA^2/C^2$. Adaptive quadrature and composite Simpson times differ by at most $7.5\times10^{-14}$ at 8,192 intervals. The 128-interval hardest case misses $10^{-6}$, illustrating the need for refinement.
* [Wave check](light-wave.csv) uses an angular divergence-free vector harmonic of order L. In the final static geometry its Maxwell amplitude solves $(A\psi'/B)'+(\omega^2 B/A-L(L+1)AB/C^2)\psi=0$. Propagate the two independent real solutions encoded by complex initial data $(\psi,A\psi'/B)=(1,i\omega)$ at .2. Compare both components at .8 using unsimplified metric factors in each geometry. For L = 1, 2, 5 and frequencies 4, 12, 25 the relative change stays below $1.6\times10^{-15}$. Fourth-order Runge–Kutta relative errors against DOP853 decrease from $8.24\times10^{-5}$ or less to $1.29\times10^{-9}$ or less over 128 to 2,048 steps. The plot shows the real part of one normalized output mode over two periods. The common outer layer propagates the same data onward.
* During the change [all six independent Maxwell coefficients](light-field.csv) are checked at six times on 501 radii, including the opposite and held-out deformations. The exact two-form proof covers the continuous, nonstationary problem. [Seeds 3110001–2](light-test.csv) give 128 and 512 simulated attempts per group. Four contrasts meet simultaneous 99% normal bands.
