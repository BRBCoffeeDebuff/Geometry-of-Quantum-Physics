# Relativistic fields

[Project index](../README.md) · [Active plan](../RESEARCH_PLAN.md) · [Earlier tests with matter](../Matter/README.md)

## Research record

**26A · Locality and exchange, 28 December 2026.** [Physical picture, proof and experiment limits](sign.md) · [Priority screen and predeclared checks from a43c38d](sign-protocol.md) · [Figure](sign.png).

* **Established result.** Greenberg Eqs. 5–8 already identify failures of locality for currents under both reversed statistics. Spin and exchange were separate choices in the nonrelativistic construction. Spacelike commutation of neutral observables constrains the choice for free relativistic fields. The field content, positive metric, excitation energies and Fock alternatives are inputs.
* **Conditional calculation.** For the two specified neutral intensities the wrong-sign squared commutator norms sum to half the squared common kernel between the two balls. The vacuum mean misses the failure. Changing the component, relative normalization, mass or spatial separation defeats the comparison. [Gram calculations](regions.py) · [Refinement](region-checks.csv) · [Fock calculation](sign.py) · [All brackets](brackets.csv) · [Variants](variants.csv) · [Cutoff failure](cutoff.csv) · [Plot script](sign_plot.py).
* **Instrument limits.** [Four-mode simulator](pulses.csv) predicts a 2.216 percentage point change in a binary meter in the wrong scalar model. The protocol calls for 202,587 launches per setting conditional on 0.2 percentage point bias per mean. The emulator shares modes and cannot test spacelike signalling. No measurement or empirical difference from accepted physics.
* **Reproduction.** From a clean checkout with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic. Keep assertions enabled. Absolute thresholds $10^{-9}$ on kernels and $10^{-11}$ on Fock tests. Bitwise output can depend on the libraries.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1
python3 -B Fields/regions.py
python3 -B Fields/sign.py
python3 -B Fields/sign_plot.py
git diff --stat -- Fields
~~~

**Next step.** Screen the causal observable algebra for free light, including the distinction between transverse potentials, local fields, causal response and vacuum fluctuations. Check whether the geometry fixes the action scale.
