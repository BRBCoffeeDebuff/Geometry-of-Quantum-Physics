# Relativistic fields

[Project index](../README.md) · [Active plan](../RESEARCH_PLAN.md) · [Earlier tests with matter](../Matter/README.md)

## Research record

**26A · Locality and exchange, 28 December 2026.** [Physical picture, proof and experiment limits](sign.md) · [Priority screen and predeclared checks from a43c38d](sign-protocol.md) · [Figure](sign.png).

* **Established result.** Greenberg Eqs. 5–8 already identify failures of locality for currents under both reversed statistics. Spin and exchange were separate choices in the nonrelativistic construction. Spacelike commutation of neutral observables constrains the choice for free relativistic fields. The field content, positive metric, excitation energies and Fock alternatives are inputs.
* **Conditional calculation.** For the two specified neutral intensities the wrong-sign squared commutator norms sum to half the squared common kernel between the two balls. The vacuum mean misses the failure. Changing the component, relative normalization, mass or spatial separation defeats the comparison. [Gram calculations](regions.py) · [Refinement](region-checks.csv) · [Fock calculation](sign.py) · [All brackets](brackets.csv) · [Variants](variants.csv) · [Cutoff failure](cutoff.csv) · [Plot script](sign_plot.py).
* **Instrument limits.** [Four-mode simulator](pulses.csv) predicts a 2.216 percentage point change in a binary meter in the wrong scalar model. The protocol calls for 202,587 launches per setting conditional on 0.2 percentage point bias per mean. The emulator shares modes and cannot test spacelike signalling. No measurement or empirical difference from accepted physics.

**26B · Two local requirements for light, 28 December 2026.** [Explanation, proofs and limits](light.md) · [Search and comparison from 2d1c862](light-protocol.md) · [Figure](light.png).

* **Prior and conditional results.** Gaier–Yngvason Eqs. 1–3 and Hui et al. Eqs. 2.4–2.5 give the polynomial and support precedents. Two ordinary Maxwell helicities with positive mode weights and spacelike field commutation permit a nonnegative polynomial in signed wave number. A finite-derivative quadratic time generator in those same fields forces a common constant. Its absolute value, the oscillator algebra and the conversion into one record remain inputs. No claim of priority.
* **Failures.** Causality alone does not suffice. A local derivative filter can match any finite set of positive readings. A sharp cutoff can mimic nonlocality. Vacuum noise and response are separate. [Slab calculations](light.py) · [Slabs](light-slabs.csv) · [Refinements](light-checks.csv) · [Profiles](light-profile.csv) · [3D mode calculations](light_modes.py) · [Mode checks](light-modes.csv) · [Finite fit](light-fit.csv) · [Figure code](light_plot.py).
* **Check and limits.** Seed 260002. Opposite displacements in an emulator give 0.08825 vacuum standard deviations of change for the intentionally nonlocal weights. The calibrated design calls for 7,552 launches per setting. No physical data, no advantage over ordinary field theory and no derivation of a unique click.

**26C · Loading a wave source, 28 December 2026.** [Reader explanation and circuit proof](source.md) · [Photon cost theorem](source-cost.md) · [Originality and frozen tests from f79599b](source-protocol.md) · [Figure](source.png).

* **Conditional results for review.** Gough Eqs. 13–15, 21–22 give the boundary dynamics. Bader et al. Fig. 4 treats finite cavity pulses. Varvelis et al. preprint Eqs. 34 and 37 give the voltage-area condition and photon integral. At fixed duration, removing the constant input direction typically changes the optimal short-time energy from linear to cubic. A delayed correction trades energy against duration. The least coherent photon cost grows logarithmically in inverse relative shortfall with a sharp leading coefficient. Exact half-period ties avoid this cost. Priority open.
* **Checks.** [Kirchhoff evolution and step inputs](source.py) · [Loading](source-loading.csv) · [Ports](source-port.csv) · [Refinement](source-checks.csv) · [Timing exception and numerical failure](source-exceptions.csv) · [Short deadlines](source-short.csv) · [Waveforms](source-pulses.csv) · [Scattering](source-scatter.csv). [Photon code](source_cost.py) · [Cost](source-cost.csv) · [Photon integral checks](source-refine.csv) · [Missed frequencies](source-infrared.csv) · [Vacuum divergence](source-vacuum.csv) · [Plot](source_plot.py).
* **Decision.** Coherent excess and classical circuit energies agree. Doubled voltage quadruples the stored signal. A proposed two-waveform power test uses 5,478 launches per setting, simultaneous absolute tolerance 0.03 conditional on calibration. No irreversible event or action scale follows. Deterministic tolerances $10^{-9}$ for circuit evolution, $10^{-5}$ for voltage bins and $10^{-6}$ for cost quadratures. The half-period check uses 60 digits after a small positive difference was missed by a threshold.

