# 31 · What remains inside a detector?

[Research plan](../RESEARCH_PLAN.md) · [Project index](../README.md) · [One pulse](../ONE_PULSE.md) · [Absorption and oscillator tests](../Absorption/README.md)

A recording surface may tell us which site responded and how much action was available. Certifying what the marked pad kept requires a boundary, a clock and a physical test. All data here are mathematical or simulated. No apparatus was tested.

## Replay

Use Python 3.12.14 with the [same pinned versions](../Absorption/requirements.txt) as the absorption studies, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. From the repository root in a disposable environment run

~~~sh
python3 -m venv /tmp/retention-env
. /tmp/retention-env/bin/activate
python3 -m pip install -r Absorption/requirements.txt
python3 -B Retention/verify.py
~~~

The [verifier](verify.py) reproduces the studies here in a temporary directory and compares every CSV and PNG byte. Graphics can differ with fonts or rendering libraries. Direct script runs replace only their study's own tables and plot. Run the [earlier verifier](../Absorption/verify.py) separately for the input calculation.

## 31A · A clocked measurement of the marked pad

28 December 2026 UTC · [Source 533a9ee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/533a9ee73a8c2ca73f6cf1bf5b81b28b30921a91) · [Frozen comparison 002d6d3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/002d6d32b50662006f6c170bbda6191d378877b5) · [Prior art and search](pad-protocol.md) · [Finding](pad.md) · [Proof](pad-proof.md) · [Records](pad-data.csv) · [Code](pad.py) · [Plot](pad_plot.py)

**Conditional proof and countermodels.** Apply Bosyk et al., Theorem 1 and Appendix A, plus conservation of total energy and the switched [30Z input test](../Absorption/unit.md). A verified lower bound on the simultaneous occurrence of one unit overall and at least .90 reference units on the marked pad would exceed 41.7% under the stipulated setup. The angle bound permits coherent readout. A hidden chamber or a battery defeats the inference if the boundary is wrong.

Run pad.py and pad_plot.py. [Probability bounds](pad-bounds.csv) · [Optimization](pad-geometry.csv) · [Matrices](pad-matrices.csv) · [Gates](pad-sample.csv) · [Identical laws](pad-impostors.csv) · [Power](pad-test.csv). Seeds 3101001 and 3101002. Identities $10^{-9}$, optimization $10^{-6}$, sampling coverage 99%. Require at least 7,373 of 8,192 receiver launches passing the marked-pad threshold plus all field tests. Calibration needs a uniform bound on the full low-energy subspace. No conclusion about which individual gate or exact payment. Next examine whether a finite record of waves leaving the receiver can bound the unseen energy.

## 31B · Waiting for the final echo

28 December 2026 UTC · [Source a946b10](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a946b1047031a05aad148bf7e803bb99fc3caf11) · [Frozen comparison f4ad7ba](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f4ad7bac5fee24687df93da6d4bdd33ea9c2b2d7) · [Closest result and search log](gate-protocol.md) · [Finding, derivation and test](gate.md) · [Data](gate-data.csv) · [Solver](gate.py) · [Plot](gate_plot.py)

**Conditional sharp bound.** [Proof](gate-proof.md) applies Kaarnioja Theorem 3.1 and the Fejér bound to time chains with a partially observed last echo. With one finite pulse the watched exit has two nonzero guarantees, 4.95% and 14.64% for a three-delay window. A second independently occupied input can make it completely dark. This is ordinary wave optics.

Run gate.py and gate_plot.py. [Slots](gate-slots.csv) · [Grid failure](gate-edge.csv) · [Controls](gate-controls.csv) · [Sample](gate-sample.csv) · [Power](gate-test.csv). Seeds 3102001–2. Identity target $10^{-9}$, spectrum $10^{-7}$, 99% simultaneous sample bands. For the specified three-slot experiment a normalized mean below .15 in 512 trials challenges incoherent independent routing with .010 adverse systematic bias. Next remove the assumption of a hard pulse window.

## 31C · A delayed difference with uncertain pulse edges

28 December 2026 UTC · [Source 72ca1c5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/72ca1c58adaa99ccb2aaa2834ff1731ec57dd721) · [Frozen comparison b88a32b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b88a32b229bd7b2be737f733db76b9883139f00f) · [Closest result and search log](tails-protocol.md) · [Finding, derivation and test](tails.md) · [Data](tails-data.csv) · [Solver](tails.py) · [Plot](tails_plot.py)

**Conditional sharp bound.** [Proof](tails-proof.md) uses graph localization and quadratic elimination. With N central samples per longest chain and L exterior samples at each end, zero is possible if and only if the allowed guard-to-center ratio reaches $2L/N$. No hard support assumed. One missing guard or an extra independent input defeats the stated test.

