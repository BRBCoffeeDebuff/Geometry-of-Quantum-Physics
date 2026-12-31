# 21 · Does one trip around a circle pay for one photon?

[Study index](README.md) · [Sources and pre-computation decisions](action-protocol.md) · [Checks](action.py)

Imagine two hands turning on two clock faces. They can both finish one turn while one spring stores twice the energy of the other. Counting turns tells us how often the hand has gone around. We still need a rule relating the motion to the spring.

The same difficulty appears for light. Compact phase can organize integer labels. It does not by itself fix the action in a single detector event. Even after we **supply** a photon ladder, two ways of sharing energy can have the same mean and differ dramatically on individual pulses.

Send two photons into one input of a balanced splitter. On some trials count the photons in the two arms. On others, preserve the light and undo the split, then watch the output that should be dark. Both of these proposed arm distributions average one photon per arm.

| Arm occupations | Ordinary coherent split | Put both in one arm |
|---|---:|---:|
| Two left | 1/4 | 1/2 |
| One each | 1/2 | 0 |
| Two right | 1/4 | 1/2 |
| Lowest possible dark click rate at 80% efficiency | **0** | **48%** |

Even choosing the most favorable relative phase cannot hide the missing middle outcome. An incoherent mixture of the two endpoints does worse, giving 64%. The bound concerns the state **before** any arm detector absorbs the light. The two readouts require separate repetitions of an identical preparation. A proposal that chooses a single record only when a detector is inserted can still let both waves propagate until then.

## Which assumption buys which result?

### Classical phase and a continuous action

On $T^*S^1$ take the angle $\theta$ modulo $2\pi$, conjugate action $I$, symplectic form $d\theta\wedge dI$ and $H=\omega I$ with $\iota_{X_H}\Omega=dH$. Then $\dot\theta=\omega$ and $\dot I=0$ for any positive $I$. The circulation $\oint I\,d\theta=2\pi I$ takes all positive real values. The lower half of the cotangent cylinder can be excluded without creating a lattice.

In the [returning wave model](../ActionTransfer/README.md) a phase winding $k$ fixes a phase-averaged transfer $kN$ in a suitable orientation. Even exact phase linearity leaves $N$ free. Scaling the wave by two multiplies $N$ and all the [routing deposits](../PhaseRouting/README.md) by four. More generally a continuous nonzero transfer on a connected scale interval cannot lie in a fixed discrete lattice and vary with scale. A unit of winding cannot remove this premise.

### Topological flux with a normalized coupling

On a sphere take $\Omega=s\sin\theta\,d\theta\wedge d\phi$ with $s>0$ in action units. Rotation about the vertical axis has Hamiltonian $J=s\cos\theta$ for the convention above. $J$ ranges continuously from $-s$ to $s$. A prequantum line bundle with curvature $-i\Omega/a$ requires

$$
\frac{1}{2\pi a}\int_{S^2}\Omega=\frac{2s}{a}=k\in\mathbb Z .
$$

