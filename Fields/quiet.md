# 26G · The price of a quiet interval

28 December 2026 UTC · [Research record](README.md) · [Prior work and frozen tests](quiet-protocol.md) · [Proof](quiet-proof.md)

A wave detector listens for a finite time. Even in vacuum, most ways of picking out an oscillator from that short stretch of wave give a chance of seeing a nonzero count. Can we make the oscillator arbitrarily quiet while keeping its frequencies low?

**No, for the one-way free field and the frequency measure defined here.** The shorter the listening time, the higher the frequencies needed to achieve a given small vacuum response. There is a second cost beyond the familiar logarithmic bound. We can calculate it, and we can give a sequence of waveforms approaching it.

![One test profile in physical time and a different family approaching the two-term cost](quiet.png)

## What is being measured?

Take the two calibrated components of one oscillator from a wave in the time interval $(-R,R)$. Adjust their relative scale and phase so each quadrature has the same vacuum variance and their symmetric covariance is zero. In those coordinates, let $r$ be the probability of finding the oscillator above its ground level in vacuum. [Note 26F](fixed.md) explains why $r$ matters even when a detector uses more elaborate decisions than simply counting.

The second reading is more unusual. Apply the mode's **raising operator** to the vacuum, normalize that excitation and ask for its mean physical angular frequency $\bar\omega$. It can be inferred from the calibrated complex input waveform and its Fourier spectrum. A lab could also characterize the excitation in a separate preparation if it can create that state. Multiplying by $\hbar$ gives its mean energy. This leaves the energy consumed by switches and electronics unspecified.

For a prescribed upper budget $r$, let $a=\log(1/r)/(2\pi)$. As $r$ goes to zero the least possible dimensionless frequency cost is

$$
\inf R\bar\omega = 2a+2.94583074\ldots\,a^{1/3}+o(a^{1/3}).
$$

This is a limiting expansion. The [finite inequality](quiet-proof.md#2-a-finite-bound-without-a-modular-domain-assumption) that can be used at any noise level is

$$
R\bar\omega\ \ge\ \frac{\log(1/r)}{\pi(1-r)} .
$$

A profile quieter than the budget still obeys this inequality. The bound can be loose, especially at ordinary laboratory probabilities. Here $r$ concerns the field mode in vacuum. A decision to leave an indicator permanently off has zero false alarms and zero sensitivity, with no implication for $r$.

## Why a cube root?

Stretch the listening interval into a line using $s=\log[(R+t)/(R-t)]$. A cycle in this coordinate takes less physical time near either end of the listening window. The center is the cheapest place to put fast oscillations. The same change of coordinate puts the vacuum response into a simple exponential form. A very quiet mode must have almost all its spectral weight above a certain frequency in the stretched coordinate.

A wave spread over many such frequencies can sit close to the center of the gate, but pays for the higher frequencies. Narrow its spectrum too much and the wave extends towards the costly endpoints. If its frequency spread is $b$, the competing terms are of order $b$ and $a/b^2$. They balance at the cube root of $a$. A half-line wave equation in a linear potential fixes the coefficient. Its solution is an Airy function, familiar from a particle bouncing above a hard floor under gravity. The mathematical boundary here comes from the vacuum noise constraint. There is no additional gravitational force.

**A useful simplification.** The argument works with ordinary Fourier transforms of a complex wave filter. Quantum mechanics supplies the interpretation as a vacuum count and a one-photon excitation. No time coordinate has been added to spacetime. The minimization is over filter designs. Nothing in the calculation says a photon chose a trajectory that minimized its travel time.

## Examples that can be checked

* For the left-hand profile, $f(t)$ before balancing is $\exp(-s^2/2-2is)$ inside the interval and zero outside. The two components are its real and imaginary parts. After balancing, $r=0.00100912$ and $R\bar\omega=5.29326$. Triple the observation time and the required mean frequency falls by a factor of three. The vacuum probability stays fixed. Direct calculations in both coordinates verify this. [Profile table](quiet-profiles.csv).
* The right-hand profiles have much smaller probabilities. The coefficient calculated by a separate discretization of the half-line equation is 2.94583045. The smoothed profiles give 2.94493 at the last scale. Starting with a nonzero value at the spectral boundary instead gives 41.74 there. Small leakage alone does not make the profile economical. [Control and convergence](quiet-edge.csv).
* With unrestricted time, a purely positive-frequency packet can have exactly zero vacuum response. A hard frequency cutoff on a nonzero strictly time-limited waveform is impossible. Treating a plot with an undetectably small tail as proof of either exact property would invalidate the comparison.

## What it would take to challenge the bound

The [initial design](quiet-gates.csv) assumed that an independent measurement could guarantee $R\bar\omega\le2$. At that cap the finite inequality requires $r\ge0.00188975$ approximately. With at least 80% independent number-detection efficiency, a thermal mode of ratio $r$ gives a click probability of at least $0.8r/(1-0.2r)$ before residual bias. Allow an absolute downward error of $10^{-4}$. Zero clicks in 2,120 independent vacuum gates would then have probability below 5%.

**Feasibility failed in the initial search.** I could not construct a balanced pair satisfying that cap. A search over up to 32 polynomial components reached about 2.16 and ran into the allowed noise ceiling. This is not a proof that the cap is impossible. It is a reason to withhold the initial design as a laboratory recommendation. [Search results](quiet-feasibility.csv).

A separate [explicit pair](quiet-alternative.csv) has $R\bar\omega=2.70307$, so an alternative cap of 2.75 is achievable in the model. The same calculation gives a much weaker test with 71,634 gates for zero clicks. The example's actual predicted vacuum probability is about 0.159, far above the bound. That makes this a poor way to see the sharp law. Both sample sizes are separate design calculations. Choose a single primary test before collecting data. Neither design has been run.

An instrument would need a verified coupling to just the selected pair, with independent calibration of the full complex gate, both high-frequency tails, the thermal reference, number-dependent efficiency, reset and recovery. Missing records count against rejection. Leakage outside the gate, saturation, dependent shots or uncontrolled filtering can explain an apparent violation. A meter that only reports output energy or a count of the whole traveling pulse does not measure this mode. Certifying the spectral tail matters because a small component at extremely high frequency can have a large first moment. Until these conditions are met, this is a mathematical bound and an engineering comparison.

## What survives

[Prior results](quiet-protocol.md) already explain why lowering vacuum noise costs at least a logarithm in frequency. The two-term result, including a lower bound for arbitrary asymmetric inputs and a matching construction for a canonical mode, is a conditional proof for review. Priority is unresolved.

This supplies a necessary resource for the family of detectors in [26F](fixed-proof.md#3-even-increasing-the-mode-count-has-a-constraint). It leaves a gap. A beautifully quiet mode could miss the photon altogether. The next test should impose both a small vacuum probability **and** useful overlap with the [specified photon](local.md). In particular the ideal 26E pulse counter was defined in a local algebra with no physical frequency budget. Its cost needs an audit.

**Simplicity and prediction.** One interval, a fixed field law and two real wave profiles suffice. Balancing removes the arbitrary quadrature scale. Only $R\bar\omega$ and $r$ enter the bound. The computation makes the geometry of a detector trade-off simpler. It has not reduced the assumptions needed to explain the action quantum, probabilities or the selection of one record. All predictions are within conventional free field theory.