Run tails.py and tails_plot.py. [Matrix checks](tails-dual.csv) · [Controls](tails-controls.csv) · [Samples](tails-sample.csv) · [Power](tails-test.csv). Seeds 3103001 and 3103002, identity $10^{-8}$, optimization $10^{-6}$, 99% sampling bands. At N = 3 with L = 1, score below .045 in 65,536 launches challenges mean central energy at least .60 with .003 adverse score bias. Next test a simpler change of reference when the goal is to bound escape from the paid pad.

## 31D · A randomly chosen exit and both marks

28 December 2026 UTC · [Source 4347700](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/434770089b6aedce9c43974c0de9e13d201bc798) · [Frozen comparison de7a024](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/de7a0243588ccac49dca5d1f4215a021b8574c32) · [Closest result and search log](escape-protocol.md) · [Finding, derivation and test](escape.md) · [Data](escape-data.csv) · [Solver](escape.py) · [Plot](escape_plot.py)

**Conditional bound and indistinguishable distributions.** [Proof](escape-proof.md) combines 30Z with local spectral conservation and a calibrated coincidence veto. After a passing test, more than 49.8% of launches occupy the single sector with at least 90% retained on the marked pad. Unseen heat and a premature setting invalidate the premises. A 1.5% diversion can escape the alarm on every nominal success.

Run escape.py and escape_plot.py. [Full law](escape-law.csv) · [Operators](escape-operators.csv) · [Meshes](escape-mesh.csv) · [Trials](escape-sample.csv) · [Power](escape-test.csv). Seeds 3104001 and 3104002. Target $10^{-9}$, 99% sample bands. Require mean below .100 on 65,536 launches with .003 adverse bias, plus input and calibration tests. Next compare a common time advance with a controlled advance at the marked pad only.

## 31E · Turn the marked pad alone

28 December 2026 UTC · [Source a578ffb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a578ffb0dacf77f35f677bbc9d22d54ed09ea8b2) · [Frozen comparison 65b83de](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/65b83def237bc9256238bdcd13020f7223101d24) · [Closest result and search log](advance-protocol.md) · [Finding, derivation and test](advance.md) · [Data](advance-data.csv) · [Solver](advance.py) · [Plot](advance_plot.py)

**Prior extremum and conditional application.** [Proof](advance-proof.md) uses Logan's Problem A to obtain the shortest latest delay, 50 cycles for a 1% tolerance in this one-interrogation test. A common advance misses a .015 diversion that the local comparison detects with probability .70 on that branch. Requires coherent local generator control and a common action conversion, with no independent determination of its value.

Run advance.py and advance_plot.py. [Joint evolution](advance-joint.csv) · [Aliases](advance-alias.csv) · [Gain errors](advance-controls.csv) · [Means](advance-model.csv) · [Trials](advance-sample.csv) · [Power](advance-test.csv). Seeds 3105001–2, $10^{-9}$ identities, $10^{-6}$ refinement and 99% sample bands. Score below .095 in 16,384 launches tests the .130 boundary with .004 adverse error. No finite fixed menu gives the same uniform guarantee at unbounded energy. Next restrict only the inference to the one-unit sector.

## 31F · A semicircle of clock settings

28 December 2026 UTC · [Source 65311ad](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/65311ad1ff2fbdc92e35b306ce667fba2fb73534) · [Frozen comparison 525d2cf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/525d2cf27efd15df4976e982a030a3b5dc38f904) · [Closest result and search log](menu-protocol.md) · [Finding, derivation and test](menu.md) · [Data](menu-data.csv) · [Solver](menu.py) · [Plot](menu_plot.py)

**Prior sign theorem and conditional finite test.** [Proof](menu-proof.md) applies the Gilbert–Smyth extremal interval. With half-period ticks and a 1% tolerance the exact half-alarm guarantee needs 99 ticks. A different spacing improves the deadline. The input test bounds the weight of one total unit. A high-occupation alias remains possible and coherent mixing of sectors invalidates the bound.

Run menu.py and menu_plot.py. [Weights](menu-weights.csv) · [Propagation](menu-direct.csv) · [Other schedules](menu-options.csv) · [Calibration](menu-controls.csv) · [Grid optimization](menu-opt.csv) · [Failed weights](menu-lp.csv) · [Models](menu-model.csv) · [Simulation](menu-sample.csv) · [Design](menu-test.csv). Seeds 3106001–2. Identities $10^{-9}$, solver tolerance $10^{-6}$, 99% sampling checks. Require score below .095 on 16,384 launches, plus 30Z and a closed energy balance. The surviving guarantee is over 49.1% with one total unit and more than 99% in the marked pad. Next ask whether a real difference in proper time could implement the local control.

