# 27U · Direction, memory, work and an attribution test

[Picture](hologram.md) · [Protocol](hologram-protocol.md) · [Derivation](hologram-proof.md) · [Code](hologram.py) · [Plot](hologram_plot.py)

## What an instrument would report

Use four synchronized one-microsecond frames of stabilized 780 nm light and a phase-controlled flat reference. One four-frame sequence is one launch. Randomly choose one of two opposite tilts, hold that pattern fixed across the sequence and collect both output images at 0°, 90°, 180° and 270°. Keep frame labels, invalid frames, detector failures and any time tags. The camera reports a spatially moving fringe whose direction identifies the tilt statistically. A separate measurement of the continuing beam or a calibrated change of mixer identifies how much mean light came from the signal. The voltage used to write and reset the decision bit belongs to a separate electrical channel. This is a proposed analogue and synthetic data, with no measurements of real equipment.

### Clock and preparation

One pulse train supplies mean $F=40$ photon equivalents before the tap. A second supply sets the reference. Assume independent coherent inputs conditional on controlled phases, a stable phase difference, uniform illumination, no dead time and photon number resolution. Use $n=16$ cells per side, with discrete orthogonal spatial modes. Column $j=0,\ldots,n-1$ has phase $b\pi j/2$, where $b=\pm1$ is the true tilt. The reference is known in phase and spatial shape. Its intensity and tap fraction are withheld from the initial reconstruction. Calibrate them independently for the later comparison. A continuous camera integrating over slanted fringes can reduce the contrast. Measure the pixel response with a known pattern or use an array of controlled modes as specified.

The four-frame model assumes flat intensity in each gate and negligible phase-step transients. The quoted wavelength converts mean optical energy to photon equivalents using conventional physics. The carrier action convention is approximate for a real pulse with a finite bandwidth. The hold starts after acquisition. The model allocates 4 microseconds to acquisition, one second to retention and 12 microseconds to relaxation during reset. Gate changes, writing and reading are ideal instantaneous controls. Neither the calculation time nor the cost of making the pulses is claimed to vanish in a real instrument.

### Read the tilt

