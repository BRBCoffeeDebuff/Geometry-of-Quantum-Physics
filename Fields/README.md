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

## Reproduction

From a clean checkout with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Region checks are deterministic. The light mode check uses the seed recorded above. Keep assertions enabled. Absolute thresholds $10^{-9}$ on kernels and $10^{-11}$ on Fock and mode tests. Bitwise output can depend on the libraries.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1
python3 -B Fields/regions.py
python3 -B Fields/sign.py
python3 -B Fields/sign_plot.py
python3 -B Fields/light.py
python3 -B Fields/light_modes.py
python3 -B Fields/light_plot.py
git diff --stat -- Fields
~~~

**Next step.** Screen a reversible dynamical source coupled to a field. Compare a local action and an ordinary quantum or classical interaction at the same measured energy. Include spectral shifts, a regulator, work and the fate of the apparent single-quantum event.