## 31G · Two clocks and a hidden third one

28 December 2026 UTC · [Source 98b8c23](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/98b8c23b643beeeb3f6d7385d41052e3de3f5b53) · [Frozen comparison 87fda5b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/87fda5bac60fbe4f9f7f45966f5e9b0db54b6bc4) · [Closest result and search log](proper-protocol.md) · [Finding, derivation and test](proper.md) · [Data](proper-data.csv) · [Solver](proper.py) · [Plot](proper_plot.py)

**Conditional application and failed shortcut.** [Proof](proper-proof.md) applies the distributed internal-excitation comparison and energy-translation symmetry. Stationary casings cancel. The exchanged energy can give the desired phase when controlled externally. A joint exchange commuting with the free hold followed by its literal inverse always gives a dark difference port. No light proper time or quantum of action is derived.

Run proper.py and proper_plot.py. [Delay curves](proper-scan.csv) · [Coherent register](proper-coherent.csv) · [Time steps](proper-refine.csv) · [Physical scales](proper-scales.csv) · [Simulated attempts](proper-test.csv). Seeds 3107001–2. Identities $10^{-9}$, integration $10^{-6}$, simultaneous 99% count checks. With .05 absolute calibration allowance in each protocol, require a contrast above .50 in 128 attempts per protocol to challenge zero ideal separation. This tests a controller. An actual physical construction remains open. Next determine which boundary phase comparison can survive under an explicitly closed energy budget.

## 31H · A clock reading without a wait

28 December 2026 UTC · [Source 82c4511](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/82c4511b0b10d09acc002b1230b7a67607fd8441) · [Frozen comparison e8763d3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e8763d3d6e46b3df9c39ac92ad6c70776684a752) · [Closest result and search log](plate-protocol.md) · [Finding, derivation and test](plate.md) · [Data](plate-data.csv) · [Solver](plate.py) · [Plot](plate_plot.py)

**Stationary comparison, conditional proof and failure off the grid.** [Proof](plate-proof.md) specializes the prior work-characteristic-function circuit to an exactly conserving register exchange. A stationary phase per work level reproduces all 99 settings for a defined set of gaps. The store returns sharp. Its relative phase is read jointly. Impossible shifts can be missed completely. Vary the actual wait separately from the reader label.

Run plate.py and plate_plot.py. [Global time](plate-time.csv) · [Failed variants](plate-controls.csv) · [Relative coherence](plate-visibility.csv) · [Store reuse](plate-reuse.csv) · [Refinement](plate-refine.csv) · [Simulations](plate-test.csv). Seeds 3108001–2. Identities $10^{-9}$, phase integration $10^{-6}$, simultaneous 99% count checks. Require reader-minus-timed difference above .50 at zero added wait in 128 attempts per protocol with .05 absolute allowance per protocol. No experimental claims. Next ask what can be learned from an independent gravitational boundary measurement.

## 31I · Weighing a receiver from outside

28 December 2026 UTC · [Source fcb8bec](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fcb8becca04bf41c7a2b52d5446ccb11ca98c71e) · [Frozen comparison 86a426c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/86a426c720f012ac852ec8e2ef7ba693075aa478) · [Closest result and search log](shell-protocol.md) · [Finding, derivation and test](shell.md) · [Data](shell-data.csv) · [Solver](shell.py) · [Plot](shell_plot.py)

**Conditional classical counterexample.** The [junction proof](shell-proof.md) uses the static shell and cavity comparisons and the Vaidya flux equations. The marked layer's local gain spans its entire interval with identical passive exterior geometry during the pulse and a uniform dominant-energy margin. A sufficiently fast pulse violates the pressure bound. One additional interior clock fixes the two final gains when masses and radii are known. Unknown matter controls remain.

Run shell.py and shell_plot.py. [Histories](shell-scan.csv) · [Convergence](shell-refine.csv) · [Hypothetical clock trials](shell-test.csv). Seeds 3109001–2, $10^{-9}$ integral and $10^{-6}$ derivative tolerances, 99% simultaneous sampling checks. For 128 calibrated pairs at the stated compactness require a rate difference above .005. A tabletop optical deposit gives a negligible signal. This tests passive classical geometry. Next allow active optical probes of a smooth interior.

## 31J · When every optical probe agrees

28 December 2026 UTC · [Source 1c4497b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1c4497be962b86208da724585685d3e6122d9122) · [Frozen comparison d3ad307](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d3ad30731af03bbe9f785c0ded1a517df14b95db) · [Closest result and search log](light-protocol.md) · [Finding, derivation and test](light.md) · [Data](light-data.csv) · [Solver](light.py) · [Plot](light_plot.py)

