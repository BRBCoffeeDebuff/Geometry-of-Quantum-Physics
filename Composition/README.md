# What joins two quantum systems?

[Project index](../README.md) · [Research plan](../RESEARCH_PLAN.md) · [Single systems](../StateGeometry/README.md)

**A common rule for phase need not mean a common clock reading.** Two independently prepared waves may have unrelated phases. If they can interact reversibly, a consistent choice of phase sense becomes much more restrictive.

## Research record

**24A · One reversible contact, 28 December 2026.** [Explanation and proof](contact.md) · [Searches and comparison](contact-protocol.md) · [Source 8786a9c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/8786a9cafb7570a903d4bc44672d0cd6855e6be6)

* **Prior result.** De la Torre et al., Theorems 1–2 for qubits. Tao & Gowda, Theorem 2 for the local first derivative. Sahoo, Theorem 2 on action constants. Search scope and limitations in the protocol. Priority unresolved.
* **Conditional proof.** A single reversible gate that correlates a pure product, full independent continuous rotations and complete product statistics force ordinary finite joint states up to phase orientation. The argument permits unequal dimensions and a fixed gate. A connected network needs consistent operation on spectators. Carrying local energy differences unchanged into a composite requires one magnitude of the action scale under the linear assignment premise. Its value remains open.
* **Failures.** Local probabilities alone permit a negative joint reading. A swap, a correlated reset or restricted controls do not suffice. [First derivatives](tangent.csv) · [Fixed gate span](contacts.csv) · [Broken generators](imbalance.csv) · [Loop parity](cycle.csv) · [Energy checks](energy-restriction.csv).
* **Measurement.** [Conditional response rates](response.csv) would differ by 22.70 percentage points for the prescribed unequal gains. The extension to arbitrary inputs fails mathematical positivity. [Design and precision](contact.md#the-simple-laboratory-check). Ordinary joint quantum propagation agrees with the consistent prediction. No measurements made.

## Reproduction

From a clean disposable checkout of the repository, use Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Use the [existing pins](../PhaseRouting/requirements.txt), leave assertions enabled and compare regenerated files before changing the protocol.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1
python3 -B Composition/contact.py
python3 -B Composition/readout.py
git diff --stat -- Composition
~~~

[Generator checks](contact.py) and [readout controls](readout.py) use seed 240001 with offsets 0–4. Tolerances $10^{-10}$ on bounded outputs and $10^{-9}$ on singular values, relative for the random zero constraints. Ranks are numerical diagnostics. The simulations do not establish the assumptions.

**Next step.** Screen the source and analyzer constructions before calculating biased pairs, the singlet and swapping. Track all results of remote choices, including timestamps and failed reports.
