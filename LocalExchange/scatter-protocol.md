# 63G · Can a passing wave distinguish the gaps and return the mark with no timed control at the contact?

31 December 2026 UTC · [Source 3c106a24](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3c106a248c0f3ea8ea8569de70f786ff853dff47) · [Plan](../RESEARCH_PLAN.md)

## Screen

Compare [63F](shelf.md) with a stationary, lossless one-port resonance. In the incoming and outgoing wave the bit is up. During temporary capture it is down. The incoming envelope and final temporal-mode analyzer can be designed but are fixed for both alternatives. The same single excitation is present in each preparation. Ask for a finite interval with exact return to the bit-up sector, full distinguishability in the outgoing field, and identical direct time histograms. Check bare gap accounting, contrast in a single fixed temporal projection, peak and integrated absence, and the need for an incident probe or clock.

* [44W's optical sources](../OpticalStates/lineclock-protocol.md) credit the lossless single pole, storage and delay. [Motzoi et al., §3 Eq. 4](https://arxiv.org/pdf/1809.04116#page=3) describe the derivative input for multiple transfer functions. [Dispersive Qubit Readout with Intrinsic Resonator Reset, Eqs. 1–5 and multistate extension](https://arxiv.org/pdf/2406.04891#page=2), [PRX Quantum](https://doi.org/10.1103/z5x1-2mr9), experimentally uses inverse shaping. Treat exact algebraic cancellation for **both** detunings as prior. Use a reflected field including the direct wave.
* [Single-photon limit of dispersive readout, §V Eq. 50](https://arxiv.org/pdf/1911.06729#page=7), [PRA 101](https://doi.org/10.1103/PhysRevA.101.042306), concerns contrast with a particular photodetector. [Microwave photon detection, Fig. 1](https://arxiv.org/pdf/1711.11569), [PRX 8](https://doi.org/10.1103/PhysRevX.8.021003), uses a conditional reflection phase and a Ramsey preparation. [Optics Express 24, 5487–5501, abstract](https://pubmed.ncbi.nlm.nih.gov/29092372/) treats low-Q single-photon detection of qubit states. Our binary parameter is the cost of the same given mark. We compare both complete temporal modes after capture has ended and count the transient time with the mark absent. Selected searches and citation tracing only. No priority claim.

## Prospective test

Use angular-frequency separation one, with a stationary pole at either detuning $+0.5,-0.5$ from the common carrier. Engineer both resets using a trial function proportional to a squared sine supported on the pulse duration. Tune the duration and linewidth only by analytic overlap conditions. Demand unit input norm, zero final storage, orthogonal outgoing modes and matching time histograms. Compare direct differential evolution and a distinct causal stepper with grid refinement. Test wrong linewidth, a shifted carrier, internal loss, a different smooth envelope and failure of a square drive at the same time. Give errors and controls at tolerance $10^{-8}$ on ideal identities after refinement. No random dynamics. Track field normalization and tails without discarding anything.

Apply a calibrated projection on the low-gap outgoing template. Use the nominal final time and two gap settings. Measure final absence, projected output and a preselected equal-time-bin probability on 10,000 independent launches per rate. Systematic budget 0.005 per rate with total sampling risk 0.001. Discuss the analogous classical measurement and any hardware still assumed.

## Search log

~~~text
site:arxiv.org single photon nondemolition dispersive cavity reading superconducting qubit state dependent phases wavepacket single photon orthogonal outgoing states
site:arxiv.org perfect single-shot readout dispersive qubit single photon wave packet optimal pulse orthogonal response phase cavity reset
site:arxiv.org optimum microwave pulse dispersive readout ringdown rapid reset qubit dark resonator analytic pulse shaping derivative short readout
site:arxiv.org distinguishing scattering matrices single photon discrimination spectra orthogonal phase two cavities single reflection off resonant quantum gates 2026
site:arxiv.org single photon phase shift reflection two detunings qubit resonator Wigner delay lossless cavity measurement state distinguishability spectral width
site:arxiv.org qubit readout single propagating photon pulse duration phase shift cavities discrimination two shifts output mode optimization QND
site:arxiv.org "single photon" perfect discrimination dispersive readout "overlap" qubit cavity transient photon pulse finite duration
site:arxiv.org phase unitary quantum discrimination "convex hull" spectral amplitudes photon frequency reflection phase gates single sided cavity
site:arxiv.org exact pulse shaping "dispersive" cavity reset derivative removal analytic Gambetta Motzoi shorter photons temporal modes
site:arxiv.org "intrinsic resonator reset" linear inverse engineering orthogonal qubit state readout resonator fast pulses 2026
site:arxiv.org exact time domain pulse analytic pulse design readout resonator reset arbitrary number qubit states pulse shaping pole cancellation time derivatives
site:arxiv.org energy constrained unitary discrimination single photon cavity perfect reflection scattering one photon vacuum two modes phase broadband pulse
site:arxiv.org cavity readout quantum optimal single photon temporal mode distortion shape arbitrary phase kernel perfect quantum channels continuous time reset
site:arxiv.org stationary frequency dependent discrimination unitary discrimination single photon phase bandwidth optical switch minimum orthogonal convex hull
site:arxiv.org "dispersive readout" "orthogonal" coherent state scattering microwave photons minimum number probe single photon pulse shape 2026
"Simple, smooth and fast pulses" Motzoi dispersive derivative 2018 published DOI optimized pulse orthogonal output design
"Dispersive Qubit Readout with Intrinsic Resonator Reset" orthogonal waveforms photon readout perfect discrimination analytic minimum time pulse envelope 2026
single photon dispersive qubit readout orthogonal wavepackets discrimination single sided cavity orthogonal modes optimal pulse single-photon phase shift temporal modes
~~~
