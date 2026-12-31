# 32N · A radiation comparison at fixed memory and angular energy

[Short explanation](memory.md) · [Screen and comparison](memory-protocol.md) · [Full-action proof](memory-sky.md) · [Solver](memory.py)

## What is being compared?

A prescribed point charge $Q$ moves along the positive $z$ axis in flat spacetime. It starts at rest. Use dimensionless source time $t=t_{\rm lab}/\tau$, position $X=z/(c\tau)$, speed $\beta=dX/dt$ and direction cosine $\mu=\cos\theta$. The distant observation time in ticks is $u=t-\mu X$ after subtracting the common light travel time. Thus $du/dt=1-\mu\beta>0$. All observation apertures are fixed in these directions. We first take the leading radiative field at large radius, then integrate in retarded time. A fixed-radius electrostatic field integrated forever is not this observable.

In SI units, writing the large radius as $r$, the polar Liénard–Wiechert term and its Fourier transform in dimensionless variables are
$$
E_\theta=\frac{Q}{4\pi\epsilon_0 c r\tau}g_\mu(u)+O(r^{-2}),
\quad g_\mu=\frac{\sqrt{1-\mu^2}\,\beta'(t)}{(1-\mu\beta)^3},
\quad F_\mu(\nu)=\int g_\mu(u)e^{i\nu u}du,\quad \nu=\omega\tau .
$$
The sign uses the direction of increasing $\theta$. For negative $Q$ it reverses. The radiation magnetic field is $\hat r\times E/c$. With $K=Q^2/(16\pi^2\epsilon_0 c)$ of dimension action, outward flux and Parseval give
$$
\frac{dE}{d\Omega}=\frac K\tau\int g_\mu^2\,du
=\frac K{\pi\tau}\int_0^\infty |F_\mu|^2d\nu,
\qquad
\frac{d\mathcal A_{\rm band}}{d\Omega}=
\frac K\pi\int_{\rm band}|F_\mu|^2\frac{d\nu}{\nu}.
$$
The last definition adds oscillator actions $dE/\omega$. It differs from the action functional varied to obtain the equations of motion. This is ordinary electrodynamics, consistent with [Artru, §3](https://arxiv.org/pdf/2003.03820).

## Why the summaries agree

Set $s=(0,2,7,9)$ in A and $(0,4,5,9)$ in B. Each ramp lasts one tick and adds .1 to $\beta$ at constant rate. At other times $\beta$ is constant. The optional brake adds $-.4$ over $[12,13]$. Each unbraked history ends its last ramp at $X=2,\beta=.4,t=10$, since $X(10)=.1\sum_i(10-s_i-.5)$. With the brake both end at $X=3,\beta=0,t=13$. The unbraked charge later recedes without bound. Its nonzero memory does not contradict [the bounded-source restriction](https://arxiv.org/pdf/physics/0003064). The braked trajectory stays in a bounded region.

Let $H=\sqrt{1-\mu^2}\beta/(1-\mu\beta)$. Then $g_\mu=dH/du$ and, integrating only between the common endpoints that contain all acceleration,
$$
M_0=\int g_\mu du=[H],\qquad
M_1=\int u g_\mu du=[uH]-\sqrt{1-\mu^2}\,[X].
$$
Both are identical in the two histories. Changing the time origin adds the same multiple of $M_0$ to both first moments. The second moments need not agree. For the energy one has
$$
\int g_\mu^2du=(1-\mu^2)\int\frac{\beta'(t)^2}{(1-\mu\beta)^5}\,dt .
$$
Each ramp visits the same speed with the same acceleration and the waits cost zero. This equality holds for all $\mu$ including the poles, where both radiative fields vanish. The time reparametrization is exact, without a slow-speed approximation. The drives must supply the change in mechanical energy plus radiative energy, including the work done during braking and any change in bound field energy. A prescribed current does not specify an isolated energy-conserving accelerator. Ignore self-force corrections only in the sense of controlling the motion externally. The asymptotic inertial states avoid a persistent acceleration energy at the endpoints.

Memory alone does not determine energy either. Scaling all times and positions by the same positive factor leaves $\beta$ and $M_0$ fixed and scales the energy inversely. The full action, if finite, is invariant under that scaling. This is why a change of duration alone is inadequate to disprove an action rule. Here the duration and displacement agree before any such scaling.

## A gauge-invariant phase comparison

Compare two charged-probe paths forming a small spacetime rectangle along the same angular arc at a large radius, spanning the complete pulse between fixed retarded times. As an ideal Wilson loop the phase is the flux of the electromagnetic field tensor multiplied by probe charge $q_{\rm probe}/\hbar$, modulo $2\pi$. The leading electric contribution for an arc of increasing polar angle, up to orientation, is
$$
\Phi=\frac{q_{\rm probe} Q}{4\pi\epsilon_0 c\hbar}
 \int_{\theta_1}^{\theta_2} M_0(\cos\theta)\,d\theta
=\frac{q_{\rm probe} Q}{4\pi\epsilon_0 c\hbar}
\left[\log(1-\beta\cos\theta)\right]_{\theta_1,\rm in}^{\theta_2,\rm out}
\pmod{2\pi}.
$$
The double bracket denotes the difference between the endpoint-angle differences evaluated at the outgoing and incoming speeds. This follows by integrating $rE_\theta$ over time and angle. A spacetime loop is a defined field observable. Its equal-time spatial segments would require synchronized boundary measurements or suitable reference links to reconstruct. It is not the proposed worldline of one massive probe moving instantaneously along an arc. A small stationary test charge instead acquires impulse $q_{\rm probe}\int E_\theta dt_{\rm lab}$ in the weak-probe limit.

A large gauge description can encode a change in a boundary potential. A single absolute potential is gauge dependent. The loop above compares paths and is invariant under admissible gauge transformations. An ordinary smooth compact $U(1)$ phase need not wind once on this contractible rectangle. The loop phase varies continuously with speed and includes $\hbar$ as an input. A topological magnetic flux condition or a special material phase law would impose more physics. No quantization of the pulse action follows from comparing angles modulo $2\pi$. This electric flux comparison differs from the subleading circulation in [Eqs. (11)–(13) here](https://arxiv.org/pdf/1703.06588).

## Where the time information survives

At $\mu=0$,
$$
F_0(\nu)=\frac{\sin(\nu/2)}{\nu/2}\sum_i j_i e^{i\nu(s_i+1/2)} .
$$
Before the brake, at $\nu=\pi/2$ the four phases after removing the common midpoint factor sum to zero for A and to $2+2i$ for B. The per-direction score $|F_0|^2/.4^2$ is zero or $4/\pi^2$. In the registered aperture $|\mu|\le.005$, $|\nu-\pi/2|\le.01$, remove the phase at $t=5,X=1$ in each transform. Each integrand in source time differs from the central one by a phase rotation at most $.01(5)+.005(\pi/2+.01)(1)<.058$ radians. The factor $\sqrt{1-\mu^2}/(1-\mu\beta)^2$ differs from one by less than .0041. By the triangle inequality the normalized amplitude changes by less than .063. Hence the spectral score difference exceeds $(2/\pi-.063)^2-.063^2>.32$ throughout the patch. Neither score reaches the clipping level. This also proves strict ordering of the positive-frequency band actions there.

The [band table](memory-band.csv) gives mean scores .00001385 and .4052503 for the specified patch. Braking changes the spectrum and reverses this particular band comparison. The [log-kernel calculation](memory-sky.md) instead compares the **entire** braked action. These are distinct tests. [The first two moments and squared integrals](memory-data.csv) agree to $10^{-9}$ or better. The [time-step control](memory-step.csv) sums increments of apparent velocity at independent retarded midpoint times. Moving a single ramp changes the displacement even though the memory still agrees. Equal smoothstep ramps preserving the velocity increments and mean ramp speed give the same endpoint equalities. The finite-band effect persists with those ramps and with the held-out step .08. The all-angle certificate uses the linear ramps.

## Quantum comparison, zero frequency and instruments

For a classical external conserved current, linear coupling to the free quantized transverse field displaces each mode from vacuum. In any finite positive-frequency band the outgoing state is coherent, its excess mean energy is the classical spectral energy, and the mean photon count is $\mathcal A_{\rm band}/\hbar$. Ideal counts on the admitted modes are Poisson. For the unbraked histories, $F_\mu(0)=M_0\ne0$ away from the poles, and action grows as $K|M_0|^2\log(1/\nu_{\min})/\pi$ per unit solid angle. The [cutoff table](memory-ir.csv) holds the upper limit fixed. A nonzero memory does not define an ordinary finite-photon Fock displacement down to zero frequency. See [Prabhu et al. §4](https://arxiv.org/pdf/2203.14334). A physical charged scattering experiment further involves dressing, recoil, additional currents and finite detector response. No claim about inclusive infrared cross sections is needed.

For a finite clock and aperture, a calibrated array can record both field quadratures relative to a shared phase reference, the radiative area, first moment and squared field. Cover the complete radiative interval and reconstruct the finite-time Fourier integral digitally. Resolving two nearby test frequencies of a **known finite record** is evaluation of a transform, not evidence of independent frequency bins. Additional late radiation or a high-pass front end can bias the memory. Absolute time offsets, phase drift, source jitter, finite beam size, detector bandwidth, electrostatic fields and reflections require controls. The [range check](memory-range.csv) uses the full finite-distance Liénard–Wiechert field including the velocity term on a gated source interval $[-1,11]$ for the unbraked case. At $r/(c\tau)=10^5$ sampled amplitude errors are below .000027. This numerical check does not prove exact equality at a finite radius.

For an engineered comparison, replay the two prescribed field histories, verify the motion and the actual receiver transfer function separately, and test the normalized squared signal averaged over the registered aperture and band. Use a calibrated absolute normalization from .4 of the reference speed, not the area of each individual noisy pulse. The [simulation](memory-test.csv) converts a clipped bounded reading to a bit with that probability using an independent uniform draw, solely to demonstrate sampling uncertainty. That bit is not a photon. Keep every pulse. Under independent groups, 2,048 per group, mean bias at most .03 each and equal true means, the probability of a B minus A gap above .14 is bounded by $\exp[-2048(.14-.06)^2]$. At a true gap .30 or greater the miss bound is $\exp[-2048(.30-.06-.14)^2]$. Include independent calibration uncertainties in the total size. A deliberate .18 drift fakes a difference. The grid itself supplies no trials. Equality of memory and angular energy must be audited independently, with a specified source and response budget. An ordinary Maxwell calculation already predicts the distinction. This experiment tests the adequacy of reduced boundary data, not a failure of quantum theory.
