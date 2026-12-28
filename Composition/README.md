# What joins two quantum systems?

[Project index](../README.md) · [Research plan](../RESEARCH_PLAN.md) · [Single systems](../StateGeometry/README.md)

**A common rule for phase need not mean a common clock reading.** Two independently prepared waves may have unrelated phases. If they can interact reversibly, a consistent choice of phase sense becomes much more restrictive.

**[A failed detector interpretation](remote.md).** A common four-channel controller can make the proposed reading on Alice’s side depend on Bob’s setting, even for independent inputs with all four channels active. This excludes the proposed use of the deposits as separated local readings. It shows no communication in nature.

![Mean action and response at five sweep durations](remote.png)

## Research record

**24A · One reversible contact, 28 December 2026.** [Explanation and proof](contact.md) · [Searches and comparison](contact-protocol.md) · [Source 8786a9c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/8786a9cafb7570a903d4bc44672d0cd6855e6be6)

* **Prior result.** De la Torre et al., Theorems 1–2 for qubits. Tao & Gowda, Theorem 2 for the local first derivative. Sahoo, Theorem 2 on action constants. Search scope and limitations in the protocol. Priority unresolved.
* **Conditional proof.** A single reversible gate that correlates a pure product, full independent continuous rotations and complete product statistics force ordinary finite joint states up to phase orientation. The argument permits unequal dimensions and a fixed gate. A connected network needs consistent operation on spectators. Carrying local energy differences unchanged into a composite requires one magnitude of the action scale under the linear assignment premise. Its value remains open.
* **Failures.** Local probabilities alone permit a negative joint reading. A swap, a correlated reset or restricted controls do not suffice. [First derivatives](tangent.csv) · [Fixed gate span](contacts.csv) · [Broken generators](imbalance.csv) · [Loop parity](cycle.csv) · [Energy checks](energy-restriction.csv).
* **Measurement.** [Conditional response rates](response.csv) would differ by 22.70 percentage points for the prescribed unequal gains. The extension to arbitrary inputs fails mathematical positivity. [Design and precision](contact.md#the-simple-laboratory-check). Ordinary joint quantum propagation agrees with the consistent prediction. No measurements made.

**24B · Explicit sources and measurements, 28 December 2026.** [Study](source.md) · [Prior work and protocol, input 37d89fd](source-protocol.md)

* **Established comparison.** Loss & DiVincenzo on exchange, Zangi et al. Eq. 15 on swapping, Branciard et al. Eqs. 21–23 and Gisin et al. Eqs. 3–8 on the independent-source bound. Exchange and a local phase are supplied. The ideal Bell station is a two-spin circuit. The [conditional states](branches.csv) follow by contraction. The mean swapped concurrence is the product of the two initial concurrences.
* **Readout checks.** [Pairs and CHSH](pairs.csv) · [512 deterministic assignments](square.csv) · [Joint outcomes](joint.csv) · [Independent-source contrasts](network.csv) · [All local records](local.csv). The two-singlet score is 1.30948 at 95% reporting per station with zeros kept. Accurate summation corrected a false tiny violation for an absent link. Local timing, misses and energy marks are calibrated example kernels. They do not derive an actual detector mechanism.

**24C · Fixed-mode remote test, 28 December 2026.** [Counterexample and proof](remote.md) · [Prior work and frozen tests, input fed278b](remote-protocol.md)

* **Conditional impossibility.** [Note 16](../PhaseRouting/FollowUp/experiments.md#unconditional-remote-audit) had a clock failure when the number of channels changed. This uses four strictly positive weights, the exact Note 12 sweep and no new clock. The short-duration contrast is nonzero by an analytic expansion. It has isolated zeros at most. [A separate error budget](enclosure.csv) at duration 8 bounds the change on Alice’s proposed plus port between −0.007425 and −0.007025 in units of initial action. The center gains twice the opposite change. [Instrument comparison](remote.md#result-at-the-preselected-duration). This rules out the separated readout premise. The common controller remains an ordinary centralized wave system.
* **Checks.** [Independent integrators](solver.csv) · [Cubature grids](router.csv) · [Step and grid refinement](contrast.csv) · [Plot](remote.png). Real physical calibration and shot noise are additional. The error budget assumes IEEE binary64 behavior.

## Reproduction

From a clean disposable checkout of the repository, use Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Plotting uses Matplotlib 3.10.8. The finite-sweep tests use g++ 14.2.0, C++17 and OpenMP on Linux. Use the [existing pins](../PhaseRouting/requirements.txt), leave assertions enabled and compare regenerated files before changing the protocol.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=4
export MPLCONFIGDIR="$(mktemp -d)"
python3 -B Composition/contact.py
python3 -B Composition/readout.py
python3 -B Composition/source.py
python3 -B Composition/coefficient.py
python3 -B Composition/remote.py
python3 -B Composition/enclose.py
python3 -B Composition/plot.py
git diff --stat -- Composition
~~~

[Generator checks](contact.py) and [readout controls](readout.py) use seed 240001 with offsets 0–4. Tolerances $10^{-10}$ on bounded outputs and $10^{-9}$ on singular values, relative for the random zero constraints. Ranks are numerical diagnostics. The simulations do not establish the assumptions.

[Source circuit](source.py) uses seed 240002 with tolerance $10^{-10}$. [Rational coefficient](coefficient.py) and [bounded-error run](enclose.py) are deterministic. The [main quadrature](remote.py) uses seed 240003 only for trajectory checks against DOP853, with a $10^{-7}$ target. The central [RK4 solver](forward.cpp) compiles into a temporary directory. The [figure script](plot.py) uses the saved tables. Last digits and images can vary with numerical libraries.

**Next step.** Screen massive-particle propagation and interferometry under the same state and translation assumptions. Keep the unresolved local record mechanism and the missing scale of action explicit.
