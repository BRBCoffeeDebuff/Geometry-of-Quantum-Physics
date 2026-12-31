# 38L · Does a signal fix how much action leaves the meter?

29 December 2026 UTC · [Source 2a3cb08](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2a3cb085606b1a2e89f6a1ae01d031e460f16204) · [The line meter](meter.md)

## Question

Use a unit real quadrature $X$ with vacuum variance one. Keep the calibrated blank probability of 38K on **all** coherent inputs. On incoming vacuum compare the binary report with a subsequent ideal number measurement in that same outgoing complex mode. Does every signal correspond to one excitation? What is the greatest possible one-excitation fraction if averaging over the report leaves every spectral probability of $X$ unchanged on all states? Can changing the instrument reduce the half-occupation cost without changing the binary calibration? Test both a single oscillator and a matched mode of the line. Distinguish total wave energy from energy projected onto a single known mode. No assumption that an excitation in the line is a deposit in the probe.

## Earlier results and remaining difference

* [Heinosaari and Wolf, JMP 2010, Prop. 2 proof](https://arxiv.org/pdf/1005.5659#page=5), [publication](https://doi.org/10.1063/1.3480658), uses spectral projections fixed by a nonselective measurement to constrain its Kraus operators. [Herbut, manuscript around Eq. 8](https://arxiv.org/pdf/quant-ph/0403101#page=6) discusses positive square roots and state transformers. [38D](filters-proof.md) already fixes the blank **effect** by coherent tomography. Retain the freedom of the state change. Recheck the continuous-spectrum step directly.
* [Elouard and Jordan, PRL 2018, Eq. 3 and engine cycle](https://arxiv.org/pdf/1801.03979#page=2), [published](https://doi.org/10.1103/PhysRevLett.120.260601), use real binary position multipliers and energy raised on a ground state. [Follow-up, 2019](https://doi.org/10.1007/s40509-019-00217-2). Compare [Laestadius et al., Eq. 5 and refs. 2 and 36](https://arxiv.org/pdf/1902.09086#page=4), [published 2019](https://doi.org/10.1021/acs.jctc.9b00141), for the Hoffmann-Ostenhof bound on the kinetic energy of a prescribed density. The intensity-gradient inequality and use of a two-component unit vector are prior. Seek a sharp conditional and unconditional action bound for this specific calibration.
* [Chen and Zhu, preprint, Eqs. 3–4, refs. 1 and 10](https://arxiv.org/pdf/2511.22487#page=2), recalls the Fuchs–Caves fidelity bound from overlap of measurement distributions. This is a standard limitation on preparing a target state with a prescribed quadrature law. Check attainability and which phase choices affect it in the present binary model. Compare [37Q and earlier parity work](herald-protocol.md) with a different preparation and flag.
* [Fitzke, Niederschuh and Walther, JMP 2023, Eqs. 6–11](https://arxiv.org/pdf/2209.05330#page=4), [DOI](https://doi.org/10.1063/5.0129638), treat generating functions for Gaussian photon statistics, loss and noise. [38K sources](meter-protocol.md) cover the original continuous pointer. Treat Gaussian conditioning and counting as standard. Check the event-level predictions of the line interaction against those of a postulated one-unit rule.
* Search included momentum disturbance, kinetic energy under position measurements, measurement engines, state transformers, fidelity, optical preparation, QND gates, photon subtraction and counting. Checked predecessor and later work through the date above where accessible. Only public indexed results and available texts. No priority claim.

## Checks set in advance

1. Compare the 38K Gaussian translation and ground test to arbitrary nondemolition instruments and to the positive square root instrument. Vary the phase of the second amplitude. Try to retain a single outgoing excitation on signals, vacuum on blanks, or both. Drop preservation and show the cost of that freedom. Check the role of side modes. A different abstract instrument need not have a causal implementation.
2. For the translation probe derive the joint number and flag table by generating functions and a separate direct wavefunction calculation. For the alternatives use the ground-state Gaussian measure, normalized Hermite polynomials, derivative energy and a separate bound from overlaps. Compare at zero and nonzero coupling, check convergence with number truncation and integration separately, and retain a broken phase choice. Target $10^{-9}$ absolute on resolved analytic probabilities. Give explicit remainders for tails used in comparisons. No fitted parameters.
3. Proposed primary diagnostic on vacuum uses the unconditional fraction of launches giving a **signal and two or more registered counts** in the outgoing mode. Compare the translation probe and an imposed single-excitation replacement on signals at the same flag rate. Require the full set of zero, one and multiple registrations on both flags. Use independent thinning with efficiency .8, independent Poisson background mean .001 per fixed gate and a calibrated ground flag. If the predicted contrast exceeds .008, use a fixed midpoint, .004 adverse bias per hypothesis and risk .01. Include failed releases and acquisition errors. Other scans are diagnostics. This would test the instrument and outgoing state, not a prediction against ordinary quantum mechanics.

## Search ledger

~~~text
n9654  minimum momentum disturbance position measurement Fisher information Kraus operators square root Lüders nonselective momentum variance increase Barnett Hall
n9655  momentum transfer position measurement variance backaction Fisher information minimal disturbance multiplication operators nonlinear QND position independent Kraus
n9656  photon subtraction squeezed vacuum Gaussian QND gate homodyne photon number distribution heralded one photon qumode threshold click non-Gaussian state preparation
n9657  conditional photon number distribution one photon quantum nondemolition two modes ground state threshold detector QND gate vacuum projection pulse mode fidelity
n9658  energy cost of measurement oscillator quantum harmonic oscillator position dependent Kraus operators derivative energy injected non-Gaussian POVM Fisher information quantum heat
n9659  weak measurement position damping kinetic energy gradient Kraus measurement square root Fisher lower bound dependence velocity nonselective measurement position momentum disturbance
n9660  minimal disturbance quantum instrument position measurements same effect outcome square root Lüders Fisher classical momentum transfer wave function squared derivatives
n9661  Gaussian click detector heralded single photon fidelity vacuum subtraction Gaussian optics QND controlled-Z gates measurement homodyne non gaussian preparation odd parity
n9662  site:arxiv.org Gaussian measurement photon number generating function threshold conditioning pure Gaussian states multimode QND heralding
n9663  position measurement fuel measurement engine smooth measurement operator gradient squared kinetic energy Elouard Jordan quantum piston ramp
n9664  quantum measurement fuel energy injection kinetic energy derivative of measurement functions measurement powered engine position localization finite energy quantum particle Kraus
n9665  kinetic energy momentum kicks which-way measurements derivative of measurement operators Wiseman Garretson position momentum transfer second moment amplitude gradient
n9666  quantum measurement binary nonsignaling non-disturbing sharp observable Kraus operators commute continuous spectrum multiplicative domain theorem
n9667  quantum fidelity monotonicity position distributions Bhattacharyya upper bound quantum states all pure state phase matched Fuchs Caves quadratures
n9668  Elouard Jordan measurement energy derivative gradient energy injected POVM square root probability bound measurement operator derivative squared Fisher information position kraus energy subsequent measurement engine
n9669  site:arxiv.org measurement engine "gradient" measurement operator kinetic energy derivative Kraus energy input position dependent measurements
n9670  site:arxiv.org bosonic QND gate CV photon number detection Fock control-Z squeezed vacuum position conditional states heralding exact photon number distribution
n9671  "optimal" kinetic energy density square root Fisher Hoffmann-Ostenhof inequality quantum states one body density
n9672  site:arxiv.org Hoffmann Ostenhof inequality kinetic energy density matrix proof Cauchy Schwarz square root density lower bound lemma
n9673  site:arxiv.org quantum fidelity measurement Bhattacharyya Fuchs Caves quantum fidelity inequality optimal POVM
~~~