**26D · One-photon loading, 28 December 2026.** [Proof, replay and homodyne comparison](photon.md) · [Prior work and frozen test from 7a2bba8](photon-protocol.md) · [Figure](photon.png).

* **Conditional bound.** Yamamoto and James Eq. 14 is a white-noise memory result. Tsang Eq. 17 treats a band-limited free energy density. The present exact circuit and positive-frequency, fixed-mean input give 87.7294% at mean resonance for damping ratio 0.4. The energy-independent ceiling is 90.2623%, approached as the mean energy vanishes. An apparent equality in a weak-coupling control needed [higher precision](photon-precision.csv). Priority open.
* **Checks.** [Continuum code](photon.py) · [Optima](photon-optima.csv) · [Limits](photon-limits.csv) · [Curve](photon-envelope.csv) · [Spectral target](photon-wave.csv) · [High precision](photon_precision.py) · [Independent code](photon_check.py) · [Constrained bins](photon-independent.csv) · [Time evolution](photon-replay.csv) · [Waveforms](photon-trace.csv) · [Homodyne](photon-meter.csv) · [Plot](photon_plot.py). No random inputs. Continuum identities and replay at $10^{-8}$, independent optimization target $10^{-5}$.
* **Decision.** Averaging two orthogonal classical phases gives the photon mean curve. A different bounded statistic distinguishes the specified preparations for a calibrated receiver in 5,478 launches per setting with simultaneous tolerance 0.05. This is standard quantum optics, with no data taken. The stored fraction is not a click probability.

**26E · A local detector and the vacuum, 28 December 2026.** [Explanation and experimental limits](local.md) · [Conditional proof](local-proof.md) · [Prior work and protocol from 49c6318](local-protocol.md) · [Figure](local.png).

* **Prior and conditional results.** Falcone and Conti Eq. 8 bound a local detector with an exterior approximant. Lashkari Eqs. 101–102 give conformal moments for a current excitation. For the specified incoming photon and one chiral interval the best hit probability at vacuum probability $d$ scales as $K_\alpha d^\alpha\log(1/d)$, with $\alpha$ the inaccessible angular fraction. One local packet counter attains the leading coefficient. Originality unresolved. The model assumes the quantum field, probability law and ideal effects.
* **Checks.** [Solver](local.py) · [Finite bounds](local-data.csv) · [Integral accuracy](local-accuracy.csv) · [Interval transform](local-modes.csv) · [Explicit number states](local-count.csv) · [Elementary check](local_check.py) · [Gate counts](local-gates.csv) · [Plot code](local_plot.py). Deterministic. Absolute $10^{-8}$ and relative $10^{-7}$ checks per protocol. A failed factor of two and coarse truncations are recorded.
* **Proposal.** At radius one pulse time and $d=10^{-4}$ the best local hit rate lies between 5.7% and 9.9%. With the specified bias budget and 40,986 independent trials of each state, zero vacuum clicks and at least 4,219 photon hits reject the calibrated comparison. A detection gate cannot use the rest of the pulse. No physical implementation, laboratory trials or departure from quantum theory established.

**26F · Fixed wave inputs, 28 December 2026.** [Explanation and proposed comparison](fixed.md) · [All-effects proof](fixed-proof.md) · [Screen and test plan from 0e5ef14](fixed-protocol.md) · [Figure](fixed.png).

* **Conditional result.** Grimmer et al. after Eq. 26 allow changing local modes. Bruschi et al. Eqs. 15–16 and Barnett et al. Fig. 4 supply the underlying state comparisons. For fixed finite canonical inputs the best one-photon hit probability scales as $K d\log(1/d)$ for nonzero overlap. The exact coefficient is a squared radius. Even growing families need a sufficiently quiet normal mode to approach 26E. This assumes ordinary quantum theory and an arbitrary readout. The energy cost of realizing the mode is open.
* **Checks.** [Profiles](fixed.py) · [Input table](fixed-inputs.csv) · [Refinement](fixed-smears.csv) · [Decision code](fixed_read.py) · [Rates](fixed-efficiency.csv) · [Level cutoffs](fixed-resolution.csv) · [Effect](fixed-effect.csv) · [Checks](fixed_checks.py) · [Two-mode test](fixed-two.csv) · [Failures](fixed-controls.csv) · [Gate counts](fixed-gates.csv) · [Figure code](fixed_plot.py). Deterministic. Input moment and primary probability targets $10^{-7}$, reduced states $10^{-9}$.
* **Decision.** At $d=10^{-4}$ the chosen pair predicts 18.27 signal hits per 10,000 using phases and 15.27 using levels alone. The 20-million-gate design per preparation rejects the calibrated number-only model under the specified counts. A phase reversal and an eight-level ceiling are failure controls. No field detector built and no physical data.

