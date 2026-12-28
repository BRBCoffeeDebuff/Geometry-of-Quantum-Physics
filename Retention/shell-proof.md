# 31I · An exact absorbing shell comparison in classical gravity

[Explanation](shell.md) · [Prior art and protocol](shell-protocol.md) · [Source](shell.py) · [Numerical cases](shell-data.csv)

## Claim and scope

Use four-dimensional classical general relativity with no cosmological constant and $G=c=1$. Fix two concentric, uncharged, timelike layers at areal radii $A<B$. The outer layer is the marked one. There is no exterior support system. The stress of a layer includes its supports. Assume spherical ingoing null dust with no scattering outwards. Assume the inner layer absorbs everything that reaches it. Allow a choice of local absorption at B, with surface stresses set by the junction equations and subject to the dominant energy condition (DEC).

**Proposition.** For the pulse below, the entire passive classical geometry on $r>B$ and incident stress tensor are compatible with *every* marked proper energy gain from zero through the full locally available amount. This includes the geometry during the pulse. With the initial masses and radii known and the final exterior mass fixed, a single final central-to-outer clock ratio determines both gains. These claims concern integrated gains. The clock need not determine their history.

This is a counterexample to inference from a restricted set of observations. Different internal control settings or materials are allowed. It does not show different outcomes from identical complete Cauchy data and deterministic matter laws. We exhibit admissible stress tensors, without deriving a stable material, a speed of sound, finite-thickness regularization or a mechanism that chooses the absorption. Null dust describes incoherent radial energy transport. There is no assumption of a radiative spherical Maxwell monopole or a single photon with a definite classical metric.

## Junction equations and signs

Use an ingoing Vaidya region on each side of a layer of radius R, with signature $-+++$ and its own advanced time z. Write

$$
ds^2=-f\,dz^2+2\,dz\,dr+r^2d\Omega^2,\quad
f=1-2m(z)/r,\qquad T_{zz}=m_z/(4\pi r^2).
$$

Define $k(m,R)=\sqrt{1-2m/R}>0$ and label the exterior and interior sides by $+$ and $-$. Along the surface $d\tau=k_\pm dz_\pm$. A unit outward normal covector is $dr/k$, the static four-velocity is $\partial_z/k$ and the locally measured incoming luminosity is $L=m_z/k^2$. It is the energy passing inward per proper time, including the area factor $4\pi R^2$. Both sides use a normal pointing toward increasing radius.

With $K_{ab}=e_a^\mu e_b^\nu\nabla_\mu n_\nu$, $\Gamma^r_{zz}=(ff_r-f_z)/2$ gives the mixed components

$$
K^\tau{}_\tau=\frac{m}{R^2k}+\frac{m_z}{Rk^3},\qquad
K^\theta{}_\theta=K^\phi{}_\phi=\frac{k}{R}.
$$

Apply the [Israel equations](shell-protocol.md) $8\pi S^a{}_b=[K]\delta^a_b-[K^a{}_b]$ with $[X]=X_+-X_-$ and $S^a{}_b=\mathrm{diag}(-\sigma,P,P)$. The layer's proper energy and tangential pressure are

$$
E=4\pi R^2\sigma=R(k_--k_+),\qquad
8\pi RP=\left[\frac{k+1/k}{2}+\frac{L}{k}\right].
$$

In particular

$$
\frac{dE}{d\tau}=L_+-L_-,\qquad
m_+-m_-=k_-E-\frac{E^2}{2R}.
$$

