# What can a minimum over wave histories explain?

[Project index](../README.md) · [Active plan](../RESEARCH_PLAN.md) · [Earlier tests of time and paths](../TemporalPaths/README.md) · [Receiver record](../Fields/README.md)

**[27B · A guide cut at any point](cuts.md)** · [Figure](cuts.png) · [General proof](cuts-proof.md)

**[27A · The missing wave](join.md)** · [Figure](join.png) · [Proof](join-proof.md) · [Experiment and checks](join-test.md)

The minimum can see every intermediate phase of the retained field. Even with that freedom, keeping only one field misses a simple two-guide experiment. Keeping both guides works when their ordinary wave dynamics are put into the cost. The record below separates these claims.

## Cumulative record

**27A · 28 December 2026 UTC.** [Source 04077fd and search](join-protocol.md) · [Frozen comparison b8cc147](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b8cc1476bef85a5a6756708a4fadf8f4c7a22ae0)

* **Prior work and conditional theorem.** Särkkä and García-Fernández, Lemma 7, Eq. 39 gives the basic joining rule. For prescribed input, free output and regular nonnegative phase-invariant quadratic cost on unnormalized amplitudes, a set of linear matrix tests is necessary and sufficient for designated left and right sections. For complete lossless sections the downstream state penalty vanishes. The dynamics must still be supplied. Minimizing a Schrödinger residual is prior work.
* **Counterexample.** In a scalar reduction, four ratios of output powers must factor. A conventional two-mode network passes each pair separately but fails jointly. [Optics, phase and blocking](join-optics.csv) · [Three-pair fit](join-fit.csv). No rejection of the complete two-mode model and no new observation.
* **Verification.** [Code](join.py) · [Full minimizations](join-mesh.csv) · [Counts](join-counts.csv) · [Comparison](join-test.csv) · [Plot](join_plot.py). Seeds 270001 and 270002. Analytic tolerance $10^{-10}$, final mesh threshold 0.001. Eight simultaneous intervals at 99%, bias 0.001 per reading mean. A synthetic 400,000 readings per setting separate the products. The adverse interval calculation needs 409,876. Both classical waves and a quantum excitation predict the example.

**27B · Smooth costs and freely chosen outputs, 28 December 2026 UTC.** [Explanation](cuts.md) · [Source 29745af, literature and protocol](cuts-protocol.md) · [Proof](cuts-proof.md) · [Figure](cuts.png).

* **Conditional proof.** Reversible maps that compose at every cut on complete states force the smooth strictly velocity-convex minimum to follow its locally preferred motion. This uses standard free-end transversality and subdivision. The converse includes Mañé's squared residual. At one join, a measured uniform error and an independent cost curvature bound limit how much the downstream value can vary. A hidden common phase is harmless for the quotient argument under actual phase symmetry. Failing to measure the phase alone gives no such guarantee.
* **Counterexample and checks.** A periodic penalty passes all four quarter turns. A reserved phase gives 47.565% where two unchanged paths give 50%. [Code](cuts.py) · [Grids](cuts-grid.csv) · [Phase table](cuts-phase.csv) · [Synthetic counts](cuts-test.csv) · [Plot script](cuts_plot.py). Two methods agree within $10^{-7}$ rad. Seed 270100, 20,000 readings, one 99% interval with 0.001 bias allowance. This is a simulated alternative with an effective boundary cost, not an observed wave anomaly.

## Reproduction

Use a disposable checkout with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. From the repository root run

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1
python3 -B WaveHistory/join.py
python3 -B WaveHistory/join_plot.py
python3 -B WaveHistory/cuts.py
python3 -B WaveHistory/cuts_plot.py
git diff --stat -- WaveHistory
~~~

The scripts rewrite only this directory's generated tables and figure. Use the same numerical libraries for byte comparisons and leave assertions enabled.

**Next step.** Screen a free arrival time at a specified detector surface, distinguishing the state of the wave from the position of the apparatus. Identify which geometric costs simply reduce by a monotone lab clock to 27B and what can still be tested when endpoints are constrained.