**Conditional classical counterexample.** [Proof](light-proof.md) combines Maxwell conformal invariance with an explicit matter transition and a continuum dominant-energy estimate. A fixed-area sphere has different integrated local flux in histories with identical test-field optics, even given the center and marked clock rates. A local accelerometer distinguishes the pair. An isotropic static fluid with matched data removes this freedom at known optical geometry. No autonomous matter dynamics or quantum conclusion supplied.

Run light.py and light_plot.py. [Flux](light-flow.csv) · [Metric derivatives](light-metric.csv) · [Stress sampling](light-mesh.csv) · [Rays](light-ray.csv) · [Maxwell coefficients](light-field.csv) · [Wave propagation](light-wave.csv) · [Trials](light-test.csv). Seeds 3110001–2. Wave identities $10^{-9}$, derivative and refined integration $10^{-6}$, simultaneous 99% sampling bands. Compare mean acceleration shift to .00015 at 128 attempts per specification under the stated calibration. Next ask what quantizing the exterior light changes.

## 31K · Can a photon counter recover the hidden change?

28 December 2026 UTC · [Source d5a952f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d5a952f021c8665091c27a136a1d8fb5c55df684) · [Frozen comparison 73550c4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/73550c435c8286781d514a949e2d580143e29489) · [Closest result and search log](quantum-protocol.md) · [Finding, derivation and test](quantum.md) · [Data](quantum-data.csv) · [Solver](quantum.py) · [Plot](quantum_plot.py)

**Prior covariance and conditional impossibility.** The [quantum argument](quantum-proof.md) applies free Maxwell covariance to smooth versions of the histories. The complete exterior experiment is invariant even with a correlated reference. A geometric stress trace is different from a relative mode phase. Branching the physical geometry, backreaction and charged matter require other models.

Run quantum.py and quantum_plot.py. [Radial solver](quantum-solver.csv) · [Reference](quantum-reference.csv) · [Forecast](quantum-count.csv) · [Simulations](quantum-test.csv). Seeds 3111001–3, $10^{-9}$ identities, $10^{-6}$ refined comparisons and 99% count bands. Use .0225 at 32,768 trials per setting for an unconditional positive first-counter shift. The deliberately inserted .12 rad is detectable. The two geometries alone give identical laws. Next test whether a massive path provides the missing scale.

## 31L · Two angular scans recover the missing clock rate

28 December 2026 UTC · [Source f8187a8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f8187a8d924903b7a2be246b0526f3a1061e0f32) · [Frozen comparison 01a3644](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/01a36440718b90bad6fece96eb40aaef6ad4503c) · [Closest result and search log](lens-protocol.md) · [Finding, derivation and test](lens.md) · [Data](lens-data.csv) · [Solver](lens.py) · [Plot](lens_plot.py)

**Conditional reconstruction from prior Jacobi and Abel methods.** [Proof](lens-proof.md) aligns optical and massive maps by inward distance in local radius units. Full unwrapped angles and one calibrated speed recover a monotone static spherical geometry. A restricted aperture gives an exact counterexample. Every probe of the same speed has the same classical path independently of rest mass.

Run lens.py and lens_plot.py. [Angles](lens-angle.csv) · [Direct trajectories](lens-direct.csv) · [Resolution](lens-refine.csv) · [Rounding](lens-rounded.csv) · [Turning](lens-turn.csv) · [Speed](lens-speed.csv) · [Simulations](lens-test.csv). Seeds 3112001–2, $10^{-9}$ identities and $10^{-6}$ refined comparisons. At fixed sine .55 and speed .8 use an absolute mean contrast above 20 microradians at 512 trials per arm, subject to calibration. Next test whether phase and recoil can link the action scales for light and matter.

## 31M · Phase matching, recoil and a shared scale

28 December 2026 UTC · [Source 8ebe9cd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8ebe9cdc9e6038868352860ce5db0a40d6608ebf) · [Frozen comparison dee29f3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dee29f339d1a118801a59f29af3f3efc4ca4313e) · [Closest result and search log](recoil-protocol.md) · [Finding, derivation and test](recoil.md) · [Data](recoil-data.csv) · [Solver](recoil.py) · [Plot](recoil_plot.py)

**Conditional equality and a continuous counterexample.** [Proof](recoil-proof.md) uses unit phase matching, parallel phase and momentum four-vectors and closure. Three independent vectors fix ratios in one event. Resonant classical waves can exchange equal continuous actions. Neither a packet postulate nor a scattering probability follows. Compton kinematics and Manley–Rowe balances are prior.

