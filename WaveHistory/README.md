# What can a minimum over wave histories explain?

[Project index](../README.md) · [Active plan](../RESEARCH_PLAN.md) · [Earlier tests of time and paths](../TemporalPaths/README.md) · [Receiver record](../Fields/README.md)

**[27A · The missing wave](join.md)** · [Figure](join.png) · [Proof](join-proof.md) · [Experiment and checks](join-test.md)

The minimum can see every intermediate phase of the retained field. Even with that freedom, keeping only one field misses a simple two-guide experiment. Keeping both guides works when their ordinary wave dynamics are put into the cost. The record below separates these claims.

## Cumulative record

**27A · 28 December 2026 UTC.** [Source 04077fd and search](join-protocol.md) · [Frozen comparison b8cc147](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b8cc1476bef85a5a6756708a4fadf8f4c7a22ae0)

* **Prior work and conditional theorem.** Särkkä and García-Fernández, Lemma 7, Eq. 39 gives the basic joining rule. For prescribed input, free output and regular nonnegative phase-invariant quadratic cost on unnormalized amplitudes, a set of linear matrix tests is necessary and sufficient for designated left and right sections. For complete lossless sections the downstream state penalty vanishes. The dynamics must still be supplied. Minimizing a Schrödinger residual is prior work.
* **Counterexample.** In a scalar reduction, four ratios of output powers must factor. A conventional two-mode network passes each pair separately but fails jointly. [Optics, phase and blocking](join-optics.csv) · [Three-pair fit](join-fit.csv). No rejection of the complete two-mode model and no new observation.
* **Verification.** [Code](join.py) · [Full minimizations](join-mesh.csv) · [Counts](join-counts.csv) · [Comparison](join-test.csv) · [Plot](join_plot.py). Seeds 270001 and 270002. Analytic tolerance $10^{-10}$, final mesh threshold 0.001. Eight simultaneous intervals at 99%, bias 0.001 per reading mean. A synthetic 400,000 readings per setting separate the products. The adverse interval calculation needs 409,876. Both classical waves and a quantum excitation predict the example.

## Reproduction

Use a disposable checkout with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. From the repository root run

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1
python3 -B WaveHistory/join.py
python3 -B WaveHistory/join_plot.py
git diff --stat -- WaveHistory
~~~

The scripts rewrite only this directory's generated tables and figure. Use the same numerical libraries for byte comparisons and leave assertions enabled.

**Next step.** Screen the lossless conclusion for a general smooth cost on complete states. Check whether observed composition of endpoint maps suffices without assuming the interior histories agree. Look for a counterexample when a phase is unobserved.
