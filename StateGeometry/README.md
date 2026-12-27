# Which geometry does a phase dial select?

[Project index](../README.md) · [Living plan](../RESEARCH_PLAN.md) · [Previous research record](../TemporalPaths/README.md)

**One dial can reach every pure balanced state of a complex two-path system.** The same claim fails for a real bit or a larger ball of states. Yet a larger space can give the exact same bright and dark fringe as the complex bit. Experiments restricted to the states that one dial reaches cannot exclude unused directions.

![A hidden direction, a limit on reach and a comparison using repeated trials](dial.png)

## Cumulative record

**23A · Single-system kinematics, 27 December 2026.** [Explanation, proofs and counterexamples](dial.md) · [Search terms and nearest results](screen.md) · [Frozen tests at 696b8d1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/blob/696b8d17937cee22280825fb12c7e0088dfd9f5e/StateGeometry/protocol.md)

* **Prior work.** [Source 73bac42](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/73bac42b0a377558b117c2d30c0b6f3f06e7af76). Garner, Müller and Dahlsten, Theorems 1–2, treat transitivity under groups on both arms. Sanyal et al., Lemma 5.1, give the circle-orbit decomposition. See the screen for the search limits. No priority claim.
* **Conditional result.** For one periodic additive control on $2m$ balanced coordinates, the highest attainable worst-target match probability is $(1+1/\sqrt m)/2$. A constructive family also minimizes the fourth moment of the zero-mean signed return. In four coordinates, two-shot tests of this dial can match uniform directions while four-shot tests differ by $1/64$ in expectation. This is a theorem and a simulation, with no lab results.
* **Assumptions.** Mixture equivalence, a finite ball, every pure target accessible and testable, sharp antipodal calibration and a single periodic control. Completeness of the dial singles out the complex bit under these conditions. No composite system, unit of action or elapsed flight time is derived. The complex two-path representation uses two pure and three mixed real coordinates. The quaternionic alternative needs four and five, respectively. Averaging classical wave intensities predicts the same interference with an ordinary dial. No free parameters were fitted to data.
* **Checks.** [Direct pair arithmetic](amplitudes.csv) · [Analytic and sampled moments](returns.csv) · [Constructed rotations](target-check.csv) · [Independent hulls](coverage.csv) · [Simulated signs](blocks.csv). The [experimental design](dial.md#what-can-a-laboratory-actually-measure) accounts for ambiguity and distinguishes a programmed comparison from a claim about all preparations.

**23B · Overlapping two-path mixers, 27 December 2026.** [Reader explanation, theorem and adverse controls](pairs.md) · [Prior work, input e38bc4e and frozen design](pairs-protocol.md)

* **Conditional proof.** Complete pair readings, valid two-path balls and a connected set of reversible pair mixers preserving all other populations force one complex density matrix description. Hardy, Eqs. 88–92 and Chiribella et al., Lemmas 75–76 give close alternatives. Our argument works in one fixed frame without introducing a composite system. Priority unresolved.
* **Failure cases.** Free fringe phases can imply negative power. Disconnected controls and hidden information defeat the reconstruction. Two calibration and sign errors caught numerically are preserved as regression tests.
* **Checks.** [144 frame calibrations](frames.csv) · [Sign constraints](orientations.csv) · [Six-setting comparison](triangle.csv) · [Precision and rejection rule](pairs.md#a-measurable-consistency-test). A specified phase inconsistency gives −0.1220 in an affine contrast where both classical waves and quantum mechanics give +0.0704. The inconsistent theory fails algebraically. No test here separates those two standard models.

## Reproduction

From the root in a disposable checkout, use Python 3.12.14 and [the existing NumPy, SciPy and Matplotlib pins](../PhaseRouting/requirements.txt). The scripts regenerate only the corresponding data and graphics in this directory. Leave assertions enabled.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1
export MPLCONFIGDIR="$(mktemp -d)"
python3 -B StateGeometry/dial.py
python3 -B StateGeometry/figure.py
python3 -B StateGeometry/pairs.py
git diff --stat -- StateGeometry
~~~

[Calculation](dial.py) and [plot](figure.py). Seed 230023 plus offsets 0–3. Absolute tolerances $10^{-12}$ on pair arithmetic and $10^{-11}$ on rotation and quadrature checks. A separate 99% simultaneous Hoeffding band covers the random block estimates. Hull refinements concern angular interpolation. Last floating digits, plotting and facet calculations can vary by platform.

[Mixer reconstruction](pairs.py) uses seed 230024 and a frozen maximum absolute error of $10^{-10}$. The negative controls are intentional. The real and complex matrix exponentials have independent state representations.

**Next step.** Screen time evolution on the recovered states, identify what fixes a physical clock and energy, and test whether a shortest route is compatible with a stationary reversible evolution.