Run recoil.py and recoil_plot.py. [Controls](recoil-controls.csv) · [Modes](recoil-modes.csv) · [Design](recoil-design.csv) · [Simulations](recoil-test.csv). Seeds 3113001–2, $10^{-9}$ identities, $10^{-6}$ refined evolution, 99% simultaneous simulation ranges. Test 25 flags in 8,192 launches for the specified angle discrepancy under calibration and yield bounds. A shared reference error can hide every discrepancy. Next examine the angular distribution for polarized light.

## 31N · Which polarization leaves a dark direction?

28 December 2026 UTC · [Source 406d5b3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/406d5b37e3027d1661f73e092b5e39ab0a8bda33) · [Frozen comparison 4214c23](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4214c235a027299e0a06f85a9dc5937d146419de) · [Closest result and search log](cone-protocol.md) · [Finding, derivation and test](cone.md) · [Data](cone-data.csv) · [Solver](cone.py) · [Plot](cone_plot.py)

**Conditional exclusion of transfer preserving each plane axis.** [Proof](cone-proof.md) compares scalar and spinor amplitudes with jointly observed settings and analyzer labels. A diagonal model can reproduce every angular intensity and fail the joint test. Incoherent mixing reproduces both. The polarized Klein–Nishina and earlier near-right-angle results are prior.

Run cone.py and cone_plot.py. [Spin calculation](cone-spin.csv) · [Refinement](cone-refine.csv) · [Design](cone-design.csv) · [Counts](cone-test.csv) · [99% joint checks](cone-bands.csv) · [Controls](cone-controls.csv). Seeds 3114001–2, $10^{-9}$ amplitude checks, $10^{-6}$ refined fractions. At 60 billion launches require 50,000 records, at most .058 first-setting fraction and at least .014 first-setting perpendicular fraction for rejection of the calibrated diagonal model. No hardware validation. Next test complete polarization readout and hidden channels.

## 31O · Which hidden responses can the surface count?

28 December 2026 UTC · [Source f20ce08](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f20ce0804371542ae2c4445ab69784610417460b) · [Frozen comparison 40a8333](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/40a833348be51af6dff8187564aff7d92cb587c2) · [Closest result and search log](surface-protocol.md) · [Finding, derivation and test](surface.md) · [Data](surface-data.csv) · [Solver](surface.py) · [Plot](surface_plot.py)

**Sharp minimum counts for the specified operation, plus an indistinguishable device.** [Proof](surface-proof.md) applies the known Compton and optical decompositions. Linear polarizers need two complex responses at positive energy and an interior angle. Complete data need four. A hidden path network realizes the same operation even on one member of a pair. No inference of unique interior matter or individual payments follows.

Run surface.py and surface_plot.py. [Probes](surface-probes.csv) · [Remove one](surface-remove.csv) · [Design](surface-design.csv) · [Simulated counts](surface-count.csv) · [Inversions](surface-test.csv). Seeds 3115001–2, $10^{-9}$ identities, 99% simultaneous count ranges. For the calibrated emulator, reject rank at most three if the raw minimum eigenvalue exceeds .012 at 30 million launches per input and analyzer pair. Next test what coherence between frequencies can add to an optical boundary record.

## 31P · Identical spectra and single flashes conceal a timing contrast

28 December 2026 UTC · [Source 8ead024](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8ead024d65484a162acdd2ab39914069b96b5e86) · [Frozen comparison 55e68ef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/55e68ef8f9e77c896c2987533755fe12839c9c10) · [Closest result and search log](echo-protocol.md) · [Finding, derivation and test](echo.md) · [Data](echo-data.csv) · [Solver](echo.py) · [Plot](echo_plot.py)

**Conditional minimal example and ordering obstruction.** [Proof](echo-proof.md) uses the known two-frequency channel kernel and a three-tap lossless filter. Two settings give identical single-frequency polarization data and flash histograms. A coherent double flash changes the 6 ns slot from .50 to .10. Two beat comparisons recover the overlap. No member can dominate all deadlines and inputs among distinct timing responses with the same impulse histogram.

Run echo.py and echo_plot.py. [Beats](echo-beats.csv) · [Compatible disk](echo-disk.csv) · [Refinement](echo-refine.csv) · [Controls](echo-controls.csv) · [Counts](echo-test.csv). Seeds 3116001–2, $10^{-9}$ identities, $10^{-6}$ refinement and simultaneous 99% ranges. Reject the equal-record rule at absolute difference above .20 in the 6 ns slot for 1,024 launches per setting, under the calibration budget. Ordinary waves predict the contrast. Next ask which timing bound follows from spectral data alone.

