# 31G · What the relative clock measures

[Reader's explanation](proper.md) · [Prior results and predeclared comparisons](proper-protocol.md) · [Independent calculation](proper.py)

## Whose time?

A vacuum light ray has zero proper time. The clocks below are massive systems. Use a weak static field in laboratory coordinates, potential $\Phi$ increasing upward, velocity $\mathbf u$ and lapse $\alpha=d\tau/dt$. To first order,

$$
\alpha=1+\frac{\Phi}{c^2}-\frac{|\mathbf u|^2}{2c^2},\qquad
\Delta\tau=\frac{1}{c^2}\int_0^t
\big[\Phi_A-\Phi_B-(|\mathbf u_A|^2-|\mathbf u_B|^2)/2\big]\,dt'.
$$

For static heights separated by $H$ with constant g this gives $\Delta\tau/t=gH/c^2=\epsilon$. Propagation for a compact, isolated internal register of ground rest mass M and excess energy D along a prescribed path gives the phase operator $\exp[-i(Mc^2+D)\tau/\hbar]$. This imports the mass-energy relation and the quantum phase law. Negligible tides, no internal transitions or path changes conditional on energy, and identical final center-of-mass states are assumptions. A supported laboratory, recoil and light pulses require accounting for forces and all extra phases. The integral omits terms of order $c^{-4}$ and higher. For a real laboratory measure the geopotential and motion, including rotation, along the histories.

For two such paths with the same initial internal state $\rho$, an additional scalar apparatus phase $\beta$ and other path states with overlap $\gamma$, the observable complex interference coefficient is

$$
L=\gamma e^{i\beta-iMc^2\Delta\tau/\hbar}
\operatorname{Tr}(\rho e^{-iD\Delta\tau/\hbar}).
$$

This factorization assumes that the other path states are independent of D. Otherwise evaluate the joint overlap. The probability in the difference port is $(1-\Re L)/2$, using a balanced analyzer initially bright at equality. For one energy, the modulus alone contains no energy information. A control phase of $\pi/2$ can expose the other quadrature. These are applications of the [prior clock results](proper-protocol.md), including Pikovski et al. Eq. (4). No assumption of gravitational collapse.

A reference path or a repeat with an empty carrier can remove a reproducible phase background. It cannot repair lost overlap. If two whole carriers exchange locations, their rest masses give a differential coefficient $(M_1-M_2)c^2$ up to orientation. If the leaked energy $E_*-D$ follows the marked pad, the excitation phase counts $D+(E_*-D)=E_*$ at every split. This defeats a *local* payment test even with perfect subtraction. Support energies, fields binding the excitation and position-dependent forces belong in the budget. The point-particle formula alone cannot assign them to the pad.

## A fixed pair of compatible registers

Let $E_*=\hbar\omega=h_{\rm P}\nu$ be a prepared energy standard, with $h_{\rm P}=2\pi\hbar$. Assume two compatible registers with the same local excitation operator K, one carrying the pad state and the other a reference eigenstate of energy $E_*$. Take A upstairs, B downstairs, and let S swap **only the internal registers**. The phase and time origin of both ideal pulses are specified externally in a common frame. The uncoupled lab Hamiltonian during the hold is

$$
H_0=\alpha_A K_A+\alpha_B K_B+H_{\rm fixed}.
$$

The fixed part commutes with the other terms and S. It includes the two carriers, which may have unequal masses since they stay in place. The control is degenerate or its known phase is removed. The two histories apply $U=\exp(-itH_0/\hbar)$ and $S^\dagger U S$. The change of hold generator is $\epsilon(K_B-K_A)$. For an initial pair $|D,E_*\rangle$, the relative amplitude is

$$
L=\langle U^\dagger S^\dagger U S\rangle
=\exp[-i\omega\Delta\tau(1-v)],\quad
v=D/E_*,\qquad
P_-=\sin^2\!\big[\omega\Delta\tau(1-v)/2\big].
$$

Reversing heights conjugates L. This convention gives the [31F alarm](menu-proof.md) at $\omega\Delta\tau=j\pi$. All common carrier and fixed spectator phases drop out. The relative operator is diagonal in the joint energy basis. The spectral theorem extends the formula by averaging over the distribution of D even for a coherent input entangled with other systems. Equal levels, equal heights or zero wait give zero alarm. An uncompensated pulse bias multiplies L by $e^{i\beta}$. If $E_*$ is unknown, or the pad cannot be isolated in a register with the right spectrum and coherent transfer, the construction supplies no calibrated energy measurement.

## Include the work store

The bare swap changes the laboratory energy by $\Delta=\epsilon(E_*-D)$. The ideal external controller must exchange this work or deliver the corresponding branch phase in some physical way. To see which assumption matters, append a store and let V be an exact joint exchange conserving the **hold** Hamiltonian $H=H_0+H_{\rm store}$. For unbounded spectra require commutation with its spectral projections. The second controlled pulse is the literal joint inverse in the same Schrödinger frame. The same H freely evolves all degrees of freedom between the pulses. Then

$$
V^\dagger e^{-itH/\hbar}V=e^{-itH/\hbar}.
$$

Hence **the difference port is dark for every input, delay and work-store state**. This is the commutation identity of energy symmetry, applied to this proposed clock. With an exact inverse, requiring the two unitaries to agree at every time also implies commutation by uniqueness of the generator. One delay alone can be an alias.

An explicit realization exchanges $|D,E_*,b\rangle$ with $|E_*,D,b-\Delta\rangle$, where b is stored energy. Pair only available levels and leave unmatched states alone. On the paired states the missing phase is exactly the free phase of the store. If the store Hamiltonian during the hold is changed to $r H_{\rm store}$, the L above is replaced by $\exp[-i(1-r)\Delta t/\hbar]$. Stopping the store recovers the externally phased answer. This prescription changes a Hamiltonian conditional on timing. The mechanism doing that work has yet to be supplied. At half rate and tick 67 a 1.5% shortage gives .503927, compared with .999938 for zero rate and zero at unit rate.

**Scope.** Global conservation by itself does not forbid clock interferometry. A switch, a moving support, a second pulse with a different phase, preparation already coherent across different hold energies, or a later comparison with an independent oscillator can change the experiment. The identity applies to commutation with the very same free evolution being probed and an exact joint inverse. An exchange realized over a nonzero interval also needs a switching and propagation model. A change in signal under reversing the instrument would first test those conditions.

## Size of the effect and possible errors

Use the [scale table](proper-scales.csv) with $g=9.81$ m/s², $c=299792458$ m/s and $\nu=5\times10^{14}$ Hz. For P optical periods of differential time, $t=Pc^2/(\nu gH)$. This uses the small lapse difference directly. Computing it by subtracting two floating point numbers close to one can give zero.

| Height difference | Wait for tick 67 | Wait for tick 99 | Wait for 50 periods |
|---|---:|---:|---:|
| 1 m | 613.83 s | 907.00 s | 916.16 s |
| 10 m | 61.38 s | 90.70 s | 91.62 s |
| 100 m | 6.14 s | 9.07 s | 9.16 s |

At 1 m the differential reference frequency is .0545755 Hz. The 1.5% deficit changes it by .000818632 Hz. With 33½ periods the deficit contributes .5025 turns. The signal is large at this wait precisely because the laboratory frequency difference is integrated over a long time. Periodic zeros still occur at other choices.

To meet [31F](menu-proof.md#calibration-and-coherence), a sufficient total phase budget over $0\le v\le1$ is .010 radians at every tick. Each limit below spends that budget **by itself**. Sum worst-case contributions unless a covariance model has been validated.

* At tick 99, a shared fractional error in the redshift, wait or reference frequency must be within $.010/(99\pi)=3.2153\times10^{-5}$. So must an additive error in v from the energy calibration. At 1 m this corresponds to 32.15 micrometres of height or $6.31\times10^{-4}$ m²/s² of extra mean squared-speed difference. The allowed error in integrated differential time is $3.18\times10^{-18}$ s. The corresponding laboratory wait error at fixed height is about .029 s.
* A *differential lab-frame* support shift, residual control detuning or uncanceled light shift accumulated over 907 s must be within $0.010/(2\pi t)=1.75$ microhertz, equivalent to about $1.16\times10^{-39}$ J. Common shifts may cancel. A relative pulse phase counts directly. One uncompensated optical phase $2\pi\Delta\ell/\lambda$ at this frequency allows about .95 nm of path change. Amplitude loss and unobserved motion change visibility separately. If the other degrees of freedom reduce the real contrast factor to $1-\ell$, the probability can shift by $\ell/2$. A phase-only budget cannot silently absorb this.
* An illustrative 87 u carrier has $Mc^2/E_*\simeq3.92\times10^{10}$. Near 49½ cycles a bare path carries roughly $1.94\times10^{12}$ carrier cycles. Without common-mode cancellation its integrated path-time uncertainty must be below $8.12\times10^{-29}$ s for the same phase precision, or a residual unmatched mass must be below $1.19\times10^{-40}$ kg at the specified differential time. These are separate phase-stability estimates with all other errors zero. The static internal exchange cancels the carrier algebraically. It does not require measuring a Compton frequency at that precision. A differential subtraction across separate runs needs independent drift bounds.

## One experimental decision

Calibrate the two protocols on a pair of known levels ($v=.985,1$), preferably first in a programmable finite-dimensional emulator. For the physical proposal choose 100 m and wait for tick 67 using measured gravitational and kinetic shifts. The control starts balanced, the work store starts on a paired interior level, the two internal histories end in the same registers and the final control measurement is in the plus/minus basis. This is a test of the comparison apparatus with known energy states, distinct from measuring the unknown distribution of captured light. Coherent transport over the separation, storage lifetime and closing the work budget are unverified. No independent feasibility claim follows from the wait estimate.

Before unblinding, check levels by independent spectroscopy, lapse by clock transfer and geodesy, motion by trajectory measurement, phase transfer by equal-height, equal-energy, reversed-height and phase-quadrature runs. Independently check the exchange, inverse, work-level shifts, absence of unintended mixing, other outputs and path overlap. Measure both pulse phases against a separate reference. Include support forces, communication delays, dark records, recovery and detector cross-talk. Any uncalibrated degree that can carry the relative phase makes the proposed attribution inconclusive. A return at zero delay alone is insufficient. These checks require resources beyond the two stationary clocks.

Predeclare a single comparison with 128 independent scheduled attempts per protocol, randomly interleaved. Keep the time, protocol, work and apparatus diagnostics, outcome and every miss. Require an independently validated .05 absolute bound per protocol for all systematic probability shifts including missing records. Use unfavorable scores for ambiguous records to form lower and upper contrasts. A lower measured external-minus-conserving contrast above .50 rejects zero ideal contrast. An upper contrast at most .50 challenges the predicted separation. If the interval straddles .50, report inconclusive. Use the .05 allowance once on the corresponding worst-case mean including the scoring convention.

Under the null the adverse mean is at most .10. Under the two specified ideal protocols the adverse mean is at least .899938. Hoeffding for two independent averages gives a one-sided error bound $\exp(-128d^2)$ for distance d to the cutoff, below $1.29\times10^{-9}$ in either direction conditional on calibration. The [exact binomial examples](proper-test.csv) use fixed probabilities at the adverse endpoints and one example of a biased null. The uniform null bound comes from Hoeffding. Only this contrast has a decision threshold. These checks do not extend the confidence calculation for 31F and do not compare two fundamental theories.

## Independent calculations and judgment

* [Two arrangements and three store levels](proper-data.csv) are evolved by a matrix exponential for ticks 0–99. The closed phase expression is used only for comparison. Maximum complex or probability discrepancy below $10^{-14}$. The commutator column tests the **pulse** Hamiltonian, including in cases where the hold changes. The whole-register control is evaluated at tick 67. [Delay curves](proper-scan.csv) retain the sign of both quadratures.
* [Common coherent register](proper-coherent.csv) uses five local levels, one fixed exchange permutation, 401 work levels and a coherent initial state. Units for the work level spacing are $\epsilon E_*/200$. All 10,025 basis states are checked for energy balance and invertibility. The maximum overlap error is below $2.6\times10^{-14}$. A deliberately wrapped battery agrees on all central preparations yet violates conservation elsewhere by $2.005\epsilon E_*$. This failure demonstrates why checking the prepared sector alone cannot certify the entire exchange.
* [Time stepping](proper-refine.csv) in a rotated basis uses a fourth-order Runge–Kutta step matrix. Maximum discrepancies at ticks 67 and 99 fall from $8.62\times10^{-5}$ to $3.37\times10^{-7}$ to $1.32\times10^{-9}$ at 2,048, 8,192 and 32,768 steps. No grid point is a trial. Binomial sampling at 128 and 512 launches per condition uses seeds 3107001 and 3107002. The 12 individual counts pass simultaneous 99% two-tail checks. The log of the exact failure probability is stored to avoid underflow. [Replay instructions](README.md#replay).

**Comparison.** The two-history model needs one relative phase for a known pair, another rate ratio if the work level changes during the hold and a calibrated complex overlap in a real interferometer. A classical two-wave network given these phases predicts identical normalized power. A classical oscillator at fixed frequency need not change frequency with amplitude. A physical energy-to-phase law and counting model remain independent inputs. Quantum mechanics uses the same two unitaries, state and measurement without a distance minimization. The geometric picture earns a simple cancellation rule for stationary carriers. It adds no independent observable or explanation of $\hbar$, the prepared levels, the Born law or a permanent record.
