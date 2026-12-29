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