**26G · Frequency cost of vacuum purity, 28 December 2026.** [Explanation, test and limitations](quiet.md) · [Proof and validation](quiet-proof.md) · [Screen and protocol from ccb9f92](quiet-protocol.md) · [Figure](quiet.png).

* **Conditional proof.** Braunstein and Wang Prop. 1 and the Tomita relation give the leading inequality. Kiukas et al. Eq. 6 use the Airy variational principle in an arrival-time problem. For the chiral mode count budget $\exp(-2\pi a)$ the least radius times mean creation frequency is $2a+2.94583074\ldots a^{1/3}+o(a^{1/3})$. A finite bound and matching asymptotic construction survive asymmetric tails and canonical balancing. The estimate is on field frequency content. Switching work, a useful photon overlap, irreversible records and priority remain open.
* **Checks.** [Wave solver](quiet.py) · [Profiles](quiet-profiles.csv) · [Refinements](quiet-refinement.csv) · [Squeezes](quiet-polynomial.csv) · [Edge solver](quiet_edge.py) · [Eigenvalues](quiet-eigen.csv) · [Trials](quiet-edge.csv) · [Figure](quiet_plot.py). Deterministic. Targets $10^{-6}$ absolute on measured moments, $10^{-5}$ relative on primary noise and $10^{-4}$ on the eigenvalue.
* **Calibration failure.** No pair meeting the [initial cap](quiet-gates.csv) found by the [finite search](quiet_gate.py). [Failed cases](quiet-feasibility.csv) and [reachable alternative](quiet-alternative.csv). The second gate count is a separate prospective design. No hardware or evidence of new physics.

**26H · Photon sensitivity at a frequency budget, 28 December 2026.** [Interpretation and experiment](sensitivity.md) · [Proof and numerical methods](sensitivity-proof.md) · [Screen and comparison from 5e176c8](sensitivity-protocol.md) · [Figure](sensitivity.png).

* **Correction and conditional result.** The positive interval-frequency mode in 26E has infinite physical mean creation frequency. The ideal measurement and probability theorem stand. Corso Thms. 1.3–1.6 and Akopyan on weighted boundary recovery are prior. With both signs in the interval coordinate, a single balanced counter at twice the leading minimum frequency budget retains 99.335% of the leading ideal rate for $\alpha=1/2$. Both rates vanish. No fixed multiplier retains all of it. Priority unresolved.
* **Checks.** [Limit and independent basis](sensitivity.py) · [Rates](sensitivity-limits.csv) · [Basis and two line-search stops](sensitivity-basis.csv) · [Tail](sensitivity-tail.csv) · [Finite checks](sensitivity_finite.py) · [Inputs](sensitivity-carriers.csv) · [Finite rates](sensitivity-profiles.csv) · [Frequency moments](sensitivity-physical.csv) · [Gate counts](sensitivity-gates.csv) · [Plot](sensitivity_plot.py). Deterministic. Limiting ratio check target 0.005, actual primary discrepancy below $4\times10^{-8}$.
* **Decision.** At $d=10^{-4}$ a five-component profile under the cap gives 5.322% photon hits. A simpler Gaussian needs a slightly larger cap. The separate four-rate proposal uses five million independent gates per rate. No device data, no accounting yet for external work, and no explanation of a unique recorded event.

**26I · Causal mode transfer, 28 December 2026.** [Explanation and experiment](receiver.md) · [Proof](receiver-proof.md) · [Screen and frozen tests from ba55cec](receiver-protocol.md) · [Figure](receiver.png).

* **Conditional proof and failure.** Lin Eq. 13, Nurdin et al. p. 8 and Kummer's equation supply prior dynamics and methods. A displacement-coupled oscillator requires forward rotation and a terminal line. Both 26H examples fail exact transfer with bounded controls. A matched cubic pulse gives 10% residual displacement for 1% residual area. Its vacuum work diverges as area to power $-2/7$ at fixed pulse and oscillator frequency. No claim of priority or universality.
* **Checks.** [Receiver](receiver.py) · [Rotation tests](receiver-filters.csv) · [Direct propagation](receiver-ode.csv) · [Covariances](receiver-noise.csv) · [Work solver](receiver_work.py) · [Work with failed full-grid estimates](receiver-work.csv) · [Independent integral](receiver-triangle.csv) · [Edge scaling](receiver-edge.csv) · [Figure](receiver_plot.py). Deterministic. Intact transfer and balance within $10^{-7}$. Total primary energy stable within 1% after excluding a folded spectral corner. The broken spring preserves area, fails transfer.
* **Decision.** A displacement test with 12,800 launches per coordinate would test this oscillator, assuming the stated calibration. No single record follows. No difference from conventional dynamics.

**26J · Approximate collection, 28 December 2026.** [Physical picture and test](approx.md) · [Proof](approx-proof.md) · [Prior work and comparison from f32abff](approx-protocol.md) · [Figure](approx.png).