Form the complex hologram in [the proof](hologram-proof.md#what-is-identifiable). Its expected spatial Fourier peak is at index $n/4$ or $3n/4$ modulo $n$. Reversing the phase order exchanges the peaks. This is a direction measurement. No propagation delay is deduced from a phase modulo a cycle.

At each pixel use the sign weight $\sin(\theta_k)\sin(\pi j/2)$ on the plus port and its negative on the minus port. Weights are $-1,0,1$. Decide by the sign of the weighted sum and toss a fair independent coin at zero, including all-empty launches. This is the imaginary component of the phase-stepped reading projected onto the known sine pattern. Exactly a quarter of the space-time cells have a nonzero weight. For either true direction, the counts supporting the correct and incorrect signs are independent Poisson variables of means
$$
\lambda_{\rm good,bad}=\frac{\eta}{8}\big(S\pm4\sqrt{t(1-t)}G\big)+\frac d8 .
$$
In the main balanced case $\eta=0.90,d=0.2,S=40,G=12$ gives 7.225 and 1.825. If $L$ is the difference, the standard Skellam law gives error $\Pr(L<0)+\Pr(L=0)/2=0.031494$. The tie probability is 0.025241. No reference or no signal gives error 0.5. The explicit random tie breaker is an assumption. A click-by-click assignment of photons to arms is never used.

## Holding and resetting a mark

Represent the one-bit memory by two degenerate states. At the write gate use a reversible controlled flip $m\mapsto m\oplus b_{\rm read}$, coding minus as zero and plus as one. It leaves the input available to the controller. An imperfect previous reset therefore flips the written answer. A symmetric continuous-time chain with switching rate $k=0.001$ per second in each direction corrupts the bit over time $H$ with probability $f=(1-e^{-2kH})/2$. A finite hold is all this model promises.

To reset, raise the energy of state one by $g k_B T_b$ with $g=8,T_b=300$ K. Let the probability of state one relax toward $\pi_1=1/(1+e^g)$ with total rate $\gamma=10^6$ per second for time $\tau=12$ microseconds. The upward and downward rates $\gamma\pi_1,\gamma(1-\pi_1)$ satisfy detailed balance. Lower the energy to its original value. A fair independent tilt and symmetric decision errors make the decision fair, so the unconditional fraction held in state one is $1/2$ regardless of the previous reset. Subsequent cycles have
$$
\epsilon_{\rm reset}=\pi_1+(1/2-\pi_1)e^{-\gamma\tau},\qquad
\Pr(\mathrm{error\ at\ readback})=
\frac{1-(1-2e_{\rm opt})(1-2f)(1-2\epsilon_{\rm reset})}{2}.
$$
The first simulated bit begins blank. Here $e_{\rm opt}$ is the optical direction error. The retained probability of a wrong bit in steady operation is **0.032746**. The simulated 20,000 cycles had 649 wrong held bits, 23 odd-parity storage flips and six failed resets. These are one time series, separate from the independent optical contrast trials.

With work positive into memory and heat positive to the bath, the two quenches cost $W=g k_B T_b(m_{\rm held}-m_{\rm after})$. Each jump from 1 to 0 while raised sends $g k_B T_b$ to the bath and its reverse takes that energy back. The sum telescopes to $Q_{\rm bath}=W$, since the memory starts and ends with both energies zero. The script counts the actual jumps and checks the equality per cycle. Average reset work is $3.99729\, k_B T_b\approx1.66\times10^{-20}$ J. In the simulation two cycles returned work, 10,031 required work and the rest had zero net work. This finite-rate protocol is not a minimum work theorem.

For comparison, the signal debit is $1.02\times10^{-18}$ or $9.17\times10^{-18}$ J and the reference debit is the other one. The camera receives mean $1.02\times10^{-17}$ J before inefficiency in either case. Accounting for the outgoing beam gives $FE_*+BE_*=(F-A)E_*+SE_*$. The electrical supply closes the memory cycle separately. Signal generation, reference generation, stabilization, controller, random coin, readout, raw image memory, bias and disposal of the other data remain external resources. Their work cannot be inferred from the stored bit. No whole-laboratory minimum energy is reported.

## Predeclared comparison with different input shares

For each acquisition define $Z=\operatorname{sign}(N_+-N_-)$, summing all counts at each port. A tie scores zero. For $t=0.6$, the weak tap has port means $(15.22,20.98)$, and the strong tap has them reversed. Common efficiency and symmetric dark counts are included. Both ports usually fire. For independent Poisson totals with means $u,v$, the empty, exactly-one-occupied-port and both-occupied probabilities are $e^{-u-v}$, $e^{-u}+e^{-v}-2e^{-u-v}$ and $(1-e^{-u})(1-e^{-v})$. The coincidence window is the entire four-frame acquisition. This is a coherent-state experiment with many photons allowed. It is not a single-photon anticorrelation proposal.

| Mixer fraction $t$ | Predicted difference of mean signs, strong minus weak | Simulated difference at 20,000 each |
|---:|---:|---:|
| 0.50 | 0 | −0.00490 |
| 0.60 | +1.32291 | +1.31195 |
| 0.40 | −1.32291 | −1.31995 |

Only 0.60 is confirmatory. For $n$ independent launches per preparation reject equality of the two ideal means in the specified direction when
$$
\widehat\Delta >0.06+2\sqrt{\log(100)/n}.
$$
The range of each score is two. Independent-sample Hoeffding gives a one-sided false positive probability at most 1% with 0.03 adverse bias per preparation. Allowing the same bias in the alternative leaves gap $1.3229079-0.12$. The sufficient count per preparation for 95% power is the ceiling of $4(\sqrt{\log100}+\sqrt{\log20})^2/(1.3229079-0.12)^2$, or 42. The planned threshold is 0.090349. The null here is **equal scores after the calibrated imbalance**. Failing to reject at sufficient precision challenges the specific preparation and meter prediction. Agreement at balance alone is not a test proving exact equality.

Independently shutter each arm on interleaved calibrations to bound actual power, map splitter ratios and phase steps with bright standards, swap camera channels to measure efficiency imbalance and use dark gates to map background, saturation and recovery. Allocate 0.01 bias per preparation for power and splitter errors, 0.01 for camera imbalance and phase instability, and 0.01 for missed or corrupted records. Bound the combined shift in expected score under nuisance ranges before use. Assign missing launches zero and store a flag. Replacing an arbitrary score by zero costs at most the missing fraction, while arbitrary sign corruption can cost twice its frequency. Include uncertainty in those bounds in the confidence budget. Independent Poisson outputs, fixed overlap and absence of jitter are explicit hypotheses. No recovery time, switching glitches or additional dropouts occur in the simulation. The background is an added count process. A different temporal envelope or a record that contains independent source metadata changes the comparison.

## Verification

* [Field grids](hologram-grid.csv) propagate two complex polarization vectors through the mixer before squaring. The separate [analytic means](hologram-model.csv) agree within $10^{-10}$ at 8, 16 and 32 cells per side. The period remains four cells by design. This checks the discrete model at different array sizes, not convergence of a continuum wave equation.
* [Direct frames](hologram-direct.csv) independently sample every spatial cell for 4,096 launches per direction and size. All six Fourier peaks are correct. The 16 by 16 half-tie error estimates are 0.02930 and 0.03271. The [main trials](hologram-trials.csv) group independent cell means by port and sign weight before Poisson sampling. Half-size subsets are nested. [Direct sums](hologram-checks.csv) compare two truncated Poisson sums with the Skellam law at 24, 48, 96 and 144. The 24 cutoff can miss appreciable mass. The 96 and 144 sign checks pass $10^{-10}$. [Precision calculation](hologram-power.csv).
* [Controls](hologram-controls.csv) include an unchanged reference, a blocked beam, mode mismatch, efficiency and background. [Flat reference](hologram-flat.csv) shows the intensity variation exception. With object intensities 1 and 1.1 and true reference 4, changing the second region's overlap from 0.800 to 0.799 makes the constant-overlap estimate 3.97174. At intensities 1 and 1.001 it gives an impossible 5.66625, larger than the first total.
* [Memory grid](hologram-memory.csv) compares analytical probabilities with two matrix exponentials at $10^{-12}$ tolerance. The [cycle simulation](hologram-cycle.csv) uses Poisson activation times with Gibbs draws, explicitly computes jump heats and carries the last bit through to the next acquisition. Reset work is calculated from the quenches independently.

Use [the recorded versions](README.md#reproduction). Seeds 272100, 272101 and 272102.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B WaveHistory/hologram.py
python3 -B WaveHistory/hologram_plot.py
~~~
