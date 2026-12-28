# 28A · Can the final count tell which receiver gained one step?

[Project plan](../RESEARCH_PLAN.md) · [Why this comparison](protocol.md) · [Derivation](proof.md) · [Experiment and checks](test.md) · [Code](check.py)

**[Summary and next step](#what-to-retain)** · **Continue to [28B · Ordinary oscillators](bright.md) · [28C · A growing record](urn.md) · [28D · Coherent times](when.md) · [28E · Three launches](train.md) · [28F · Whole pulse trains](support.md) · [28G · A robust test](robust.md) · [28H · Boundary interference](boundary.md) · [28I · Hidden phase](hidden.md) · [28J · The frequency sweep](sweep.md).**

A source has one step of action to give. Two receivers already share one other step. When the signal arrives, the receivers together can finish with two. Does counting the final steps tell us where the new one went?

Sometimes it does. Two steps on the left and none on the right identify the left port. **One in each receiver is ambiguous.** Either the left started empty and gained the step, or the right did. The new observation is a final total. Calling it a change requires knowledge of the starting point.

![The two possible transfers give overlapping final counts. Recombination shows an interference fringe. Coherent measurements can resolve the receiving port better than counting alone.](recoil.png)

## The simplest worked example

Prepare an equal *coherent* superposition of the two possible starting arrangements. This means their relative phase can be controlled. Tune the two links of [the original sweep](../PhaseRouting/README.md) to a tie. On runs used to check the receiving port, read the intermediary at the turn and separately ask a second instrument to infer that reading from just the two receivers. For the two active alternatives the possible final counts are

| Final counts, left and right | Given a left transfer | Given a right transfer |
|---|---:|---:|
| 0, 2 | 0 | 1/2 |
| 1, 1 | 1/2 | 1/2 |
| 2, 0 | 1/2 | 0 |

Half the time the numbers settle the question. On the other half a guess succeeds half the time. Overall success is **75%**. A coherent measurement that mixes the three final arrangements before reading them can reach **93.3%**. That improvement uses a different instrument on exactly the same states. It does not establish a hidden path when no path measurement is performed.

On separate runs, leave the intermediary unmeasured. Change the relative phase and attempt the prescribed reset. In the complete-transfer limit its central return probability ranges from **25% to 75%**. In the [finite sweep](sweep.csv) the source retains its step on about 7.54 launches per million. These are predicted probabilities. The [proposed test](test.md) counts those launches too. If we measure the individual starting counts first, the fringe disappears. We can then identify which count changed.

## What changed from the original hypothesis?

The [classical model](../PhaseRouting/README.md) has continuous deposits. At a tie, about half the available action goes to each port on the same run. With the same programmed column dynamics, an added **quantum ladder** and a specially designed coupling, a measurement from known initial occupations gives one whole step at one receiver or no transfer. The same two fractions now describe averages. The mean alone cannot distinguish these statements about single trials.

A useful geometric explanation survives. Draw one row of square roots of the starting probabilities and shift a copy sideways by one place. Where the **probabilities** differ, counts can tell the two alternatives apart. Where the **amplitudes** overlap, interference can survive. The [finite-size theorem](proof.md#the-sharp-counting-limit) gives the exact best compromise from one small matrix, even when the probabilities have several peaks. Its two endpoints and the general interference bound have [earlier precedents](protocol.md).

The price is substantial. We supplied a discrete spectrum, a source level, equal transition amplitudes across a ladder, coherent preparation, a clocked control and the usual quantum probability rule. Ordinary oscillator raising operators already change the prediction. The calculation establishes no universal action unit, microscopic selection mechanism, irreversible mark or departure from quantum mechanics. The geometric shortcut helps with the optimization. The conventional two-state calculation is shorter for the worked example.

## Reproduction and record

28 December 2026 UTC · [Baseline 110d97e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/110d97e3bd4168fb141c98c6126d9e97a0088a87) · [Frozen comparison 9d81d3f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9d81d3f5e9c87739de9d2e19dcd728a2903c518e)

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B Recoil/check.py
python3 -B Recoil/plot.py
~~~

For an isolated byte comparison run <code>python3 -B Recoil/verify.py</code> from the repository root. [Verifier](verify.py).

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No random draws. [Sweep summary](sweep.csv) · [Every sector probability](sector.csv) · [Convergence](convergence.csv) · [All decision-rule optima](rules.csv) · [Curves](curve.csv) · [Adverse preparations](probes.csv) · [Two readers](operators.csv) · [All primary outcomes](readout.csv) · [Figure source](plot.py).

**Status.** Conditional theorem for a specified quantum comparison. Negative result for deriving the payment from the classical phase alone. Simulations and a proposed circuit test only. The next physical question is whether the same transfer statistics require carefully equalized transition strengths. Start by replacing the numerical control with an analytic calculation of its occupation-dependent bright state and checking the original reset.

**Replay · 28 December 2026 UTC.** From [5c8076c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5c8076cdcde4352f904f8d006fcd7b399d76eeb0) the isolated verifier reproduced all eight tables and the figure byte for byte. The preceding [wave history replay](../WaveHistory/README.md) checked 157 tables, 26 figures and the original routing regressions. Local file links in the new notes and indexes were checked. No laboratory data were collected.

## 28B · Ordinary oscillators

28 December 2026 UTC · [Source 9cad5d9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9cad5d9e00bc80eced0dce64275620f5fdb34cd6) · [Frozen screen 22e1538](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/22e15380a1d8352e916894b4504e4a66b87d73f3) · [Closest result and search log](bright-protocol.md) · [Finding, derivation and test](bright.md) · [Data](bright-data.csv) · [Solver](bright.py) · [Plot](bright_plot.py)

The transition norm and bright state are established cloning theory, Fan et al. (14)–(15). A single calibration at fixed total storage reproduces transfer at all durations. It cannot restore the phase swing for one stored step. The counterexample survives arbitrary common retuning. Ordinary occupation can bias an equal-link tie. First test the central return difference, with no postselection. Level spacing and probabilities are assumed. The proposed test distinguishes apparatus models only. Next screen a series of launches into the same receivers and ask whether the old random-share premise is needed for their measurable record.

Run <code>python3 -B Recoil/bright.py</code> followed by <code>python3 -B Recoil/bright_plot.py</code> with the environment above. Deterministic. The $10^{-8}$ agreement target passed. The isolated replay reproduced nine tables and two figures byte for byte, including all 28A data.

## 28C · A growing record

28 December 2026 UTC · [Source 154c10a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/154c10a0dffcb817f3f6fa86561d828fb2e51505) · [Frozen comparison aa962ae](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa962aeef5d7e906d6e5879c746bad17bb6be2c2) · [Closest result and search log](urn-protocol.md) · [Finding, derivation and test](urn.md) · [Data](urn-data.csv) · [Solver](urn.py) · [Plot](urn_plot.py)

Kumar's Eq. (1), Shenoy H et al. (3) and Brzić et al. Theorem 2 already cover the urn, sequential additions and conjugated states. With recorded success flags we obtain the full finite pulse likelihood for history-dependent readings. The simpler model samples a common random direction. Its shares are uniform from vacuum. They cannot be certified as the old minimizing winner by any finite such record. A pre-existing direction remains unproved. The proposed XX versus XZ contrast challenges phase erasure and independent sampling, with no difference from the quantum comparator. Next keep the times of transfer coherent.

Run <code>python3 -B Recoil/urn.py</code> and <code>python3 -B Recoil/urn_plot.py</code> in the environment above. [Ten deterministic trees](urn-summary.csv), $10^{-8}$ tolerance, no seed. The isolated verifier reproduced 11 tables and three figures byte for byte.

## 28D · Coherent times

28 December 2026 UTC · [Source ad71c5e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ad71c5e588b6f899da9b4dc4daa9ddb2e050a697) · [Frozen comparison 2da358d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2da358de9a0c766a8a20de04535d3e31bd0e5452) · [Closest result and search log](when-protocol.md) · [Finding, derivation and test](when.md) · [Data](when-data.csv) · [Solver](when.py) · [Plot](when_plot.py)

Ghosh et al. (11)–(13) give the single-mode amplitudes. Chou et al. (4) gives the related coherence criterion. For an arbitrary number of symmetric ports we have an exact separability classification of two retained launch registers. Compare the second pulse at the initial total and one higher. Trace out the sources and the time fringe is lost. A single uncalibrated quadrature can also conceal it. The test probes separability within ordinary quantum physics. No action spacing or hidden path has been derived. Next test whether a longer record can hide entanglement from every pair.

Run <code>python3 -B Recoil/when.py</code> and <code>python3 -B Recoil/when_plot.py</code> with the same environment. No sampling, $10^{-8}$ tolerance. [Pulse scan](when-scan.csv). Replay reproduced 13 tables and four figures. Independent earlier regression checks reproduced 157 tables, 26 figures, 179,200 routing records, 24 summaries and 36 canonical cases. Baseline digests passed.

## 28E · Three launches

28 December 2026 UTC · [Source cc0baf7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cc0baf7202cd64a32baf4ced4e1233a403ea7599) · [Frozen comparison 30f26a1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/30f26a1a3aee3078253abd7ee60b59557797f270) · [Closest result and search log](train-protocol.md) · [Finding, derivation and test](train.md) · [Data](train-data.csv) · [Solver](train.py) · [Plot](train_plot.py)

Pair separability with joint entanglement is known, including Miklin et al. (5). The [follow-up analysis](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/133841cac637fc9ad5bdf35a50c44646cb615058) uses the symmetric support argument of Augusiak et al. to prove genuine tripartite entanglement for one ideal sequence with separable pairs. The fixed witness tests one cut only. Loss of coherence and measurement mismatch can hide the effect. This is still standard quantum dynamics. Next classify longer records and missing amplitudes.

Run <code>python3 -B Recoil/train.py</code>, <code>python3 -B Recoil/train_bounds.py</code> and <code>python3 -B Recoil/train_plot.py</code> with the same environment. No draws, $10^{-8}$ tolerance plus [integer bounds](train-bounds.csv). [Design scan](train-scan.csv) · [Analyzer](train-analyzer.csv) · [Fixed controls](train-fixed.csv) · [Scalar matrix](train-state.csv). All 19 tables and five figures replayed byte for byte.

## 28F · Whole pulse trains

28 December 2026 UTC · [Source 303a297](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/303a297a375c12e3733122d5bc0d85e28f4f4465) · [Frozen comparison af938bc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/af938bc0327634d55131ba70334f6108e81f97a4) · [Closest result and search log](support-protocol.md) · [Finding, derivation and test](support.md) · [Data](support-data.csv) · [Solver](support.py) · [Plot](support_plot.py)

[Arbitrary supports](support-proof.md) · [Exact test implementation](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ceaa70278262834da9a094ea954f5a258c9823f2) · [All three-bit patterns](support-three.csv) · [Repeated-pulse code](identical.py) · [Pulse cases](support-pulse.csv) · [Small-area code](weak.py) · [High-precision table](support-weak.csv).

Yu Theorem 1 and Berg and Christiansen (11)–(12) supply the symmetric moment criterion and the needed positive measure. Under a common direction the full separability problem reduces exactly to the temporal one. With identical pulses and all histories possible, the survival amplitudes must be geometric with nonincreasing magnitude. This is also sufficient. Weak pulses can violate the rule while a leading-order approximation passes it. The difference is arbitrarily fragile. A timing record or a mixed sector changes the problem. Use the [fixed 28E test](train.md) for a practical comparison, with the weaker one-cut null.

Run <code>python3 -B Recoil/support.py</code>, <code>python3 -B Recoil/identical.py</code>, <code>python3 -B Recoil/weak.py</code> and <code>python3 -B Recoil/support_plot.py</code> in the same environment plus SymPy 1.14.0 and mpmath 1.3.0. No random draws. Exact symbolic tests, independent partial transpose threshold $10^{-8}$ and 100 versus 150 digit calculations. Isolated replay reproduced all 23 tables and six figures.

## What to retain

For measured launches, one random direction and an occupation counter replace a growing state. If the times remain coherent, an additional quantum state of the possible times is essential to the calculation. Both statements follow from the ordinary stimulated interaction. Different detector matrix elements give different predictions. Repeated trials on persistent receivers are not the same preparation as fresh single-photon trials. None of these calculations supplies the initial unit of action, a reason for one irreversible record, or the original minimum-distance choice.

The most informative failure was the single retuning in [28B](bright.md). The shortest positive comparison is the [two-launch interference test](when.md). The [three-party example](train.md) originally needed an exact symmetry promise to go beyond a one-cut test. [28G](robust.md) replaces the earlier analyzer and proves a bound for any input. [28H](boundary.md) identifies which boundary records recover this score and which cannot. [28I](hidden.md) constructs a balanced preparation for the resonant oscillator. [28J](sweep.md) proves that this test cannot succeed with the original sweep shape. A negative score leaves the state's entanglement open.

## 28G · A robust three-party test

28 December 2026 UTC · [Source 58f4594](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/58f45946b374000b357364c90c27cc367a9ad422) · [Frozen comparison 39d4cae](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/39d4caeb6b65692a18733c426d3b07941201ceee) · [Closest result and search log](robust-protocol.md) · [Finding, derivation and test](robust.md) · [Data](robust-data.csv) · [Solver](robust.py) · [Plot](robust_plot.py)

[Pulse correction and fixed score](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5e504ec4bb7f9e8265c9e5c946723b73ac4a3981) · [Analytic proof](robust-proof.md) · [Counterexamples](robust-attack.csv) · [Sensitivity](robust-scan.csv) · [Optional design search](robust_design.py)

The method of Jungnitsch et al. (3)–(4) motivated an analytic witness with just three scores. Its biseparable ceiling is exact and needs no symmetry assumption for the input. It needs a calibrated joint measurement, including the zero- and three-transfer penalties. The initial design run used half the intended first area. That preparation is retained as a control. Actual data remain absent. The nominal effect after registration is .12128 against a .010 bias bound. Use 2,931 independent triples for the specified single test. If the only question is whether two launches can be entangled, 28D is far cheaper.

Run <code>python3 -B Recoil/robust.py</code> and <code>python3 -B Recoil/robust_plot.py</code> in the shared environment. Seed 281207 for adversarial products, absolute tolerance $10^{-8}$, 26 receiver tables and seven figures replayed byte for byte. The solver is optional. Next compare what a boundary storing counts and pair interference can reconstruct against what the joint analyzer measures.

## 28H · Boundary interference

28 December 2026 UTC · [Source 9a855c7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9a855c74015c60c40143e7fa56a64b5378f3c41a) · [Frozen comparison f5b051b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f5b051b91b39bb9997f16efa9cc871053520b9c4) · [Closest result and search log](boundary-protocol.md) · [Finding, derivation and test](boundary.md) · [Data](boundary-data.csv) · [Solver](boundary.py) · [Plot](boundary_plot.py)

[Reconstruction proof](boundary-proof.md) · [Range attained](boundary-range.csv) · [Stability](boundary-scan.csv) · [Stress tests](boundary-checks.csv) · [Optional optimization](boundary_sdp.py)

Pure W-state marginals were studied by Parashar and Rana (4). Mixed-state criteria and exchange effects are in the prior-work screen. For the 28E input, counts and pair fringes alone permit the 28G score to range from −.312201 to +.137323. One additional ideal antisymmetry check suffices at its observed early alignment. At balance the inverse can lose information even given all pair measurements. Our conservative pair protocol would take 194,948 ideal triples and fails with the previous flag calibration budget. Prefer 28G as a measurement. Screen whether the balanced ambiguity can be generated by the specified pulses.

Run <code>python3 -B Recoil/boundary.py</code> and <code>python3 -B Recoil/boundary_plot.py</code>. Seed 281208. Direct checks use $10^{-9}$, the reconstruction scan $10^{-8}$. Run <code>python3 -B Recoil/boundary_sdp.py</code> with the [optional 28G dependencies](robust.md) for the independent range calculation. Add <code>--solver SCS</code> for a second optimizer. Isolated core replay reproduced 30 tables and eight figures byte for byte.

## 28I · A phase hidden from every pair

28 December 2026 UTC · [Source 5604bd9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5604bd9d304f8f6eff873ad097a50819e1c03bef) · [Frozen comparison 500e5f2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/500e5f2d641d208376592195e547567488b37af6) · [Closest result and search log](hidden-protocol.md) · [Finding, derivation and test](hidden.md) · [Data](hidden-data.csv) · [Solver](hidden.py) · [Plot](hidden_plot.py)

[Proof](hidden-proof.md) · [Rational certificate](hidden_bounds.py) · [Bounds](hidden-bounds.csv) · [Search](hidden-search.csv) · [Phase](hidden-phase.csv) · [Sensitivity](hidden-errors.csv)

Shi et al., Examples pp. 2–3, already give a GHZ partner invisible to all proper marginals. Here different totals are incoherent. The literal 28H example fails by irrationality. With zero and three transfers retained, three resonant launches can hide a phase from every pair, even with all port labels. A signed exchange sees the fringe and the joint analyzer scores +.114983 or −.372918 after dephasing. A calibrated 4,520-triple comparison targets biseparability under the 28G loss assumptions. Exact pair equality is mathematical. A .98 relative link already breaks it. This is standard quantum dynamics with an assumed unit of action.

Run <code>python3 -B Recoil/hidden_bounds.py</code>, <code>python3 -B Recoil/hidden.py</code> and <code>python3 -B Recoil/hidden_plot.py</code> in the shared environment. Deterministic, no sampling. Pair and score checks $10^{-9}$, interval signs certified independently. Isolated core replay reproduced 35 tables and nine figures byte for byte. Next screen the role of the chirped phase in the specified sweep.

## 28J · The frequency sweep

28 December 2026 UTC · [Source e957c2b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e957c2be794f849b5324a5704d7a6853113926cc) · [Frozen comparison 80f3bef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/80f3befc28be39634394748c5fbb4b2ce7fb69c7) · [Closest result and search log](sweep-protocol.md) · [Finding, derivation and test](sweep.md) · [Data](sweep-data.csv) · [Solver](sweep.py) · [Plot](sweep_plot.py)

[All-duration proof](sweep-proof.md) · [Retired pair comparison](sweep-pairs.md) · [Integer enclosures](sweep_bounds.py) · [Bounds](sweep-bounds.csv) · [Cells](sweep-cells.csv) · [Matrix test](sweep_cert.py) · [Coverage](sweep-cert.csv) · [Ordinary scan](sweep-grid-0.csv) · [Control](sweep-grid-1.csv) · [One-pulse curves](sweep-curve.csv)

Vitanov Sec. II B and Zlatanov and Vitanov (24) supply the known real survival symmetry. The [first exclusion](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a571105b5bbeba84efb442e6642eb624fed35ba5) assumed exact cancellation. The [extended screen](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bb554f3b8c3084d1f9cdf067c8ee5f0f8dc24dd9) challenged even the need for pair measurements. A computer-assisted two-by-two inequality proves a strictly negative 28G score below −.010 for every duration with the tied waveform and equal oscillator links. It leaves entanglement itself undecided. A conditional sign gate can break this bound, changing the apparatus. An injected fault of that size would be detectable with 5,339 independent triples under the specified calibration. Retire this analyzer as a way to establish hidden entanglement in this sweep. Return to geometry and the action scale.

In order, run <code>python3 -B Recoil/sweep_bounds.py</code>, <code>python3 -B Recoil/sweep_cert.py</code>, <code>python3 -B Recoil/sweep.py</code> and <code>python3 -B Recoil/sweep_plot.py</code> using the shared environment, assertions enabled, no random seeds. Absolute simulation tolerance $10^{-8}$, independent integer error proof. Isolated replay reproduced all 42 tables and ten figures. The original [28A sweep.csv](sweep.csv) remains separate.