* **Conditional proof.** Su and Ralph Eq. 9 uses the singular clock. Zero spacing and Xin et al. p. 2 on quarter-period squeezing are prior. At fixed residual area, $\log(1/E_*)\sim(\sigma^2/2)\log^2\Lambda$ for both 26H targets. Positive springs and bounded net endpoint work suffice. The construction uses instantaneous jumps and large temporary energy. No priority or laboratory claim.
* **Checks.** [Independent rates and ODE](approx.py) · [All rates](approx-rates.csv) · [ODE errors](approx-ode.csv) · [Calibration code](approx_control.py) · [Signs](approx-certificates.csv) · [Control accuracy](approx-synthesis.csv) · [Schedules](approx-switches.csv) · [Energy estimates](approx_work.py) · [Bounds](approx-work.csv) · [Plot](approx_plot.py). Deterministic. Rate agreement target $10^{-5}$, actual maximum discrepancy below $7\times10^{-10}$. Fixed the full Gaussian norm and added assertions.
* **Decision.** At taper start 4 the mixed profile misses the vacuum budget. Omitting the final transform in single4 raises the predicted vacuum rate to 84.64%. The 1,400-launch comparison per setting tests calibration only. The assumed number projection remains unexplained.

**26K · Finite vacuum probe, 28 December 2026.** [Reader note and proposed check](probe.md) · [Proof](probe-proof.md) · [Search and commitments from 4efca14](probe-protocol.md) · [Figure](probe.png).

* **Conditional theorem.** Oi et al. Eq. 3 and Fong and Lau Eq. 60 already address vacuum and modular measurements with different operations. For one continuously driven probe with exact number-linear detuning, one full period is necessary and sufficient on the whole ladder. A positive real pulse attains it. A single regular pulse changes occupied phases. A copied label and coherent reversal restore them. No derivation of quantized deposits, irreversible outcomes or priority.
* **Checks.** [Design](probe.py) · [Pulse values](probe-pulses.csv) · [Filter checks](probe-design.csv) · [Scan](probe-errors.csv) · [Samples](probe-samples.csv) · [Independent propagation](probe_check.py) · [ODE](probe-ode.csv) · [Fluence](probe-energy.csv) · [Echo](probe-echo.csv) · [Broken controls](probe-controls.csv) · [Detector statistics](probe_rates.py) · [Sector weights](probe-number.csv) · [Rates](probe-rates.csv) · [Plot](probe_plot.py). Deterministic. The ODE check beats the $10^{-7}$ target. The limiting fluence is about 0.406055. Finite rotations alone have high-occupation aliases.
* **Decision.** A parity readout misses all two-excitation cases while nearly reproducing the previous one-photon rate. Proposed six-rate check with 1,713 launches per setting. The action stays in the oscillator. The probe draws energy from the controls. Next examine why an integer ladder was available at all.

**26L · Reconstructing an oscillator ladder, 28 December 2026.** [Reader note and diagnostic](ladder.md) · [Proof](ladder-proof.md) · [Screen and fixed tests from c9ccccc](ladder-protocol.md) · [Figure](ladder.png).

* **Conditional reconstruction.** Chefles et al. properties 1–3 and Marwah and Lütkenhaus Thm. 1 cover Gram methods. Cuesta Thm. 7 assumes bosonic modes. Two vacuum families and one fixed active ratio on a lossless splitter plus a lower-bounded phase clock force the coherent overlap kernel on the prepared span. One weak splitter suffices with a true vacuum tangent. Assumes Hilbert rays, product preparations and the quantum probability rule. Numerical action scale and individual event selection remain open.
* **Failures and checks.** Four clock samples can miss winding five. Winding nine passes a quarter-turn splitter comparison too. No uniform finite-setting stability for unbounded windings. [Propagation and spectra](ladder.py) · [Splitter tests](ladder-split.csv) · [Grid failure](ladder-grid.csv) · [Clock weights](ladder-weights.csv) · [Aliases](ladder-alias.csv) · [Plot](ladder_plot.py). Deterministic, $10^{-8}$ comparison target. The omitted-port ray law is independent. Whether the two remaining families force the kernel without a tangent is open.
* **Proposal.** Use 9,738 vacuum and 38,952 signed trials with calibrated phase control and resolution to test the first weight. No empirical evidence or priority claim. Next separate the clock spectrum from measured energy.

**26M · A meter for one turn, 28 December 2026.** [Reader explanation](energy.md) · [Prior work and frozen plan from ff7f61c](energy-protocol.md) · [Proof, independent checks and rejection rules](energy-proof.md) · [Figure](energy.png).