## 31Q · A fastest possible device from a polarization spectrum

28 December 2026 UTC · [Source a6e0c48](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a6e0c485a3611039762d4ce94329d6b903981f4f) · [Frozen comparison 889a335](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/889a335fe23f1e861310b91480e346c27e76bfa9) · [Closest result and search log](early-protocol.md) · [Finding, derivation and test](early.md) · [Data](early-data.csv) · [Solver](early.py) · [Plot](early_plot.py)

**Application of an established operator extremum.** [Proof](early-proof.md) translates temporal Schur complements to polarization, references and a passive loss completion. One outer factor attains the earliest cumulative bound for every pulse. A delayed, spectrally equivalent network refutes automatic selection. Single-slot and time-dependent interpretations fail.

Run early.py and early_plot.py. [Spectral refinement](early-refine.csv) · [Design](early-design.csv) · [Counts](early-test.csv). Seeds 3117000–2, $10^{-9}$ identities, $10^{-6}$ well-conditioned convergence and 99% joint count ranges. At 2,048 launches reject mandatory selection below .27 in the first slot subject to .03 calibration tolerance. Spectral zeros slow convergence and undersampling can invalidate a numerical bound. Next test sparse spectral access without a known degree.

## 31R · Steady colors and finite bands give different timing bounds

28 December 2026 UTC · [Source a626002](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a6260020f41f812b8121a966d782a8797ebfe92e) · [Frozen comparison 9c94e6d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9c94e6d1e585f9bbad7c7dd1273c3c96b7894084) · [Closest result and search log](colors-protocol.md) · [Finding, derivation and test](colors.md) · [Data](colors-data.csv) · [Solver](colors.py) · [Plot](colors_plot.py)

**Constructive failure and sharp bound.** [Proof](colors-proof.md) adapts boundary interpolation to exact matrix samples and arbitrary finite prompt windows. Eight exact dark frequencies can hide 98.01% immediate transfer. With two full half-band means .81 and .09, at most .27 can emerge immediately. Finite filters approach this limit. No quantum distinction.

Run colors.py and colors_plot.py. [Matrix](colors-matrix.csv) · [Ring convergence](colors-refine.csv) · [Smoothed bands](colors-bands.csv) · [Exact means](colors-fixed.csv) · [Counts](colors-test.csv). Seeds 3118000–2, $10^{-9}$ identities, $10^{-6}$ refinement and 99% joint count ranges. At 32,768 independent attempts per setting require a violation after lowering the prompt fraction and raising the band fractions by .02. Next test whether finite pairs of flashes suffice.

## 31S · How much prompt light can a pair of pulses exclude?

28 December 2026 UTC · [Source 7140a54](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7140a54c48a512b32286e3494412fadd628e683d) · [Frozen comparison 73a3f59](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/73a3f59613e56e21871e2d090e8a54ff3ccd7a2b) · [Closest result and search log](pairs-protocol.md) · [Finding, derivation and test](pairs.md) · [Data](pairs-data.csv) · [Solver](pairs.py) · [Plot](pairs_plot.py)

**Conditional sharp limit and test design.** [Proof](pairs-proof.md) adapts Burg's log spectrum (Pavon–Ferrante §5) to causal passive scattering with a separate rejected port. Total pair transmissions .80 and .20 force prompt transmission below .229901 for a single flash. The unconstrained .32 would double power at one frequency. A causal complement precludes exact attainment. [Finite filters](pairs-filters.csv) approach with both moments fixed. See the [independent grid](pairs-grid.csv), [failed coarse integration and refinement](pairs-refine.csv), [constant enclosure](pairs-constant.csv), [design](pairs-design.csv) and [generated counts](pairs-test.csv). Run pairs.py and pairs_plot.py in the environment above. Identity tolerance 1e-9, refined quadrature 1e-6, seeds 3119001–2. For a prospective finite test lower three observed rates by .001, then compare prompt to the rounded supporting bound. This tests stationary passivity and calibration. Next seek the exact bound given only a finite record at the rejected port.

## 31T · What can rejected light tell us in two ticks?

28 December 2026 UTC · [Source 49c189e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/49c189e5096d66b7386dccf0d99f245d152f747f) · [Frozen comparison 7fa7ae4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7fa7ae4d382a447f0d3979ea2a9d265fa077ee66) · [Closest result and search log](reject-protocol.md) · [Finding, derivation and test](reject.md) · [Data](reject-data.csv) · [Solver](reject.py) · [Plot](reject_plot.py)

