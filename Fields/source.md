# 26C · Catching a wave before a deadline

[Plan](../RESEARCH_PLAN.md) · [Screen and frozen comparisons](source-protocol.md) · [Photon cost proof](source-cost.md) · [Code and data](README.md)

## What a meter sees

Imagine two cables feeding a small electrical oscillator. During a pulse some energy builds up in the oscillator and some flows away. Later the oscillator radiates back down the same cables. The circuit stays connected throughout. How much can it hold at a time we choose?

The best incoming pulse resembles a recording of the oscillator ringing down, played backward. This has been used to load optical resonators. There is a catch for a very short voltage pulse. Its positive and negative areas must cancel if it is to represent a coherent wave with a finite average number of photons on an ideal infinite line. The waveform that stores the most energy will usually miss this requirement.

![Voltage waveforms, energy fractions and the cost in soft photons of approaching the unrestricted optimum](source.png)

For one example with a deadline about a sixth of a free oscillation period after the pulse begins, we get the following results.

| Condition on the two incoming voltages | Greatest fraction of the **entire** pulse energy stored at the deadline |
|---|---:|
| Both voltage integrals must cancel by the deadline | 13.88% |
| Give them another equally long interval to cancel | 40.41% |
| Any waveform of finite energy, including a nonzero integral | 77.22% |

There is no backward action in the middle row. Anticipating a later correction lets us choose a different early waveform. For that row 55.19% of the energy has arrived by the deadline, 14.79% has gone back down the lines and 40.41% is in the oscillator, up to rounding. The remaining 44.81% pays for the later correction. By the time it ends the oscillator holds 31.20%.

**Two surprises.** At certain deadlines the best pulse already balances. At other deadlines, making the correction weaker and longer can recover almost all the unrestricted efficiency. The [price in low-frequency photons](source-cost.md) grows without bound even when the total energy is fixed. A real receiver can miss most of that growth.

**A meter test.** Record calibrated incident and departing voltages on both lines. Integrate incident power minus outgoing power up to the deadline and divide by the energy sent over the entire trial. An independent readout of flux and voltage can check this subtraction on repeat preparations. This measures temporary energy storage. The ordinary coherent quantum prediction for the excess mean is the classical circuit answer. Neither calculation selects a permanent detector record.

## A local action with a dynamical source

Let the outward coordinate of each semi-infinite line be $z\ge0$, the flux field be $\phi_j$ with voltage $\dot\phi_j$, and the capacitance and inductance per length be $c_\ell,\ell_\ell>0$. The shunt oscillator has flux $q=\phi_j(0,t)$ at both endpoints, capacitance $C>0$ and inductance $L>0$. Use the action

$$
 \mathcal S=\frac12\int dt\left[C\dot q^2-q^2/L+
 \sum_{j=1}^2\int_0^\infty(c_\ell\dot\phi_j^2-\phi_{j,z}^2/\ell_\ell)\,dz\right].
$$

Variation gives free wave speed $v=1/\sqrt{c_\ell\ell_\ell}$ and $C\ddot q+q/L=\sum_j\phi_{j,z}(0,t)/\ell_\ell$. The lower spatial endpoint has a plus sign. Write $v_j$ for the incoming voltage and $o_j$ for the outgoing voltage. Their profiles depend respectively on $t+z/v$ and $t-z/v$. For admittance $Y=1/(\ell_\ell v)$,

$$
 o_j=\dot q-v_j,\qquad
 C\ddot q+2Y\dot q+q/L=2Y(v_1+v_2),\qquad
 \dot E_{\rm osc}=Y\sum_j(v_j^2-o_j^2),
 \quad E_{\rm osc}=(C\dot q^2+q^2/L)/2 .
$$

The full energy adds the positive line integrals, obtained by changing the minus sign to plus in the line part of the action. For finite packets it is conserved. A prepared oscillator with no incoming pulse is a source, and the same equation accounts for its radiation. In the loading trials the preparation supplies the incident energy and the oscillator begins at rest in the classical description. No time-dependent switch or external pump acts at the junction. Preparing the incident waves costs at least their energy in an ideal matched generator. The model makes no estimate of additional laboratory dissipation.