* **Conditional proof and counterexample.** Independent splitting forces a sum of single-step responses on the reconstructed span. All closed conversions still allow gamma fluctuations with the right mean. One scale comparison and conversion balance on a pulse constrain the scatter even with unknown higher conversions. A sufficient network propagates an exact calibration. The numerical unit, device assumptions and origin of one event remain open. Smirnov Eq. 5, Harper et al. Thm. 1 and Alsmeyer–Mallein Remark 1.3 cover core mathematical ingredients.
* **Reproduction.** [Propagation and sampling](energy.py) · [Figure code](energy_plot.py) · [Sector probabilities](energy-sectors.csv) · [Refinement and controls](energy-data.csv) · [Quadrature](energy-integrals.csv) · [Link ranks](energy-network.csv) · [Pulse samples summarized](energy-sample.csv) · [Intervals](energy-tests.csv). Seed 261300, $2\times10^{-11}$ numerical tolerance, 200,000 launches per setting and simultaneous 99% intervals with assumed bias 0.001 per mean. The noisy meter passes conversion and fails scaling in simulation. No empirical departure. Common gain drift defeats the inference. The direct two-score estimate is simpler for scatter alone.

**26N · Storage and a completed choice, 28 December 2026.** [Explanation](choice.md) · [Originality and protocol from 5fba432](choice-protocol.md) · [Proof and audit](choice-proof.md) · [Figure](choice.png).

* **Conditional bound.** Joint measurement theory already constrains any ordinary classical label produced by a quantum instrument. A sharp contrast ceiling follows using the active fraction and a sum of opposite-direction calibration rates. It permits arbitrary quantum information inside each label and an unrestricted bypass. For three receivers it improves on the best single-pair affinity in Kiukas et al. Prop. 1. An extra copy of the preparation setting invalidates the test.
* **Numerics and limits.** [Exchange code](choice.py) · [Plot](choice_plot.py) · [49 cases](choice-data.csv) · [Angular refinement](choice-axes.csv) · [Broken controls](choice-failures.csv) · [Rates](choice-rates.csv) · [Decisions](choice-decision.csv). Tolerance $10^{-11}$ after correcting a documented rank-one roundoff failure. Simultaneous 99% design, seed 261400 and 0.002 assumed bias per rate. Simulated lower contrast 0.7752 exceeds upper ceiling 0.4280. Ordinary unitary storage predicts the excess. No physical observation, empirical advantage or exclusion of an unreadable hidden variable.

**Replay through 26N, 28 December 2026 UTC.** The 44 commands for field calculations and plots below ran on a fresh export of the Git index with one OpenBLAS thread. SHA-256 matched all 95 field tables and 14 figures. Local link checks and the [routing verifier](../PhaseRouting/FollowUp/verify.py) passed on 179,200 joint rows, 24 summaries and 36 canonical cases. This checks reproducibility in this environment. It supplies no independent experimental data.

**26O · Monitoring and time, 28 December 2026.** [Reader account](watch.md) · [Search and frozen comparisons from d1cef5b](watch-protocol.md) · [Derivation and rejection design](watch-proof.md) · [Figure](watch.png).

* **Conditional result.** Given diagonal quantum probes, a continuous inferred path probability and a coherence guarantee after every history, a Brownian likelihood clock bounds all first exits and all binary decisions on the record. Compare Wiseman and Ralph Eq. 16, Clerk et al. Eq. 12 and Shepp et al. Eq. 2. Finite confidence shifts the reported statistics. Quantum probabilities for entire strings are assumed. A single probe or a projective jump defeats the continuity premise. A fair walk in the amplitude angle gives the wrong answer.
* **Checks.** [Probe and stopping code](watch.py) · [Plot](watch_plot.py) · [Branch trees](watch-tree.csv) · [Refinement](watch-chain.csv) · [Integration](watch-quadrature.csv) · [Counts](watch-sample.csv) · [Variants](watch-control.csv). Seed 261500, plot seed 261501. Aligned finest-grid errors below 0.001, normalization below $10^{-10}$. Nonaligned thresholds retained with a separate overshoot check. A conditional upper budget of half a decay time limits a two-rate contrast to 68.27 points. No hardware test or difference from ordinary quantum mechanics.

**26P · Hidden deadlines, 28 December 2026.** [Explanation](deadline.md) · [Literature and frozen comparison from 61fac2c](deadline-protocol.md) · [Proof and numerical audit](deadline-proof.md) · [Figure](deadline.png).

