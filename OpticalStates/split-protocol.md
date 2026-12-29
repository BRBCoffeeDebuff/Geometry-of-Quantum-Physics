# 37K · What does one balanced split tell us about an energy meter?

29 December 2026 UTC · [Source 1a5faa6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1a5faa65107977b14900083dd90785525f260276) · [Previous counterexample](forms.md)

## Small claim

Take one oscillator in the calibrated optical representation. Compare an energy reading on a coherent wave with the sum of readings from two independent identical copies after a balanced split against blank. Can equality of the **mean of one bounded exponential score**, at all ordinary wave settings, replace the phase symmetry or variance condition of 37J for a sharp nonnegative observable? What is left for a general meter if all exponential scores agree? Do two meters or different colors share the step? Try direction dependence, stochastic gain, hidden internal modes, losses and incomplete calibration.

## Originality screen

* Closest mathematical overlap is [Eisert et al., Eq. 10, Proposition 2 and Appendix B](https://arxiv.org/pdf/quant-ph/0307106#page=4). The inverse of a split against vacuum compresses a tensor product to the same fixed point problem. They classify two-mode normalizable states after Gaussian processing and vacuum selection. Our input to the compression is a bounded **measurement effect**, which need not have finite trace, and has vacuum probability one. [Campbell and Eisert, Eqs. 11–13](https://arxiv.org/pdf/1107.1406#page=3) already use powers of a rescaled function and its expansion at zero. [36H](clock-proof.md) applies the mixer equation to a different binary comparison and adds time symmetries. The scaling technique and Gaussian fixed point are prior.
* [Sperling et al., Eq. 9 and discussion on p. 5](https://arxiv.org/pdf/1701.07642#page=5) give the multinomial law for arbitrary matched detectors on multiplexed coherent light. [Recursive quantum detector tomography, Eqs. 2–5](https://arxiv.org/pdf/1207.3501#page=3) uses the diagonal coherent response to reconstruct detector matrix elements, including off-diagonal ones. [Nonlinear photodetection, Eq. 1 and surrounding text](https://arxiv.org/pdf/1108.3815#page=2) contrasts independent responses with nonlinear ones.
* [Photomultiplier model, Eqs. 3–5](https://arxiv.org/pdf/0705.3225#page=4) gives the conventional compound Poisson charge law, with a separate noise term. [33V](../ActionScale/spectrum-proof.md) gives a compound Poisson law from spectral evolution. Here ask for a converse from one splitter and the measurement representation. The physical claim depends on whether sharpness applies on the tested input space. A comparison of one input family with the entire input domain requires proof.
* Search covered coherent probes, earlier and later multiplexing work, detector calibration, single-electron response, fixed points and quantum central limits. Preprint locations above. Some results including the photomultiplier equation were checked through indexed extracts. I did not identify a proof of priority. Treat this as an application or specialization of known tools.

## Set comparison before computing

1. One input mode of coherent amplitude $z$. Vacuum gives zero. With energies above blank in external units, compare $e^{-Y}$ directly with $e^{-(Y_1+Y_2)}$ after splitting at half power. Same electronics, independent devices and fixed phase controls. Use all complex $z$ in the claim. Test the usual unit step, [37J's enlarged form](forms-proof.md), independent zero-or-double marks, exponentially distributed marks of unit mean, even rounding, threshold saturation and a tilted measurement basis. Try a classical directional gain model preserving mean, a frayed assumption about independent outputs and a pure hidden mode. Keep the frequency to joule calibration distinct.
2. Sole primary contrast predicts the direct minus split score difference for the usual oscillator versus the extended sharp form at real $z=1$ and unit exponential rate. Use the midpoint with .001 combined adverse bias, .01 one-sided risk and equal numbers of independent launches per arm. Report infeasibility if the allowance exceeds half the separation. Other intensities, phases or rates are diagnostic only. Include $z=i,-1$ and rate 2 as checks. Separate a measurement test from an assumption that the true energies are those of a time generator.
3. Compare coherent power series with explicit splitting in the number basis and exponential products, closed transforms and an independent variational calculation of the 37J observable. Use $10^{-9}$ for finite identities after input refinement, compare increasing form subspaces through 256, and give a rigorous error bound or clearly mark an extrapolation. A missing gate must remain in the sample. Distinguish exact operator conclusions from finite experimental inference.

## Search ledger

~~~text
n9212  optical detector model characterize photon counting from invariance of total counting distribution under balanced beam splitter coherent states independent measurements compound Poisson response photon number resolving
n9213  quantum optics photodetection POVM beam splitter tree self similarity invariance gain compound Poisson coherent states independent contributions photon response cross talk
n9214  single input beam splitter mixing with vacuum output energy distribution coherent states compound Poisson additivity sharp observable effect reconstruction phase insensitive POVM
n9215  joint invariants of beam-splitter products independent output quantum Darmois Skitovich Gaussian characterization balanced splitter operator vacuum photon counting
n9216  detector response characterization single photon statistics diagonal POVM noise photon number statistics coherent probe weak signal compound Poisson convolution
n9217  site:arxiv.org photon counting beam splitter multiplexed identical detectors POVM coherent states arbitrary detectors binomial statistics positive operator valued measures Sperling Vogel Agarwal
n9218  site:arxiv.org 'compound Poisson' coherent light photodetection probability distribution amplification contributions energy photon signal detector response characteristic function
n9219  site:arxiv.org photon detector independent response per photon convolution POVM single photon detector tomography cross-talk coherent probes diagonal
n9220  site:arxiv.org 'beam splitter' Gaussian states 'product' Darmois Skitovich theorem exact approximate independence identical beam splitter quantum optics
n9221  site:arxiv.org beam splitter invariance of quantum observables total photon number symmetry fock states conserving additive observable generation phase
n9222  site:arxiv.org coherent states POVM quantum detector tomography 'off-diagonal' phase sensitive detector tomography Husimi Q function reconstruction matrix elements Zhang Lundeen
n9223  site:arxiv.org compound poisson distribution energy photomultiplier tubes single photoelectron response charge spectrum generating function independent pulses Bellamy
n9224  site:arxiv.org 'quantum' central limit theorem bosonic 'fixed point' Gaussian mixing operation beam splitters product independent identical states Gaussification unnormalised operators vacuum
n9225  site:arxiv.org optical detector characterization independently each photon response 'convolution' identical photon response photomultiplier compound poisson
n9226  site:arxiv.org photon count poisson derivation multiple weak beams identical detectors subdivision superposition principle detector response no-click probability attenuation
n9227  coherent response compound Poisson 'photodetection' quantum POVM invariant under splitting and summing identical detectors probability generating function sharp photon number measurement
n9228  "photomultiplier" "compound Poisson" single photoelectron charge distribution Fourier transform detector model arxiv calibration single electron response
n9229  site:arxiv.org 'multiplexing' 'arbitrary detectors' identical beam splitter Sperling multinomial probabilities generalized click count 2020 2023
n9230  site:arxiv.org 'Gaussification' general operator iterative measurement vacuum beamsplitter Gaussian fixed point recurrence Eisert Browne Theorem matrix elements
n9231  site:arxiv.org general Gaussification protocol trace class operators recurrence matrices vacuum convergence characteristic function associated noncommutative central limit convolution
~~~

## Audit after derivation

On the next cross-frequency review I found the closer internal overlap in [26M §1](../Fields/energy-proof.md#1-what-does-a-passive-splitter-conserve). That note already proves the compound Poisson conclusion for a stationary one-frequency meter. Its [literature log](../Fields/energy-protocol.md) also locates Smirnov Eqs. 4–5. The difference here is deriving diagonality of a bounded score without assuming stationarity. The sharp case then follows by spectral inversion at one rate. The frozen design remains in the linked protocol commit.
