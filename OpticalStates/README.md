# 36 · From wave geometry to optical states

[Start with a six-port experiment](rays.md) · [How the reference detector acquires numbers](../OutcomeGeometry/passive.md) · [Research plan](../RESEARCH_PLAN.md) · [Project index](../README.md)

A wave is a useful probe. There can be other preparations that look very different from waves. Which probability rules can they have if they work in the same optical circuits?

## Replay

From the repository root using Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 run

~~~sh
python3 -m venv /tmp/optics-env
. /tmp/optics-env/bin/activate
python3 -m pip install -r Absorption/requirements.txt
python3 -B OpticalStates/verify.py
~~~

The [verifier](verify.py) copies scripts into a temporary directory and checks every CSV and figure byte for byte. Fonts and versions affect figure bytes. Individual scripts write beside their source. No measured data, fitted parameters or random seeds are involved. See [the earlier record](../OutcomeGeometry/README.md) for reference detector simulations.

## 36A · Does circuit consistency give the optical probability rule for superpositions?

29 December 2026 UTC · [Source 8bc2884](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8bc288405da54d3b4d16dff0b2b22cec964e7e97) · [Frozen comparison e35c8d4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e35c8d453420eaaee33be941bfb2b5f19f9623a6) · [Closest result and search log](rays-protocol.md) · [Finding, derivation and test](rays.md) · [Data](rays-data.csv) · [Solver](rays.py) · [Plot](rays_plot.py)

[Proof](rays-proof.md) applies [Aralov et al.](https://doi.org/10.1103/ktc9-9rjb), preprint Lemma 1 and Theorem 1, to a passive test in the opposite direction. [Instrument](rays-check.md), [phase and sign control](rays-phase.csv), [refinement](rays-refine.csv), [one and three modes](rays-extra.csv), [swap failure](rays-swap.csv). [Contrast](rays-test.csv) needs 4,152,435 gates per setting at .0001 adverse bias and .01 risk. Next assess local transformations.

Run rays.py and rays_plot.py as in [Replay](#replay). Independent optical paths against analytic polynomials, $10^{-9}$ tolerance. Six tables and one figure replayed byte for byte.

## 36B · What can an untouched reference tell us about a device?

29 December 2026 UTC · [Source f958fdc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f958fdcfb29044584c58b7c2c6963045b6f73fe7) · [Frozen comparison 5c7a42a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5c7a42aa074a76e5f0ca3ac6c27ce882bef2b962) · [Closest result and search log](device-protocol.md) · [Finding, derivation and test](device.md) · [Data](device-data.csv) · [Solver](device.py) · [Plot](device_plot.py)

[Proof](device-proof.md) specializes Wilson and Ormrod Theorem 2 and faithful probe duality. [Controls and comparison](device-check.md), [transpose](device-transpose.csv), [loss branches](device-branches.csv), [cutoff](device-cutoff.csv), [high-level reversals](device-flip.csv). [Contrast](device-test.csv) needs 51 triggers at .002 bias and .01 risk for the stated idealized laws. Next assess optimal reference sensitivity.

Run device.py and device_plot.py as in [Replay](#replay). Deterministic path and operator calculations to $10^{-9}$. Twelve tables and two figures replayed byte for byte.

## 36C · How accurately can one finite-energy source test an arbitrary optical process?

29 December 2026 UTC · [Source a082156](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a0821566460c1bf51a09bd97ebda8067f96e68db) · [Frozen comparison 0d7e40b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0d7e40b101675c0cf2fae577a94139df0ddf21b4) · [Closest result and search log](probe-protocol.md) · [Finding, derivation and test](probe.md) · [Data](probe-data.csv) · [Solver](probe.py) · [Plot](probe_plot.py)

[Proof](probe-proof.md) compares Caiaffa and Piani Theorem 1 and the earlier weighted Choi bound, Lemma A11 in arXiv:2003.08153. [Design](probe-check.md), [limits](probe-limits.csv), [endpoint](probe-endpoint.csv), [device comparisons](probe-random.csv), [phase failure](probe-flags.csv). [Level-eight flag](probe-test.csv) needs 18,894 launches at .00001 adverse bias and .01 directional risk. Next replace a few modes by a temporal boundary with all harmonics.

Run probe.py and probe_plot.py as in [Replay](#replay), seed 36291. Independent linear programs to $10^{-8}$. Eighteen tables and three figures replayed byte for byte.