* **Counterexample and identification.** Brody and Hughston Eq. 2 and McNeil and Nešlehová Example 3.2 supply the core mechanisms. Independent schedules can produce exact exponential dephasing with finite certainty through a singularity. Any predetermined finite grid of system interventions can be fooled. Exact agreement on all dyadic restart cells forces a deterministic rate in this schedule class. A strength cap gives a finite-error version. No hardware realization of an infinite strength.
* **Data.** [Simulation](deadline.py) · [Plot](deadline_plot.py) · [Held-out ages, powers and caps](deadline-controls.csv) · [Timetables](deadline-grid.csv) · [Calibration errors](deadline-calibration.csv) · [Counts](deadline-rates.csv) · [Decision](deadline-test.csv). Checks below $10^{-9}$, seed 261600. The simulation found an aged-minus-fresh difference of 0.04185 with simultaneous 99% radius 0.01495. A strength cap removes exact certainty while retaining the signal. A restart difference alone identifies no collapse mechanism.

**26Q · Adaptive evidence, 28 December 2026.** [Reader account](adaptive.md) · [Originality and frozen tests from 07fe2a5](adaptive-protocol.md) · [Proof and comparison](adaptive-proof.md) · [Figure](adaptive.png).

* **Conditional bounds.** The stopped random walk is known from Oreshkov and Brun, p. 2. Keeping the entire launch dephasing curve, adaptive measurement attains the abrupt binary contrast with finite mean integrated rate but necessarily infinite mean peak. A finite cap forces an inverse-cap gap up to constants. No derivation of the path probability measure. A cap of two makes the proposed controller worse than constant monitoring.
* **Reproduction.** [Simulation](adaptive.py) · [Plot](adaptive_plot.py) · [Rate and peak limits](adaptive-cost.csv) · [Discrete checks](adaptive-steps.csv) · [Sample](adaptive-rates.csv) · [Decision](adaptive-decision.csv). Seed 261700. Killed heat kernel by two methods within $10^{-9}$. At fourfold cap the predicted contrast 0.71792 beats the 0.68269 independent Gaussian limit. Simulated lower limit 0.70078 at 99% including a provisional 0.002 bias per rate. Ordinary quantum feedback explains the effect.

**26R · Equal mixtures and whole records, 28 December 2026.** [Reader](chords.md) · [Screen and design from 70129a2](chords-protocol.md) · [Proof and controls](chords-proof.md) · [Figure](chords.png).

* **Conditional proof.** A private fair choice, indistinguishability of equal-midpoint mixtures and a calibrated sharp terminal path force every binary-path history law to be the intensity-weighted mixture of the two pole laws. No phase blindness required. MacGregor Theorem 2.6 already gives the simpler axial scalar argument. Ordinary quantum effects give the ideal result directly. Neither route supplies the existence of events.
* **Finite test.** [Code](chords.py) · [Held-out inputs](chords-errors.csv) · [Depth failures](chords-depth.csv) · [Settings](chords-settings.csv) · [Counts](chords-counts.csv) · [Test](chords-test.csv) · [Plot](chords_plot.py). Agreement of two fair bits can shift by about five points under either 0.25% label error or a nonlinear control with small midpoint defects. Reject the joint ideal assumptions only for the specified comparison beyond the error budget. The three-input counts do not certify the premise for all history events.

**26S · A single rigid square, 28 December 2026.** [Reader](square.md) · [Search and comparison frozen from 130f98f](square-protocol.md) · [Proof](square-proof.md) · [Figure](square.png).

* **Conditional theorem.** On the pure two-path sphere, every rotation of one private equal-mixture square suffices for affine event laws with measurability, except for squared heights 0, 1/7, 1/3 and 1. The fifth-degree exception is the tetrahedral cancellation in Caves et al. Eq. 4.17. Best worst-case mean square sensitivity 0.30923888 at squared height 0.23584166. [Rational certificate](square_certificate.py) · [Root](square-optimum.csv) · [Global cover](square-cover.csv) · [Low degrees](square-spectrum.csv).
* **Independent checks.** [Code](square.py) · [Quadrature and rotations](square-checks.csv) · [Failures](square-controls.csv) · [Scan](square-scan.csv) · [Plot](square_plot.py). [Synthetic trials](square-counts.csv) expose the fifth-degree control at the chosen height under the stated simultaneous 99% band. The usual quantum prediction gives zero difference. A finite pass cannot certify the full continuum. The mixture premise and presence of an event remain assumptions.

**26T · Does the source have to supply a fair coin? 28 December 2026.** [Reader](steering.md) · [Screen and test from 76005eb](steering-protocol.md) · [Proof](steering-proof.md) · [Figure](steering.png).

* **Conditional result.** A paired half turn cancels unknown tag weights for one partially entangled source and two bases, given no dependence of either marginal on distant settings and an explicit conditional preparation law. Cavendish Theorem 1 and SMQC already connect no-signalling to quantum measurement probabilities with different assumptions. [Three countermodels](steering-failures.csv) isolate each independent premise. No-signalling alone fails.
* **Cost and checks.** [Solver](steering.py) · [4,285 optimization cases](steering-lp.csv) · [Numerical checks](steering-checks.csv) · [Counts](steering-counts.csv) · [Test](steering-test.csv) · [Plot](steering_plot.py). For the 26S fifth-degree alternative, arbitrary outcome-dependent erasure can hide the discrepancy starting at 11.95% missing tags. The independent-erasure simulation rejects a specified independent tag sampler under the simultaneous 99% budget. No evidence against standard quantum mechanics.