This is the flux version of the [Lamb and circuit boundary problem](source-protocol.md#originality-checkpoint). It is an interacting system with linear equations. It cannot predict photon–photon scattering or saturation.

### Frequency check

Write $\Omega=1/\sqrt{LC}$ and $\gamma=Y/C$. In the convention $e^{-i\omega t}$ set $D=\Omega^2-\omega^2-2i\gamma\omega$. The even and odd scattering amplitudes are

$$
 S_e=-1-4i\gamma\omega/D=-D^*/D,\qquad S_o=-1
$$

for real $\omega$. The odd input never excites the node. The poles $-i\gamma\pm\sqrt{\Omega^2-\gamma^2}$ are stable in all three damping regimes. The real-frequency moduli are one. A single incident line therefore has transmission $4\gamma^2\omega^2/|D|^2$ and reflection $1$ minus that. On resonance the transmission is unity. Turning off the coupling at a fixed nonresonant frequency recovers reflection in the singular decoupling limit. For no incident waves the energy decays as it escapes to infinity.

The same unitary matrix maps incoming to outgoing photon annihilators in the stationary scattering representation. There is no positive/negative frequency mixing and no spontaneous photon production by the static junction. There is no normalizable trapped positive-frequency oscillation since an oscillating endpoint would continue to radiate into the gapless lines. The positive-frequency vacuum is the reference state, not an initially isolated oscillator suddenly coupled to empty lines. [The bandwidth audit](source-cost.md#high-frequencies-and-the-vacuum) explains how to define the finite excess.

## The geometry of loading

The observed energy supplies a natural Euclidean norm on the two real oscillator coordinates

$$
 x=(q/\sqrt{2L},\sqrt{C/2}\,\dot q)^t .
$$

The incident real waveforms have squared norm $\int Y(v_1^2+v_2^2)\,dt$. Let $u=\sqrt{Y/2}(v_1+v_2)$ and use the corresponding difference for the odd input. These are orthogonal energy coordinates. Only the even component matters. Its equation is

$$
 \dot x=Ax+Bu,\qquad
 A=\begin{pmatrix}0&\Omega\\-\Omega&-2\gamma\end{pmatrix},\qquad
 B=2\sqrt{\gamma}\binom{0}{1}.
$$

Take $T>0$, define $h(s)=e^{As}B$, and let $H$ map a waveform to the state $x(T)=\int_0^T h(T-t)u(t)\,dt$. Two rows of $H$ are the two matched waveforms. Maximizing squared final length at unit energy gives the largest eigenvalue of the two-by-two matrix

$$
 W=HH^t=\int_0^T h(s)h(s)^t ds=I-e^{AT}e^{A^t T}.
$$

The final identity follows by integrating the derivative of the exponential product using $A+A^t=-BB^t$. A free decay run backward, with the sign of the time-odd variable reversed, yields the same profiles up to signs. This is ordinary time reversal of a deterministic equation and requires no physical future boundary.

Allow a correction over another $S\ge0$. The waveform must have zero integral by $T+S$ and incident energy is counted over $[0,T+S]$. Extend the two rows by zero beyond $T$, then subtract their means on the full interval. This is the orthogonal projection onto functions with zero integral. Put $b=\int_0^T h(s)\,ds$. The sharp achievable fraction is

$$
 \lambda_S=\lambda_{\max}(W_S),\qquad W_S=W-\frac{bb^t}{T+S}.
$$

Indeed for a unit top eigenvector $e$ the attaining waveform is

$$
 u(t)=\frac{e^t}{\sqrt{\lambda_S}}\left[\mathbf1_{[0,T]}(t) h(T-t)-\frac{b}{T+S}\right],\quad 0\le t\le T+S .
$$

Set the first term to zero after $T$. The projected row has squared length $\lambda_S$, and its normalized version maps to $\sqrt{\lambda_S}\,e$. The odd mode cannot cancel an even integral when each physical line must balance individually. Driving one line alone puts half the incident energy in the odd mode, exactly halving each optimum. Opposite drives give zero.

Both $W$ and $W_S$ are positive definite since the rows are linearly independent even modulo constants. To see this, a constant scalar combination of $h$ has zero first and second derivative at zero, and $AB,A^2B$ span the plane for $\gamma,\Omega>0$. The eigenvalues are strictly below one because $e^{AT}$ is invertible. When a coupling is exactly zero there is no loading, and this normalization of the drive or the maximizing waveform can become singular. For fixed positive coupling and large $T$, both optima approach one.

**Very short pulses.** Expand $h(s)=B+sAB+O(s^2)$. Without balancing, the best fraction is $4\gamma T+O(T^2)$. Balancing by $T$ erases the constant term and replaces $s$ by $s-T/2$, giving

$$
 \lambda_0=\frac{\gamma(\Omega^2+4\gamma^2)}{3}T^3+O(T^4).
$$

For $S=\rho T$, $\rho>0$ fixed, the leading term is $4\gamma T\rho/(1+\rho)$. The change in power comes from removing one direction in the space of waveforms. It does not require a new path for the light.

### Exactly when is balancing free?

For every finite $S$ the optimum drops strictly **except at integer multiples of a damped half period** in the underdamped case. Here is a check of the exception and its converse. In this paragraph measure time in $1/\Omega$, rescale the drive to preserve its norm and write $y=\gamma/\Omega$. Let $d^2=1-y^2$,

$$
 c=e^{-yT}\cos(dT),\quad u=e^{-yT}\sin(dT)/d,\quad a=yu,\quad
 e^{AT}=\begin{pmatrix}c+a&u\\-u&c-a\end{pmatrix}.
$$

Use the continuous limit for $d=0$ or the real hyperbolic form when $d$ is imaginary. Then $b=2\sqrt y(1-c-a,u)^t$. A direct determinant gives

$$
 \det[b,Wb]=8y a u (1-2a-e^{-2yT}).
$$

The parenthesis is $2e^{-yT}[\sinh(yT)-y\sin(dT)/d]$, strictly positive. For real $d$ use $\sin(dT)/d\le T$. For imaginary $d$ use that $\sinh(xT)/x$ increases for positive $x$ and $\sqrt{y^2-1}<y$. Thus for $u\ne0$, $b$ is not an eigenvector. Equality after the negative rank-one correction would require a top eigenvector orthogonal to $b$, forcing $b$ itself to be an eigenvector in two dimensions. When $u=0$, $W=(1-e^{-2yT})I$ and one optimal direction is perpendicular to $b$. This occurs exactly at the stated times.

At $y=0.4$ the first such deadline is 3.427759, and both optima are 93.5572%. Near it a finite-resolution comparison can be deceptive. An initial check incorrectly demanded that every nonzero drop exceed $10^{-10}$. At $y=0.1$ and 0.1% above the first half period the drop was only $4.11\times10^{-11}$. A 60-digit calculation confirmed it. The [retained data](source-exceptions.csv) use the agreed absolute tolerance for numerical agreement and keep the mathematical distinction from zero separate.

## Tests, a possible experiment and the decision

* [Direct Kirchhoff integration](source.py) evolves flux, voltage and the two outgoing energy meters. It verifies the continuum predictions within $5.7\times10^{-14}$ at final resolution. An independent discretization builds the response to piecewise constant voltage bins with no analytic optimum as input. Its two singular values squared agree to $1.03\times10^{-6}$ with 2,048 bins per active interval. [Refinement](source-checks.csv) includes separate integration and time steps. These are deterministic errors, not sampling uncertainties.
* [Seven circuit and time choices](source-loading.csv) include critical and overdamped regimes. [Pulse profiles](source-pulses.csv) · [Short-time powers](source-short.csv) · [Port and amplitude failures](source-port.csv). Doubling the incident amplitude quadruples the stored excess energy. Reversing one of two equal drives removes it completely. [Frequency checks](source-scatter.csv) independently solve for the two port currents. Subtracting the incident wave twice in the outputs deliberately violates passivity.
* **Proposed test.** Use a characterized transmission-line analogue at $Y/(C\Omega)=0.4$. At a resonance of 10 MHz the primary deadline is about 15.92 ns. A 50 ohm line calls for approximately 796 pF and 318 nH. These values set scales for feasibility checks, with no claim about the bandwidth of a real inductor. Use bright coherent signals. Measure both signed voltage traces with a directional coupler on each line, including the late correction. Calibrate incident energy, time zero and channel responses independently. Resolve the oscillator frequency and linewidth in separate weak sweeps. Precompute the waveform error including rise times and propagation delays, clipping, parasitic impedances, loss and recording tails. Integrating a clipped voltage to zero does not verify zero area on the full line.
* The two primary fractions with total energy normalization are 0.138758 and 0.404062. Use 5,478 independent launches per waveform, interleaved. Hoeffding's bound with a union over two means gives simultaneous 95% half-width $\sqrt{\log(80)/(2n)}\le0.02$. Add a separately established absolute bias bound of 0.01 per mean. Reject this calibrated implementation if either mean differs from its prediction by more than 0.03. Scores must be bounded in $[0,1]$ with the effects of clipping and all missed readings included in the bias budget. If these conditions cannot be met, report the limitation. No other case is confirmatory and no apparatus data were taken.

**Assessment.** Both descriptions need two real oscillator coordinates, one coupled waveform and an orthogonal unused combination, the frequency, damping and time calibration. Converting to volts and joules needs the impedance scale. No fit was made. The projected waveforms explain the time restriction with two vectors and one excluded direction. They reduce the optimization, with exactly the conventional linear control predictions. Continuous phase and wave propagation survive. A minimum over histories that picks a single route, the absolute action scale and a permanent energy record are absent. The [photon calculation](source-cost.md) uses additional quantum assumptions. It also identifies why replacing a coherent pulse by a one-photon preparation requires a separate analysis.