**Established optimization, conditional measurement and counterexample.** [Proof](reject-proof.md) specializes Arlinskii Theorems 6.5 and 6.17 to rejected energy measurements. [A pulse pair](reject-pulses.csv) lowers the ceiling from .375 to .25. [Three passive controls](reject-delays.csv) give .25, .09 and zero with all those rejection records fixed. [Tail checks](reject-refine.csv), [noise failure](reject-noise.csv), [design](reject-design.csv) and [generated samples](reject-test.csv). Run reject.py and reject_plot.py with the pinned environment above, seeds 3120001–2. Identities 1e-9, minimization 1e-6. In 131,072 independent launches per cell reject only if .8 times the corrected prompt rate plus the corrected pair rejection exceeds one, subtracting .010 from each rate. This tests a common passive implementation. Ordinary energy accounting suffices for this two-setting check. Next remove the assumed single-photon probability rule and examine causal arrival laws.

## 31U · What does a quiet half imply about arrival probabilities?

28 December 2026 UTC · [Source d7e924d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d7e924dc1faaa2af33913f2b24766f90b243c74e) · [Frozen comparison 48afeac](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/48afeac7fb62ff15e21eddc147e42d650459d389) · [Closest result and search log](silent-protocol.md) · [Finding, derivation and test](silent.md) · [Data](silent-data.csv) · [Solver](silent.py) · [Plot](silent_plot.py)

**Conditional probability result, independent countermodels.** [Proof](silent-proof.md) specializes the balanced binary recursion (Kawamura Eq. 1) to an instrument with causal early probabilities, whole-block exchange and a half restart. A single ideal record is assumed. [Curves](silent-curves.csv), [linear constraints](silent-grid.csv), [complex fields](silent-fields.csv), [design](silent-design.csv) and [sample counts](silent-test.csv). Run silent.py and silent_plot.py, identity 1e-9, refined fields 1e-6, seeds 3121001–2. With 65,536 launches per order and .010 aggregate systematic allowance, reject the specified timing contrast only beyond .040 in magnitude. The smooth threshold fails and the half-only control passes this single test while failing exchange. The geometry of a packet supplies a timing law only with explicit conditions on records. Next ask which properties of the state after silence can actually be inferred.

## 31V · How much of the remaining phase is certified?

28 December 2026 UTC · [Source f5b85c6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f5b85c609946ef24059d25738ecabca95fb6576d) · [Frozen comparison b79a698](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b79a698baeb23bd0c943af8a4b13fb0ddf831e6a) · [Closest result and search log](tail-protocol.md) · [Finding, derivation and test](tail.md) · [Data](tail-data.csv) · [Solver](tail.py) · [Plot](tail_plot.py)

**Conditional sharp bound, numerical checks and feasibility failure.** [Proof](tail-proof.md) extends the unitary centroid estimate of Haah et al. Eq. (96) to unread environment vectors in a slot-preserving channel. The basis plus one equal superposition is an established probe set. Check [timing counterexamples](tail-controls.csv), [216 tag sets](tail-tags.csv), [108 imperfect devices](tail-leak.csv), [sensitivity](tail-robust.csv), [qualification](tail-design.csv) and [count simulation](tail-test.csv). Run tail.py then tail_plot.py, seeds 3122000, 3122100 and 3122001–2, identity tolerance 1e-9 and minimization 1e-6. With eight perfect slots and 99% flat return the worst-case return is at least 96.03%. Reject below .40 joint probability only after all three specified calibrations. Tiny losses can disqualify this comparison. Next isolate measured loss and bound coherent damage directly from unconditional rates.

## 31W · What can the surface certify with unequal losses?

28 December 2026 UTC · [Source 39b7425](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/39b7425740e2a9d6e9b44764b209801abb2ba7f4) · [Frozen comparison 9eda687](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9eda6870456bd37b7377e3dc0647aa90491d08fc) · [Closest result and search log](loss-protocol.md) · [Finding, derivation and test](loss.md) · [Data](loss-data.csv) · [Solver](loss.py) · [Plot](loss_plot.py)

**Conditional sharp bound and feasible sensitivity in simulation.** [Proof](loss-proof.md) compares the two weakest amplitudes after [31V](tail.md) and Sedlák–Fiurášek Eq. (13). The 45% balanced test certifies 23.59% on every packet for the four specified transmissions and zero mixing. [Controls](loss-controls.csv), [500 tag sets](loss-tags.csv), [160 general contractions](loss-leak.csv), [broken control](loss-mixing.csv), [sensitivity](loss-sensitivity.csv), [power](loss-design.csv) and [samples](loss-test.csv). Run loss.py and loss_plot.py. Seeds 3123000, 3123100 and 3123001–2. Identities 1e-9, minimization 1e-6. Reject if the upper joint observed rate falls below the lower bound computed from calibrated intervals. Losses average 42.5% in the aligned experiment. An unknown wrong-slot amplitude can still destroy the guarantee. Reconciled 31U with 27F. Return to the assumed existence of exactly one time record.

