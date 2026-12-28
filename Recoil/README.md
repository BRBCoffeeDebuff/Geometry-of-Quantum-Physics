# 28A · Can the final count tell which receiver gained one step?

[Project plan](../RESEARCH_PLAN.md) · [Why this comparison](protocol.md) · [Derivation](proof.md) · [Experiment and checks](test.md) · [Code](check.py)

**Continue to [28B · Ordinary oscillators](bright.md) · [28C · A growing record](urn.md).**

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

28 December 2026 UTC · [Source 9cad5d9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9cad5d9e00bc80eced0dce64275620f5fdb34cd6) · [Frozen screen 22e1538](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/22e1538) · [Closest result and search log](bright-protocol.md) · [Finding, derivation and test](bright.md) · [Data](bright-data.csv) · [Solver](bright.py) · [Plot](bright_plot.py)

The transition norm and bright state are established cloning theory, Fan et al. (14)–(15). A single calibration at fixed total storage reproduces transfer at all durations. It cannot restore the phase swing for one stored step. The counterexample survives arbitrary common retuning. Ordinary occupation can bias an equal-link tie. First test the central return difference, with no postselection. Level spacing and probabilities are assumed. The proposed test distinguishes apparatus models only. Next screen a series of launches into the same receivers and ask whether the old random-share premise is needed for their measurable record.

Run <code>python3 -B Recoil/bright.py</code> followed by <code>python3 -B Recoil/bright_plot.py</code> with the environment above. Deterministic. The $10^{-8}$ agreement target passed. The isolated replay reproduced nine tables and two figures byte for byte, including all 28A data.

## 28C · A growing record

28 December 2026 UTC · [Source 154c10a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/154c10a0dffcb817f3f6fa86561d828fb2e51505) · [Frozen comparison aa962ae](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa962aeef5d7e906d6e5879c746bad17bb6be2c2) · [Closest result and search log](urn-protocol.md) · [Finding, derivation and test](urn.md) · [Data](urn-data.csv) · [Solver](urn.py) · [Plot](urn_plot.py)

Kumar's Eq. (1), Shenoy H et al. (3) and Brzić et al. Theorem 2 already cover the urn, sequential additions and conjugated states. With recorded success flags we obtain the full finite pulse likelihood for history-dependent readings. The simpler model samples a common random direction. Its shares are uniform from vacuum. They cannot be certified as the old minimizing winner by any finite such record. A pre-existing direction remains unproved. The proposed XX versus XZ contrast challenges phase erasure and independent sampling, with no difference from the quantum comparator. Next keep the times of transfer coherent.

Run <code>python3 -B Recoil/urn.py</code> and <code>python3 -B Recoil/urn_plot.py</code> in the environment above. [Ten deterministic trees](urn-summary.csv), $10^{-8}$ tolerance, no seed. The isolated verifier reproduced 11 tables and three figures byte for byte.