The first identity follows by differentiating k with $dz/d\tau=1/k$. Fixed area eliminates pressure work, while the flux term in the pressure is essential for radial momentum balance. The second follows by squaring $k_+=k_--E/R$. The mass jump is different from the locally measured material energy. The factors encode redshift and gravitational binding. In these units masses, times, radii and energies have dimensions of length, L is dimensionless and $\sigma,P$ have units of inverse length. Zero flux recovers [Oppenheim's static formulas](shell-protocol.md). Transparent transmission fixes E even when the mass jump changes.

## Construct the entire history

Set $A=6,\ B=10$. Inside A use flat spacetime. Between the layers use mass $h(w)$ and outside B use $M(v)$. Before the pulse $h_0=.4,\ M_0=.9$. Write $x=v/T$, $M=M_0+.12(3x^2-2x^3)$ for $0\le x\le1$, with constant continuations. The nominal T is 40. Let

$$
q=k(M,B),\qquad b=k(h,B),\qquad d=k(h,A).
$$

All functions in the following equations are evaluated on the **same ingoing front**. A null ray has constant advanced label within a region. At B, $q\,dv=b\,dw$. For an absorbed fraction $a(v)\in[0,1]$ of the local incoming luminosity, impose $h_w/b^2=(1-a)M_v/q^2$. Thus

$$
\frac{dw}{dv}=\frac{q}{b},\qquad
\frac{dh}{dv}=(1-a)\frac{b}{q}M_v,\qquad
\frac{d\tau_A}{dv}=d\frac{q}{b}.
$$

At A the ingoing luminosity is $h_w/d^2$, zero on the core side. The core's flat advanced coordinate on A increases by $d\tau_A$. These strictly increasing matching maps continue before and after the pulse. The incident flux at A follows the incoming null characteristics from B. Equality of front labels implies no simultaneity of the two events in a local inertial frame. No time is accumulated along the null ray. No action at A needs to influence the prescribed incoming data at B.

For any piecewise continuous a, integration gives

$$
\Delta E_B(v)=\int_0^v a(s)\frac{M_s}{q(s)}\,ds,\qquad
b=q+\frac{E_B(0)+\Delta E_B}{B},\qquad h=\frac B2(1-b^2).
$$

Here $M_s$ denotes the derivative. For constant a this is $aB[q(0)-q(v)]$. Hence the attainable gains fill the stated interval. The inner gain is $A[d(0)-d(v)]$. All these solutions have the **same** outside Vaidya metric, with the same normalization and same $T_{vv}$. This proves exterior equality, including local clocks and all classical curvature measurements, by direct isometry on the observed region. For example at fixed $r>B$ the clock rate is $k(M,r)$ with respect to v and the squared Riemann tensor is $48M(v)^2/r^6$. Different absorption cannot be inferred by increasing the number or precision of observations restricted to this region. If the two extreme cases are equally likely, any rule using only this data has success probability 1/2.

In static stretches the round-sphere Brown–York energy with flat subtraction is $r(1-k(M,r))$ and the Misner–Sharp mass is M. During the pulse M is the local spherical mass aspect, not a time-dependent ADM energy of the whole isolated spacetime. An initial spacelike slice reaching spatial infinity can already include the incoming pulse. Birkhoff's vacuum theorem alone would only justify the vacuum stretches.

## Does the construction require impossible stress?

For $T\ge40$ the model obeys a uniform DEC margin. Since $q>.89$ and $0<b\le1$, $0\le h-.4\le .12/.89<.14$ by integration, so $h<.54$ and $b,d>.89$. These bounds close the continuation argument for a horizon-free solution. Both layers have $k_->k_+$, and $k_--k_+=2(m_+-m_-)/(R(k_-+k_+))>.035$. The incoming powers satisfy

$$
L_B^+\le .0045/.89^2,\qquad L_A^+\le .0045/.89^4 < .0072,\qquad 0\le L_-\le L_+ .
$$

Using the pressure equation,

$$
0\le \frac{P}{\sigma}=\frac{1/(k_+k_-)-1}{4}
+\frac{L_+/k_+-L_-/k_-}{2(k_--k_+)}
<.19 .
$$

The bulk null dust satisfies the DEC. At $T=.1$, $M_v=1.8$ halfway through. With full outer capture the second term alone exceeds one. The fast fixed-radius model is inadmissible under this criterion. For the [six fast controls](shell-data.csv) at least one layer fails in every case. This is a bound on these prescribed supports, not a general maximum luminosity.

## What an additional clock supplies

After settling, let C be the frequency received at B from a stationary central test transmitter divided by that transmitter's proper frequency. In the static gap, normalize the lapse to one at B. Then $C=d/b$. A further exterior receiver can use the known common exterior redshift to refer its measurement to B. The inversion is

$$
C^2=\frac{1-2h/A}{1-2h/B},\qquad h=\frac{1-C^2}{2(1/A-C^2/B)}.
$$

It is strictly decreasing in h for $A<B$ and is ill-conditioned as the radii coalesce. A single C determines final h and therefore both proper gains. The exterior mass is required for the outer one. The new datum samples the interior. A delayed probe or an emitter of finite energy changes the boundary problem. The formula assumes the probe limit and known emission frequency. For fixed radii and masses, a local calorimeter on B is a more direct alternative.

| Where the pulse stops | Final h | Outer gain | Inner gain | C |
|---|---:|---:|---:|---:|
| B | .400000 | .133502 | 0 | .970582 |
| Half retained at B by local flux | .463802 | .066751 | .068961 | .965317 |
| A | .527159 | 0 | .138303 | .959910 |

The common exterior mass increase is .12. In the last row the mass jump at B **decreases** by .007159 while B keeps zero additional proper energy. The pulse is blueshifted to the interior. Adding local readings as though they shared a common energy normalization fails.

**Laboratory scale.** To first order in weak gravity, moving an energy U between A and B changes the ratio by about $GU(1/A-1/B)/c^4$ in SI units. For $A=.06$ m, $B=.10$ m and $U=3.31\times10^{-19}$ J this is roughly $1.8\times10^{-62}$. The quoted U is illustrative, comparable to a 500 THz photon if the empirical Planck law is imported. That law is unnecessary for the geometry. The numerical spacetime above has compactness $2M/B$ around .2. The simulated contrast cannot be extrapolated directly to a tabletop optical experiment.

**One prospective comparison.** Assume independent preparations with those compactnesses, calibrated Gaussian ratio noise .008 RMS and a combined adverse contrast bias no larger than .001. Record the incident waveform, areal radii, motion, final masses, emitter reference and both clock rates. Check emitter drift and support shifts on empty preparations, reverse the order of settings, verify static redshift with independently surveyed radii, and retain missing ratios as failed coverage. Reject a nonpositive true contrast for a mean B-capture minus A-capture ratio above .005, with 128 trials each. The standard error is .001. The predicted difference is .010671315. The [Gaussian tails](shell-test.csv) give size at most $3.17\times10^{-5}$ and miss at most $1.50\times10^{-6}$ conditional on calibration. A low contrast challenges the stipulated masses, supports, absorption, clock link or this model together. No other grid comparison has a decision threshold. This is a hypothetical instrument forecast. No such laboratory apparatus is claimed.

## Comparison with holography

A boundary expression for the Hamiltonian supplies a total generator. Reading its numerical value or a passive metric is a smaller experiment than having access to an algebra of quantum boundary operators. The [prior results](shell-protocol.md) on perturbative AdS reconstruction require products of operators, quantum state preparation and a spectrum. The null-infinity statements also have their own observable and state assumptions. A classical metric history does not supply those data. Conversely, a perturbative dressing statement at one time is insufficient to prove equality throughout an absorption history. Here that equality comes from spherical symmetry, the prescribed incoming flux and a constructed solution of the field equations. Gravitational radiation, deviations from sphericity, additional matter signals, interventions and boundary conditions can change the inverse problem.

Ordinary general relativity predicts all of the examples. A semiclassical calculation with the same mean stress tensor as source makes the same metric prediction within that approximation. It gives no individual count distribution without a state and readout. A Newtonian shell calculation explains the leading clock shift with one weighted mass difference. The exact relativistic calculation uses one mass function per illuminated region, one prescribed absorption function, two radii and two stresses fixed by the junctions. It predicts the local gains and clock ratio once those inputs are known. It reduces neither the number of inputs nor the calibration requirements relative to ordinary gravity. The causal front construction requires no minimization over future detector labels. Varying the pulse energy continuously in a neighborhood preserves the strict DEC margin. No action spacing or selection mechanism emerges.

## Reproduction and failures retained

[Replay](README.md#replay) runs [shell.py](shell.py) and [shell_plot.py](shell_plot.py). The solver drives the mass and time changes by local transmission, independently of the integrated gain formula. The [front histories](shell-scan.csv) use common v and independently integrated w and proper times. The symbols q, b, c in the table are $q,b,d$ respectively. The exterior curvature column uses the Vaidya Kretschmann scalar at radius 14. The table's static-like rate $d/b$ during the pulse compares adjacent incoming labels. Only the final static ratio is used for the outgoing clock prediction.

* [Refinement](shell-refine.csv) from 128 to 8,192 intervals checks the mass inferred from integrated energy on the time-varying example to within $3.3\times10^{-15}$ at the finest grid. Finite differences for the two balances and time junction agree within $7.0\times10^{-10}$. Independently differentiating the four-metric to form the normal acceleration and angular curvatures gives pressure ratios within $5.8\times10^{-9}$. Stress admissibility between samples follows from the analytic margin.
* Taking $w=v$ would give different proper times across B. The [mismatch column](shell-data.csv) records the maximum magnitude of the two lapse factors' difference. Dropping pressure already fails the static equations for either massive layer. Dropping its flux contribution fails momentum balance while irradiated. Holding the mass jump fixed is incompatible with transparent transmission.
* [Sampling](shell-test.csv) uses seeds 3109001–2 for 128 and 512 observations per group. All four simulated contrasts lie inside simultaneous 99% normal bands. No simulated time step counts as an independent observation.
