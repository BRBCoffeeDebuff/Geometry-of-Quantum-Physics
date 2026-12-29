# 34 · How much of the quantum state does the clock determine?

[Project index](../README.md) · [Active plan](../RESEARCH_PLAN.md) · [From a light pulse to one energy unit](../ActionScale/route.md)

An energy histogram describes one preparation. An interference experiment compares two. What extra information is needed to go from one to the other? We seek an explanation with fewer physical inputs, counting the assumptions independently of numerical agreement.

## Replay

From the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 run

~~~sh
python3 -m venv /tmp/ray-env
. /tmp/ray-env/bin/activate
python3 -m pip install -r Absorption/requirements.txt
python3 -B RayGeometry/verify.py
~~~

The [verifier](verify.py) uses a disposable directory and compares all data and plots byte for byte. Versions and fonts matter. The individual scripts write their own files next to the source. See the [prior action and energy calculations](../ActionScale/README.md#replay) for the input results.

## 34A · Energy and a bound on arbitrary changes of shape

29 December 2026 UTC · [Source c22d050](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c22d05026b12563e571e9e16d934ea60a914459e) · [Frozen comparison 0794877](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/07948778765f98cded058bb362abb18e8aec95d5) · [Closest result and search log](clock-protocol.md) · [Finding, derivation and test](clock.md) · [Data](clock-data.csv) · [Solver](clock.py) · [Plot](clock_plot.py)

[Conditional theorem](clock-proof.md). Energy saturation for every regular input plus the full chord bound and a single advancing clock imply holomorphicity, then Calabi rigidity fixes all overlaps. See Avdoshkin–Popov §VI, Eqs. 37–39. No independent port clocks or common-offset probability required. [Failure cases](clock-checks.md) include a twist preserving every separate clock path. Run clock.py then clock_plot.py. Deterministic [number cutoff](clock-cutoff.csv), [speed refinement](clock-speed.csv), [phase transport](clock-transport.csv) to $10^{-8}$ for the stated transport checks, [shape scan](clock-scan.csv) and [one swap decision](clock-test.csv), 172 pairs at .005 bias and .01 errors. A faster twist passes one pair. Next assess ensemble calibration and finite precision.

## 34B · One ensemble mean and a rare calibration failure

29 December 2026 UTC · [Source 95eda21](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/95eda21d1da52fa45f5c2846719fefaab179bd97) · [Frozen comparison 80b3540](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/80b35403450c8dc0034fa82fa5d5f17d7ac6e4a9) · [Closest result and search log](ensemble-protocol.md) · [Finding, derivation and test](ensemble.md) · [Data](ensemble-data.csv) · [Solver](ensemble.py) · [Plot](ensemble_plot.py)

[Exact reduction](ensemble-proof.md) to full-support sampling on a sphere via the monotone deficit in 33U Eq. 4. An arbitrary small mean shortfall can hide large losses as dimension grows. [Simulation](ensemble-mc.csv) normalizes complex Gaussian vectors with seed 3402001. [Projection and expansion](ensemble-control.csv), [unequal frequencies](ensemble-depth.csv) and quadrature of the clipping mean to relative $10^{-10}$ use ensemble.py and ensemble_plot.py. [Directed design](ensemble-test.csv) takes 177 launches at .005 bias and .01 errors. Next check whether finite saturation in basis directions determines the one-unit tangent even when it misses some large inputs.

## 34C · A finite basis fixes the first excitation

29 December 2026 UTC · [Source 3a7ee1e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3a7ee1eab9aaf059b1908a12616775a84be09c21) · [Frozen comparison 0c84e0a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0c84e0a769a764d0a9e1f15591db68abaa91f44f) · [Closest result and search log](basis-protocol.md) · [Finding, derivation and test](basis.md) · [Data](basis-data.csv) · [Solver](basis.py) · [Plot](basis_plot.py)

[Conditional proof](basis-proof.md) via Hilbert-space centroids and the axial spectral lemma 33V. Distinct from coherent process tomography Eq. 12 in the protocol, the derivative is deduced for a nonlinear preparation family. Exact basis means suffice for a linear one-unit tangent. Finite strength can fail. Run basis.py and basis_plot.py. [Cutoff check](basis-cutoff.csv) and independent projection within $10^{-8}$, [flag guarantee](basis-precision.csv) and [directed vacuum decision](basis-test.csv), 222 launches at .005 bias and .01 errors. Next test approximate mean calibrations and false flags.