## 31X · How many distinct recorded times follow from quiet intervals?

28 December 2026 UTC · [Source ea37577](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ea375774ad44b151bf7b0ea14a7664716c39690a) · [Frozen comparison 4c57c6e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4c57c6eca9982d03e9db7a283f8b5ab7e198e7e7) · [Closest result and search log](void-protocol.md) · [Finding, derivation and test](void.md) · [Data](void-data.csv) · [Solver](void.py) · [Plot](void_plot.py)

**Conditional gap, counterexample and resolution test.** [Proof](void-proof.md) applies forward recurrence geometry (Daley–Vere-Jones Eq. 3.4.16) and removes the stipulated one-record count of 31U. With randomized origins and exact restart of all quiet intervals, half silence strictly between .25 and one forces one distinct time on every launch. [Supplementary screen](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/712ff257626ddc17a81dfbb852fabf108b68f59d) and [dyadic pairs](void-dyadic.csv) show why smaller rates need not identify a count. [Fixed-origin failure](void-fixed.csv), [integration](void-origins.csv), [resolution](void-resolution.csv), [design](void-design.csv), [records](void-test.csv). Run void.py and void_plot.py. Seeds 3124001–2, identities 1e-9, integration 1e-5. For separated records the score threshold .85 in 524,288 trials tests the .80 null. Coincident marks and saturation can imitate one. Next compare a time mask to ordinary attenuation.

## 31Y · Can one bit reveal a shared slot?

28 December 2026 UTC · [Source a0ec72b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a0ec72b5645a98d4f3403dfc54fb0c5b9404c2d9) · [Frozen comparison 49a8c0e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/49a8c0e20c715b5ae885d2bc5f29f11687b6ea74) · [Closest result and search log](mask-protocol.md) · [Finding, derivation and test](mask.md) · [Data](mask-data.csv) · [Solver](mask.py) · [Plot](mask_plot.py)

[Proof](mask-proof.md) · Conditional bounds for arbitrary input occupations with d slots and mode-independent on/off detection. The usual generating function gives two sharp limits on the fraction with a pair in some slot, even allowing arbitrarily bright launches. A common shutter can fake the entire excess. The difference alone cannot exclude a coherent source. The antecedent is the attenuation identity in Zambra et al., Eq. (1), linked above. No preferred action or detector law follows.

Run mask.py and mask_plot.py with the versions above. Seeds 3125000–2. Compare independent mask sums and splitter expansion at $10^{-9}$, optimized probabilities at $10^{-6}$. [Finite patterns](mask-grid.csv) · [Best designs](mask-opt.csv) · [Dense limits](mask-dense.csv) · [Curve](mask-curve.csv) · [Failures](mask-controls.csv) · [Simulated counts](mask-test.csv) · [Design](mask-design.csv). One decision on absolute silence difference above .004 at $2^{20}$ trials per setting with .001 total bias, size below .00016. Next screen classical mixtures against the full pair of rates.

## 31Z · Can classical pulses match both quiet rates?

28 December 2026 UTC · [Source f58527e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f58527e823bb59cf9a662a59bbe5c9038e84d693) · [Frozen comparison 7fa8f14](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7fa8f147fc41e24990ecd0db502b6d41c36239c6) · [Closest result and search log](region-protocol.md) · [Finding, derivation and test](region.md) · [Data](region-data.csv) · [Solver](region.py) · [Plot](region_plot.py)

[Proof](region-proof.md) · Apply Kovtoniuk et al., Eqs. (6)–(7), to slot patterns. Arbitrary shape and brightness mixtures yield an exact closed region under Poisson detection. The reference single photon lies 1.230 points below it. Fixed brightness can falsely exclude mixtures. A different threshold detector reproduces all the example points. This is a conditional test of ordinary optical assumptions.

Run region.py and region_plot.py. Seeds 3126000–1. Direct sums within $10^{-9}$ and independent fine hull within $10^{-5}$. [Regions](region-curve.csv) · [Mixtures](region-points.csv) · [Mixture failure](region-failure.csv) · [Threshold control](region-threshold.csv) · [Counts](region-test.csv) · [Margins](region-line.csv) · [Power](region-design.csv). One downward line deviation above .004 at $2^{20}$ launches per setting, .001 bias, size below .000018, inadequate power guarantee for 10% common-slot pairs. Next examine whether combining independent receivers forces a response and how to test that independence.
