# A wave, a contact and one measured energy

[Research plan](../RESEARCH_PLAN.md) · [Why a clock was insufficient](../OpticalStates/what-a-date-costs.md) · [One pulse](../ONE_PULSE.md)

We watch an initially empty receiver draw energy from a neighboring source. Which features of individual receipts follow from the geometry of the time history? The size of the largest allowed step is independently calibrated. Its existence is a hypothesis. All results below concern ideal models or proposed tests. No measurements were made.

## Replay

Run from the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Use an isolated environment. Run each program only in a disposable copy when preserving old tables. The checker uses a private temporary directory.

~~~sh
python3 -m pip install -r LocalExchange/requirements.txt
OPENBLAS_NUM_THREADS=1 python3 -B LocalExchange/fork.py
python3 -B LocalExchange/verify.py
~~~

Each note gives its own design and prior search, code, data, controls, tolerances and decision. The scripts share only the output conventions in [common.py](common.py). All times use the stated inverse angular frequency, and energies are relative to the initially empty receiver. Grid points are deterministic. The hypotheses concern unitary models and assume the Born readout. Statistical rules below are alternative, individually specified experiments. Choose the test before collecting data. If running several for a single claim, divide the desired family error by the number of tests and recalculate the stated sample sizes. Include missing records in the worst direction. Calibration failures require a separate error allocation.

## Research record

### [60A · Identical power can hide two different payments](fork.md)

Can a strict bound on one exchange force a unique payment? A single conserving contact can preserve every wave overlap, the exchange cap and the complete mean curve while changing final variance from zero to 9/64.

One coupled combination of branches explains every mean. A second moment resolves them. The contact has selectable transitions and the energy scale comes from calibration.

[Source a1988a3c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a1988a3c014e056d0e7b6866b042e09950c376d9) · [Protocol c5eb8bbf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c5eb8bbfb3f7fa049d6e548df4e8a9b7b94a88bb) · [Prior work and test design](fork-protocol.md) · [Program](fork.py) · [Data](fork-data.csv) · [Controls](fork-tests.csv)

Next step — Screen how strongly a bound on a single exchange constrains the entire distribution of receipts from a known time history.
