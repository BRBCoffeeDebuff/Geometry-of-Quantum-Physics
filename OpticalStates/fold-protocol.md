# 38R · What does a single turn cost on a real ring?

29 December 2026 UTC · [Source d217651](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d2176512db88eccf02809ca1f083fa45e991725c) · [Bounded phase comparison](spacing-proof.md)

## Scope

Realize the one-turn response on a pointer with a physical angle $\theta$, initially constant wavefunction, using a scalar phase imprint $e^{i t n f(\theta)}$, progress $0\le t\le1$, integer input $n$. The bare kinetic observable is always defined although free rotation is actively suspended in this model. Require zero false blanks at every positive integer. Check finite mean kinetic energy through the imprint, mean signed momentum, individual momentum probabilities, smooth realizability and the price of almost always delivering the target momentum $+n$. Distinguish the cost of motion, work of controls, optical energy and the assumed readout. Compare the endpoint shift alone to the whole path. A live rotor with unsuspended motion needs a separate calculation.

## Existing results

* [Götte et al., J. Mod. Opt.](https://doi.org/10.1080/09500340601156827), [Eqs. 11–13 and discussion on p. 6](https://arxiv.org/pdf/quant-ph/0611169#page=6), already give the fractional ramp distribution, its symmetric sum and divergent variance. Check when even an ordinary mean exists. [Johnson et al., Opt. Lett.](https://doi.org/10.1364/OL.35.000745), [Eq. 1](https://arxiv.org/pdf/0909.1834#page=1), explain sawtooth frequency shifting and finite bandwidth. A time modulator is a useful Fourier analogue.
* **The asymmetric triangular imprint is prior work.** [Chen and Wu, Chinese Physics B](https://doi.org/10.1088/1674-1056/add67b), [Fig. 1 and Eqs. 3–9](https://arxiv.org/pdf/2510.18375#page=2), study a bosonic ring with a slow ramp and a rapid return. They calculate how a changing density can produce torque with the kinetic term active. Do not extend an impulse result to their dynamics. [Notes 10](../ActionTransfer/README.md) and [11](../PhaseLinearity/README.md) distinguish individual from mean transfers in classical cycles. [38Q](spacing.md) needs uniformity modulo one turn to distinguish zero from every occupied integer by a static pointer.
* [Sutcliffe, Nonlinearity](https://doi.org/10.1088/0951-7715/8/3/007), [Eqs. 2.1–2.5](https://arxiv.org/pdf/hep-th/9409181#page=3), gives the winding bound on the sine-Gordon energy and the finite-period solution. Credit the lower-bound technique and its kink limit to this literature. Equimeasurable Dirichlet minimization is a classical rearrangement problem. Seek only the additional requirement of a uniform phase distribution together with the efficiency of directed transfer and a check at intermediate times.
* Screened orbital angular momentum, optical diffraction, ring imprinting, frequency translation, gradient costs, phase slips and kink inequalities. Followed the fractional-phase and ring problems from earlier work to newer applications. Accessible manuscripts and indexed abstracts only. No priority claim.

## Fixed checks

1. Start with the sawtooth ramp, triangle, and a skewed return of fractional length $\delta=0.1$ at $n=1$. Check progress $t=1/2$ and $t=1$ separately. Test $n=2,3$, smoothing and a nonuniform ready density. Seek a sharp high-fidelity cost under the all-integer blank constraint. No inference from a formal derivative across a jump.
2. Compute overlaps and kinetic costs by independent spatial quadrature and Fourier analysis. Refine phase resolution, momentum cutoff and return length separately. Absolute goal $10^{-9}$ for resolved identities, report finite cutoff corrections. Include the naive ramp and smoothing failures. Keep analytic limits separate from numerical designs.
3. Primary experiment compares a pure positive-momentum shift at $n=1$ with the ideal skewed clock of return fraction 0.1 using the **unconditional** fraction in $+1$. Equal blank rates alone are a broken control. Use midpoint with 0.01 systematic budget per hypothesis and one-sided risk 1% if separated by more than 0.02. Treat half-way, energy and signed mean tests as diagnostics. Record missed modes and bounds on high orders. A finite mode screen cannot certify infinite cost.

## Search ledger

~~~text
n9798  quantum rotor fractional angular momentum non integer spiral phase Fourier coefficients divergence infinite energy angular momentum variance phase discontinuity circle
n9799  angular momentum quantum rotor sawtooth phase imprint quantum kicked rotor fractional kick time divergent kinetic energy triangle phase grating linear diffraction
n9800  phase winding mean angular momentum unit modulus periodic phase zero topological charge phase gradient revival angular momentum spectral variance theorem
n9801  quantum rotor phase imprint smooth pulse zero winding energy minimum uniform phase measure preserving maps circle harmonic degree tent map
n9802  triangular phase grating diffraction Fourier triangular grooves linear blaze exact suppression m=0 sinusoid optical phase sawtooth triangle profile
n9803  site:arxiv.org azimuthal phase triangular phase angular grating orbital angular momentum diffraction spectrum periodic sawtooth phase slopes opposite winding fractional quantum rotor
n9804  site:arxiv.org optical vortex mean orbital angular momentum phase gradient topological charge uniform intensity zero mean fractional azimuthal phase ramp
n9805  site:arxiv.org kinetic energy minimization prescribed distribution function measure preserving maps folding one dimensional Polya Szego coarea equimeasurable inequality Dirichlet energy
n9806  sawtooth gratings serrodyne frequency shift phase modulator flyback efficiency linear ramp uneven reset sideband optimal zero average momentum
n9807  phase only diffraction grating energy efficiency bandwidth arbitrary waveform constraints phase derivative gradient L2 bound sawtooth serrodyne optimal shift
n9808  site:arxiv.org fractional angular momentum spiral phase plate variance diverges integer Berry phase step discontinuity smooth rounding finite resolution spectrum singular limit
n9809  site:arxiv.org unit modulus degree circle approximation nonzero winding unwrapping optimal energy Sobolev maps phases lifting H1 phase slips ring periodic
n9810  serrodyne modulation imperfect sawtooth flyback time frequency shifting efficiency optical phase modulation ramp analytical reset period sidebands
n9811  triangular phase modulation frequency comb triangular waveform electro optic analytic coefficients harmonic spectra linear chirp shift phase triangular functions
n9812  orbital angular momentum phase gradient mean variance integer winding number azimuth optical beam conversion radial symmetry phase-only orbital angular momentum optical tweezers angle Fourier distribution
n9813  minimum energy map circle fixed winding average magnetization one dimensional XY spiral soliton sine Gordon Dirichlet minimum fixed magnetization elliptic functions
n9814  variational problem optimal winding magnetization circle phase derivative energy fixed average sine-gordon classical XY spin chain kink stability
n9815  topological degree mean coherence angular momentum gradient circle sawtooth vortex finite energy variance divergence phase slips structured light diffraction
n9816  serrodyne sawtooth phase modulation linear ramp reset time efficiency comb spectral shift Fourier coefficients
n9817  quantum rotor interference phase grating diffraction triangle wave kick angle control momentum distribution phase imprint
n9818  site:arxiv.org static sine gordon kink energy bound Bogomolny winding topological 8 kink inequality energy functional derivative sin half
n9819  site:arxiv.org optical orbital angular momentum azimuthal gradient phase average topological charge equality mean OAM uniform azimuthal power spectrum
n9820  site:arxiv.org rotating ring Bose Einstein condensates phase imprinting sawtooth imperfection smoothing angular momentum discontinuity energy transfer motion phase slip
n9821  site:arxiv.org perfect serrodyne frequency shift energy optimal waveform singularity phase modulation mean frequency winding number bound slope arbitrary phase control
n9822  site:arxiv.org quantum control bounded rotor pulse angular momentum topological fractional mean zero imprinting angular momentum skewed sawtooth phase gradient
n9823  site:arxiv.org Fourier coefficient squared phase grating single order efficiency optimal phase derivative constraint serrodyne bound slope limited sawtooth flyback
n9824  site:arxiv.org angular momentum OAM variance average orbital angular momentum gradient mean winding phase angular momentum conservation angle dependent transmittance
n9825  sine-Gordon kink energy lower bound prescribed phase average topological degree unit circle harmonic coefficient sharp constant variational inequality moment Fourier series
~~~