**Replay through 26T, 28 December 2026 UTC.** On a clean export of the Git index, the first 55 calculations and plots through 26S reproduced all 140 CSV and PNG files byte for byte. The baseline verifier checked 179,200 joint rows, 24 summaries and 36 canonical cases. A separate clean export reran the two 26T scripts and reproduced its five tables and figure byte for byte. Local links passed. These checks exercise the stored models. They do not verify physical premises or experimental outcomes.

**26U · What does a perfect check establish? 28 December 2026.** [Reader](verify.md) · [Screen and design from 5717fe2](verify-protocol.md) · [Proof and count test](verify-proof.md) · [Figure](verify.png).

* **Counterexample.** Wilce's sharpness and the zero gap in Zhu and Hayashi Eq. 1 identify the issue. Three aligned votes and one vote plus a singlet pass the same alignment test. A turn gives 89.6% versus 80% with no distant dependence of either marginal. [Full patterns](verify-patterns.csv) · [Conditional comparison](verify-counts.csv).
* **Conditional bounds.** The maximum gap is about 9.62 percentage points for this pair of curves, 38.49 points for arbitrary axially invariant perfect passers, 86.60 for all perfect passers of this test, up to rounding. [Tensor and spectral solver](verify.py) · [Checks](verify-checks.csv) · [Angles](verify-angles.csv) · [Plot](verify_plot.py). Synthetic primary comparison narrowly exceeds its 99% simultaneous band. Both readings are ordinary quantum predictions.

**26V · Four different angle laws, 28 December 2026.** [Reader](axes.md) · [Screen and design from 3b658c2](axes-protocol.md) · [Proof](axes-proof.md) · [Figure](axes.png).

* **Conditional result.** Keep one source and two tag bases. Endpoints, marginal independence and individual axial laws force common tagged record weights at the selected height. No equality with directly prepared waves is needed. Caves et al. Eqs. 4.9–4.11 give the rotation method for one function. [Six-axis check per pair](axes-settings.csv) · [Rational bounds](axes-certificate.csv) · [Angular modes](axes-gram.csv).
* **Counterexamples and checks.** Nonlinear angle laws pass at squared heights 1/7 and 1/3 under the stated assumptions. A non-axial control preserves both marginals and matched endpoints. [Code](axes.py) · [Joint comparisons](axes-comparison.csv) · [Counts](axes-counts.csv) · [Test](axes-test.csv) · [Plot](axes_plot.py). The primary joint contrast rejects equal-angle response for that toy control. An actual realization and direct preparation equivalence do not follow.

**26W · One channel and an odd majority, 28 December 2026.** [Reader](majority.md) · [Screen from 978ebd0](majority-protocol.md) · [Proof](majority-proof.md) · [Figure](majority.png).

* **Conditional quantum theorem.** At a nonzero interior height, four perfect tests force any fixed deterministic qubit channel followed by collective odd-spin majority to act as one spin for that readout. D'Ariano and Macchiavello Eqs. 23–25 use the related weight shift for continuous phase covariance. Here discrete support and normalization suffice. [Sector test](majority-sectors.csv) · [Full tensor test](majority-full.csv) · [Code](majority.py) · [Plot](majority_plot.py).
* **Failures.** Five spins at height zero give a [30.13-point conditional gap](majority-five.csv). [All launches](majority-counts.csv) · [Primary interval](majority-test.csv). With an unbounded number of spins even [ignoring the input](majority-size.csv) can pass to arbitrary precision at the original height. At three spins the [certified gap](majority-gap.csv) gives a square-root bound, with the [power necessary](majority-small.csv). All of this uses standard quantum theory.

**26X · A size-independent calibration, 28 December 2026.** [Physical picture](sphere.md) · [Protocol from 3d4e0c4](sphere-protocol.md) · [Proof](sphere-proof.md) · [Figure](sphere.png).

* **Conditional sharp bound.** With one trusted singlet, a fixed quantum channel and an odd majority, [81 weighted axes](sphere-axes.csv) detect at least one sixth of the weight outside ideal spin-half transmission in the mean. An invariant three-spin channel saturates every matched-axis scheme. Chen, Li and Zhu Theorem 3 treats bounded spin with a different projector. [Polynomial](sphere-polynomial.csv) · [Rational inequalities](sphere-certificate.csv) · [Failed orders](sphere-attempts.csv) · [Code](sphere_certificate.py).
* **Checks and cost.** A [25-axis failure](sphere-gaps.csv) is physically attainable. Both poles require additional preparations. [Sign counts](sphere-by-axis.csv) · [Two upper limits](sphere-counts.csv) · [Crossed axes](sphere-local.csv) · [Matrix and simulation code](sphere.py) · [Plot](sphere_plot.py). Seed 262400. The ideal simulation excludes 10% outside weight at simultaneous 99% confidence with an assumed 0.001 bias budget. This is a calibration within quantum mechanics.