This is [Wernli, Theorem 16](https://arxiv.org/pdf/2306.00178#page=33). The conversion $a$ already has units of action. The condition quantizes the total symplectic area in those units. At any allowed area the classical height remains continuous. An actual representation, a choice of quantum states and a readout still have to be specified. Multiplying $(s,a)$ together by any positive constant preserves the integer. Conversely if a measured area is fixed, every allowed positive $k$ gives a candidate $a=2s/k$. A primitive sector is an extra physical input.

### A frequency and a quantum ladder

Suppose a system has a continuous unitary phase evolution $U(\theta)=\exp(-i\theta G)$, with self-adjoint dimensionless generator $G$. If $U(2\pi)=e^{-2\pi i\beta}I$, the spectral theorem confines the spectrum to $\beta+\mathbb Z$. Indeed the integral of $|e^{-2\pi ix}-e^{-2\pi i\beta}|^2$ against each vector's spectral measure vanishes. Missing integers are permitted. Even a faithful circle action can have weights $0,2,5$ and no adjacent pair.

Identifying the measured energy with $H=a\omega G+\text{constant}$ and taking $\theta=\omega t$ imports a universal conversion $a$ between generator and energy. For the conventional photon $a=\hbar$. This gives possible differences in multiples of $a\omega$. The fundamental transition needs a pair of adjacent occupied and accessible levels and a coupling connecting them. Even an unrestricted ladder with coupling proportional to $b^2$ can select only two-step absorption. A unilateral lowering shift on nonnegative levels annihilates the vacuum and cannot be a unitary translation. A bilateral shift on all integers would remove the ground state of a linear positive-frequency energy law.

One can also see the missing premise in a detector. In the one-excitation subspace spanned by $|1,g\rangle, |0,e\rangle$, a resonant exchange interaction $H_{\rm int}=a\gamma\sigma_x$ gives excitation probability $\sin^2(\gamma t)$ by unitary evolution. A measurement of the detector energy reports 0 or $a\omega$ above ground, with mean $a\omega\sin^2(\gamma t)$. Here $\gamma$ is a calibrated rate. The discrete detector levels and spectral readout have done the work. A continuously measured classical oscillator with the same transfer fraction has no such event law. This microscopic example is reversible and supplies no persistent record.

**Universality audit.** [LocalPhase §4](../LocalPhase/README.md) gives conditions for connected fundamental exchanges to share a scale. A resonant exchange of one identical-frequency excitation between systems with per-unit actions $a_1,a_2$ and no other energy source enforces $a_1\omega=a_2\omega$. A harmonic or an unobserved reservoir changes this inference. Agreement across connected devices would identify a common scale given one calibration. No calculation here obtains its absolute value, guarantees single-step couplings or derives the spectral postulate.

## What one calibration predicts in conventional physics

Define $E_* = a\,2\pi(200\ {\rm THz})$ by an independent calibration. Use identical calibrated number-conserving splitters for narrowband modes at 200 and 400 THz, vacuum in the second input and ground-referenced calorimeters. For $n$ photons entering and $k$ absorbed in arm 2, the remaining and deposited energies are $(n-k,k)E_*$ or $(n-k,k)2E_*$ respectively. The two total to the input in every ideal record. This ratio prediction assumes a common $a$. In SI the numerical value of Planck's constant is fixed by unit definitions. The physical test is consistency of the energy and frequency relations across independent devices.

For conventional passive mixing the arm-2 count distribution is $b_k=\binom nk(1-p)^{n-k}p^k$. It follows by expanding $(\sqrt{1-p}\,a_1^\dagger+\sqrt p\,a_2^\dagger)^n/\sqrt{n!}$ on vacuum. The symbols $a_j^\dagger$ are mode creation operators, independent of the conversion constant $a$. For vacuum there is zero excitation above ground. A single photon gives one output and zero coincidence. Coherent light with mean $\mu$ has Poisson total number, giving independent Poisson outputs with means $(1-p)\mu,p\mu$. These are assumptions of the quantum benchmark.

**Control with the same means.** In each $n>0$ subspace there is a number-conserving rotation mapping $|n,0\rangle$ to $\sqrt{1-p}|n,0\rangle+\sqrt p|0,n\rangle$ while acting trivially on intermediate occupations. Extend by a two-dimensional rotation and fix the vacuum. This unitary commutes with total number and has the same one-photon response. It is nonlinear in the optical mode operators for general $n$. At fixed $n$ the arm-2 variance is $n^2p(1-p)$ versus $np(1-p)$ for passive mixing. At $p=1/2,\mu=.2$ the usual coincident probability is $(1-e^{-.1})^2\simeq.009056$. The endpoint rule gives zero. The ordinary probability of neither output is $e^{-.2}\simeq.818731$ in both. A classical input with fixed energy .2 times the local spacing yields continuous deposits of .1 times the spacing per arm with ideal linear meters. It requires an extra rule to predict discrete clicks.

[Energy records](energy.csv) include both frequencies, $p=.5,.23$, vacuum, one photon and coherent total counts through 10. Omitted coherent mass is $4.28\times10^{-16}$ or less, without renormalization. These are predictions for ideal calorimetry. No energy spectrum was measured.

## Technical appendix · A sharp lower bound on light in the dark port

**Domain.** Work inside the standard symmetric $n$-boson space of two indistinguishable modes of the same frequency. Fix $n$ before the measurement choice. Allow an arbitrary mixed state $\rho$ including entanglement with unobserved degrees of freedom traced out, provided the two-mode sector description is valid. The accessible input is the diagonal $r_k=\langle n-k,k|\rho|n-k,k\rangle$ in the arm basis obtained on separate trials. No passive input splitter is assumed. Use a calibrated passive inverse analyzer with real bright direction $u=(\sqrt{1-p},\sqrt p)$ after rephasing the arms. The orthogonal direction is the dark output. Use a threshold counter with efficiency $0\le\xi\le1$ and independent losses. First set its dark noise to zero.

Let $v_k=\sqrt{r_k}$ and let $M_\xi$ denote the restriction, in the normalized symmetric occupation basis, of

$$
\left[(1-\xi)I+\xi uu^\dagger\right]^{\otimes n}.
$$

**Claim.** The exact smallest dark click probability at that diagonal is

$$
D_{\min}(\xi,r)=1-v^\top M_\xi v .
$$

A single phase-aligned pure state with coefficients $v_k$ attains the minimum simultaneously at every efficiency.

**Proof.** The one-particle no-click operator has eigenvalue 1 along $u$ and $1-\xi$ on the dark direction. Its tensor power weights $j$ dark excitations by $(1-\xi)^j$, exactly the [on/off measurement law](action-protocol.md). Every entry of the single-particle matrix is nonnegative in the chosen arm phases. Tensoring and compression to uniform positive sums of strings of a fixed Hamming weight preserve entrywise nonnegativity. Positivity of each two-by-two principal minor of $\rho$ gives $|\rho_{jk}|\le\sqrt{r_jr_k}$. Consequently

$$
\Pr(\text{no click})=\operatorname{Tr}(\rho M_\xi)\le\sum_{jk}(M_\xi)_{jk}\sqrt{r_jr_k}=v^\top M_\xi v.
$$

The proposed pure state saturates every inequality. This is an application of standard matrix positivity. Independent background click probability $d$ changes the bound to $d+(1-d)D_{\min}$. Detector dead time and correlated mode loss require separate treatment.

**Limits and what the data can prove.**

* At $\xi=1$ only the all-bright vector survives with coefficients $\sqrt{b_k}$. Thus $D_{\min}=1-(\sum\sqrt{r_k b_k})^2$. For positive efficiency the kernel of the click operator in the fixed sector is the same single ray. A perfectly dark output forces the binomial diagonal, the known [perfect polarization case](action-protocol.md). It cannot certify a phase relation *between* sectors. Multiplying each sector by its own phase is invisible to these measurements.
* Every non-bright component clicks with probability at least $\xi$. Therefore $D\ge\xi[1-(\sum\sqrt{r_k b_k})^2]\ge\xi\,\operatorname{TV}(r,b)^2$. The second inequality follows by applying Cauchy–Schwarz to $|\sqrt r-\sqrt b|(\sqrt r+\sqrt b)$ and summing. For number mixtures, measurements commute with total number. Weight each bound by its sector probability. A small pooled rate gives weak evidence about sectors of tiny weight.
* At $p=0$ or 1 the dark count tests the other physical arm directly, with no phase sensitivity. At $\xi=0$ or in vacuum there is no signal click. At $n=1$ the endpoint and ordinary distributions coincide.
* For $n=2$ and $p=1/2$ the aligned endpoint state becomes equal amplitudes of two bright and two dark photons. Thus $D_{\min}=[1-(1-\xi)^2]/2$. The diagonal alone cannot predict the actual rate. At $\xi=.8$ the ordinary binomial diagonal allows zero, .56 after full arm dephasing, and .96 after reversing the phase. A complete loss of phase in the endpoint state yields .64.
* The same math does not apply to a literal packet whose hidden path is unknown but whose later response ignores ordinary bosonic recombination. It constrains a proposed two-mode quantum state or readout, with no proof that a particle occupied a particular arm.

### Checks and possible rejection

[Code](action.py) · [2,520 state and apparatus combinations](dark.csv) · [Inputs frozen in advance](action-protocol.md)

The independent optical computation exponentiates the skew generator $a_2^\dagger a_1-a_1^\dagger a_2$ at angle $\arcsin\sqrt p$, reverses it and applies the no-count weights to the resulting diagonal. The tensor calculation uses bit strings and direct compression. The grid includes the analytic boundaries as extra checks. Maximum matrix discrepancy was below $1.01\times10^{-13}$ and click discrepancy below $6.3\times10^{-14}$. No violation exceeded $10^{-11}$ across the 2,520 cases. All 240 aligned checks attained the bound. Simulation variations are consistency checks. They are not independent physical trials.

**Instrument.** Prepare two indistinguishable heralded photons in one input. Freeze the phase convention and balanced analyzer by independent coherent transfer calibration. Randomly choose direct energy-resolving arm counters or the inverse mixer followed by the dark counter after preparation. Verify the total-number distribution separately, including vacuum, higher components and out-of-band modes. Keep all gates, readiness flags, doubles and no-clicks. Use pulsed references to bound mode mismatch and losses before the mixer. Test background and afterpulsing with blocked inputs. Use a common fixed gate and pulse spacing exceeding recovery plus gate time. A no-count caused by an unready detector is particularly dangerous for a lower-tail test. Include it in the calibrated efficiency floor or mark that gate a possible click. A resolved arm histogram needs an independently characterized response matrix. Absorption in one sensor can prevent testing the other basis on the same trial.

**One confirmatory comparison.** Test a state supported on the two endpoints in a calibrated two-photon sector. At balance the same lower bound applies even for unequal endpoint probabilities, since the symmetric positive two-by-two no-click block has its largest eigenvalue on the equal superposition. Suppose at least .95 of launches satisfy the sector and apparatus conditions, $\xi\ge.75$ there, and departures from ideal analyzer and readout reduce the unconditional click probability by at most .02. These are required calibration guarantees. The null click rate is at least $.95(.75-.75^2/2)-.02=.4253125$. For 200 independent inverse-analyzer trials reject at **63 or fewer** possible clicks using a one-sided 99% Hoeffding upper limit. At an actual probability .10 the chance of exceeding that cutoff is at most $\exp[-400(.32-.10)^2]<4\times10^{-9}$. Include calibration failure probability separately. Keep other comparisons exploratory. This design is conditional on those tight guarantees. Direct number measurements would already test the missing middle if available.

**Decision.** The geometric picture of an occupied line in the two-mode plane simplifies the binomial calculation and supplies a stringent wrong-model control. It imports the symmetric tensor space, a conserved integer, the energy conversion, and photodetection. It cannot explain why the action is quantized in the first place. Next examine why a detector would leave a stable, exclusive record and which assumptions supply the randomness and thermodynamic cost.
