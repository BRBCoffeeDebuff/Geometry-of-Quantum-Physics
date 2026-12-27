# Does light take the shortest route in time?

Notes 18–20 · 27 December 2026 · [Project](../README.md) · [Living plan](../RESEARCH_PLAN.md) · [Previous research record](../PhaseRouting/FollowUp/README.md)

**A detector that learns only the winning arm loses information.** Give each arm a switch. The detector has to tell whether the switches match. Even if changing either switch can change which arm wins, the best such detector is correct at most **75%** of the time on uniformly random settings. Interfering waves can be correct **100%** of the time. Keeping the arrival time alongside the output can reveal interference invisible in both separate histograms.

![Comparing phase, timing and the limit on decoding two switches](interference.png)

These are proofs under stated assumptions, simulations and an experimental design. No new photon observations, priority claims or deviations from quantum mechanics.

## Cumulative record

[Source revision 1b7fc4f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/1b7fc4fc5752d413b5fb76ce025f54ce51242d8a) · [Literature, exact queries and limitations](search.md) · [Pre-computation protocol at 8cfa99a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/blob/8cfa99a6cfb1b9d62cf9859ce3cd33436ea1b566/TemporalPaths/protocol.md)

* **[18 · What survives a minimum?](minimum.md)** Ordinary stationary travel time allows a saddle image. A trial extra time admits arbitrarily short projected transit and unstable waves. A transported angle changes the preferred route but fails the switching test. The exact condition on four full probability laws permits shared randomness and switching, extending the comparison beyond the setting-independent mixtures of [Del Santo & Dakić, Eqs. 2–4](https://arxiv.org/pdf/1910.04784). It relies on local offers and forbids consulting the loser. Recorded time priority adds a cumulative condition. Hidden suppression breaks the stronger loss claim. [Protocol](protocol.md) · [Simulator and linear programs](races.py) · [Checks](feasibility.csv) · [Counterexamples](controls.csv)
* **[19 · Can two counters miss the pattern?](waves.md)** Both phase histories restore interference by ordinary linear propagation. Single-photon probabilities and coherent mean energies agree. A pulse with a phase reversal supplies a concrete example with identical port and time marginals. Earlier optical parity encoding appears in [Massa et al., Eqs. 2–5](https://arxiv.org/pdf/1802.05102). [Simulation](waves.py) · [36 ideal cases](pulses.csv) · [Convergence and failures](refine.csv) · [Instrument model](instrument.py) · [Predicted counts](counts.csv) · [Decision rule](waves.md#sample-size-and-noise-example)

* **[20 · Weights and what an untouched detector can reveal](weights.md)** A simple consistency argument recovers the squared rule once linear optics and exhaustive, context-independent local records are assumed. For a uniform race a pre-existing tag compatible with *all* redistributions at a port can depend only on that port's share. A common tag compatible at two ports is independent of all shares. This applies [McNeil & Nešlehová, Proposition 3.3](https://arxiv.org/pdf/0908.3750) and uses a per-port overlap from [Moulton & Jiang, Theorem II.1](https://arxiv.org/pdf/1809.04052). The tag needs a physical readout before it could be evidence. [Source, search log and protocol](weights-protocol.md) · [Checks](weights.py) · [Triangle plot](tags.png) · [Tagged records](tags.csv) · [Analyzers](analyzers.csv)

## Simplicity and predictions

Compare a fixed delay and one pulse, given the same source, reference, phases, splitters and detector calibrations. Counts here refer to explicitly listed modeling choices, with no empirical fits. Hidden randomness can have unbounded dimension.

| Account | State needed for the indicated task | Additional rules or parameters | What it predicts |
|---|---|---|---|
| Earliest optical path | Two times reduced to one | Single minimum, fixed tie rule | Earliest arrival in simple ray optics. Misses interference. |
| Physical second time as tested | One more time per path point | Null metric, lab clock and endpoint constraints | Unattained arrival minimum on the specified paths |
| Circle penalty with local competition | Two angles plus route times before selection | One new scale $b$, two endpoint references, minimization and one-record rule | Ranks proposals. Cannot recover a complete fringe. |
| Ordinary two-quadrature wave | Two real numbers for the integrated complex overlap at each delay given arm norms, or two quadratures per temporal mode | Linear mixing and quadratic energy law | All mean intensities and arrival profiles given envelopes |
| One-photon quantum mechanics | Same two amplitudes per time, normalized with common phase redundant | Same mixing, one-excitation preparation and Born readout | Adds individual mutually exclusive ideal records |
| Minimum applied after propagation | Already computed gains plus $m-1$ residual shares | Residual measure and selection rule, any clock separate | Reuses input probabilities. The normalized score fixes no action unit. |

The simplest successful optical picture is the relative direction of two wave arrows. Adding a physical time dimension has earned no predictive benefit here. A minimum over detectors remains a separate possibility. The weighting, action scale and stable record remain open.

## Reproduction

From the repository root in a disposable checkout with Python 3.12.14. Use the [existing pins](../PhaseRouting/requirements.txt) for NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Scripts rewrite only the listed outputs in this directory. Leave assertions enabled.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1
export MPLCONFIGDIR="$(mktemp -d)"
python3 TemporalPaths/races.py
python3 TemporalPaths/waves.py
python3 TemporalPaths/instrument.py
python3 TemporalPaths/weights.py
git diff --stat -- TemporalPaths
~~~

The first script enumerates all local candidate assignments and priority orders before testing mixture feasibility (SciPy HiGHS, primal and dual tolerance $10^{-9}$, fit residual under $10^{-8}$, analytical margin tolerance $10^{-12}$, seed 190018). The second checks time-bin and total probabilities to $10^{-8}$ by two delay methods and Gaussian integrals. The third evaluates an illustrative noise and power budget. The second and third are deterministic. The fourth checks analyzer algebra and exact polygon areas to $10^{-12}$, then samples three sizes with seed 200019 and a simultaneous 99% band for 36 estimates. Floating-point last digits, solver residuals and plot rendering may vary with platform. Use the thresholds in the scripts.

**Next question at this checkpoint.** Inspect the tree and the existing action notes before Note 21. Check the prior work on periodic phase, a physically normalized symplectic form and the action scale. Can one premise explain both spacing and individual exchanges after a single calibration? Keep the rescaling control and the absence of a clock explicit.