**26Y · Error on one new measurement, 28 December 2026.** [Reader](event.md) · [Screen from cda03fc](event-protocol.md) · [Proof](event-proof.md) · [Figure](event.png).

* **Conditional sharp bound.** In the 26X model up to 0.25258% matched error $e$, the largest shift in any one sign probability is at most $\sqrt{3e/2}$. The unitary case of Kueng et al. Theorem 2 already reaches this. Here it remains extremal with arbitrary quantum channels into odd collective receivers. [Damping and higher-spin failures at larger errors](event-models.csv) · [160 random channels, seed 262500](event-holdouts.csv) · [Code](event.py) · [Figure script](event_plot.py).
* **Precision failure.** [Simulated checks](event-counts.csv) with seed 262501 exclude a five-point change for the ideal receiver. The rotated one misses the precision target despite a true four-point error. [Zero rounding check](event-zero.csv) · [Prospective power](event-power.csv). Four statements, 99% family coverage, 0.0002 bias per rate. No independent origin of the quantum probability law or measured difference.

## Reproduction

From a clean checkout with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and mpmath 1.3.0. Region checks are deterministic. The light mode check uses the seed recorded above. Keep assertions enabled. Absolute thresholds $10^{-9}$ on kernels and $10^{-11}$ on Fock and mode tests. Bitwise output can depend on the libraries.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r Matter/requirements.txt
export OPENBLAS_NUM_THREADS=1
python3 -B Fields/regions.py
python3 -B Fields/sign.py
python3 -B Fields/sign_plot.py
python3 -B Fields/light.py
python3 -B Fields/light_modes.py
python3 -B Fields/light_plot.py
python3 -B Fields/source.py
python3 -B Fields/source_cost.py
python3 -B Fields/source_plot.py
python3 -B Fields/photon.py
python3 -B Fields/photon_check.py
python3 -B Fields/photon_precision.py
python3 -B Fields/photon_plot.py
python3 -B Fields/local.py
python3 -B Fields/local_check.py
python3 -B Fields/local_plot.py
python3 -B Fields/fixed.py
python3 -B Fields/fixed_read.py
python3 -B Fields/fixed_checks.py
python3 -B Fields/fixed_plot.py
python3 -B Fields/quiet.py
python3 -B Fields/quiet_edge.py
python3 -B Fields/quiet_gate.py
python3 -B Fields/quiet_plot.py
python3 -B Fields/sensitivity.py
python3 -B Fields/sensitivity_finite.py
python3 -B Fields/sensitivity_plot.py
python3 -B Fields/receiver.py
python3 -B Fields/receiver_work.py
python3 -B Fields/receiver_plot.py
python3 -B Fields/approx.py
python3 -B Fields/approx_control.py
python3 -B Fields/approx_work.py
python3 -B Fields/approx_plot.py
python3 -B Fields/probe.py
python3 -B Fields/probe_check.py
python3 -B Fields/probe_rates.py
python3 -B Fields/probe_plot.py
python3 -B Fields/ladder.py
python3 -B Fields/ladder_plot.py
python3 -B Fields/energy.py
python3 -B Fields/energy_plot.py
python3 -B Fields/choice.py
python3 -B Fields/choice_plot.py
python3 -B Fields/watch.py
python3 -B Fields/watch_plot.py
python3 -B Fields/deadline.py
python3 -B Fields/deadline_plot.py
python3 -B Fields/adaptive.py
python3 -B Fields/adaptive_plot.py
python3 -B Fields/chords.py
python3 -B Fields/chords_plot.py
python3 -B Fields/square_certificate.py
python3 -B Fields/square.py
python3 -B Fields/square_plot.py
python3 -B Fields/steering.py
python3 -B Fields/steering_plot.py
python3 -B Fields/verify.py
python3 -B Fields/verify_plot.py
python3 -B Fields/axes.py
python3 -B Fields/axes_plot.py
python3 -B Fields/majority.py
python3 -B Fields/majority_plot.py
python3 -B Fields/sphere_certificate.py
python3 -B Fields/sphere.py
python3 -B Fields/sphere_plot.py
python3 -B Fields/event.py
python3 -B Fields/event_plot.py
git diff --stat -- Fields
~~~

**Next step.** Return to the propagation question in Note 27A. Compare free-end minimization of a positive cost on complete wave histories with ordinary coherent evolution. The maximal interval of the Note 26Y bound remains open.
