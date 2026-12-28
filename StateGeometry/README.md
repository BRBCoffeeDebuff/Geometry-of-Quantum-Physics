# From phase dials to the motion of a wave

[Project index](../README.md) · [Living plan](../RESEARCH_PLAN.md) · [Previous research record](../TemporalPaths/README.md)

**[What can four pixels guarantee?](pixels.md)** Even when almost a third of a Gaussian beam misses a camera, its image guarantees a wave-number spread of at least 0.46786 in inverse widths. With the same frame the best possible guarantee tends to 0.48395. [See the figure](window.png).

**[Did the wave take the shortest route?](time.md)** A 75/25 input gives 43.75% return where a shortcut predicts 39.0625%. Even a very long route can hide between readings. [Three returns](time.md#4-a-three-return-converse) say more under ideal timing. The physical energy scale is still an input.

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

**23C · Stationary motion, 27–28 December 2026.** [Results, proofs and precision](time.md) · [Prior work, source 8e93f3e and design](time-protocol.md) · [Fixed tests at 0fb4130](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/0fb4130e279768e67af72a1043496b131164bbb6) · [First results and follow-up design at 65e7cf0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/65e7cf0ffe613b65136b0e6b338ea27f094d5d2e)

* **Prior results.** Affine Wigner symmetry and a stationary reversible clock give unitary evolution. Barnum et al., Definition 30 and Brešar & Zhao, Corollary 3.3 explain the energy premise. Fröwis et al., Proposition 1 characterizes minimum-time motion. Galvão & Brod, Eq. 3 bounds three overlaps. No priority claim.
* **Conditional proof and failure.** At irrationally related intervals with positive angles summing below a right angle, exact angle addition and matching speeds certify a shortest segment. Angle addition alone can hide many turns. At finite precision any fixed finite list can miss unbounded path length without spectral control. [What remains measurable](time.md#5-what-is-stable-under-finite-precision) is phase concentration. A common action constant across systems remains unproved.
* **Checks.** [Examples](arcs.csv) · [480 seeded systems](orbit-tests.csv) · [Alias sequence](wrapping.csv) · [Follow-up rate test](rates.csv) · [Energy freedom](energy.csv) · [Figure](arcs.png). The [proposed experiment](time.md#worked-design-and-the-ordinary-calculation) uses one primary comparison with simultaneous uncertainty. All data in this study are artificial.

**23D · From cells to momentum, 28 December 2026.** [Worked example and proofs](pixels.md) · [Prior art, source 70cea48 and designs](pixel-protocol.md) · [Last pre-run revision](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/859e57368d22c51c2eb611a4f9563235056f6bd0)

* **Prior work.** Bahr & Liegener, Eq. 84, for embeddings. Fröwis et al., Eq. 3, for the angle bound. Hall, Eqs. 12–13, for the full density. Sharp trace inequalities are classical. Search limits and exact links are in the protocol. No priority claim.
* **Conditional proof.** A calibrated one-dimensional translation law and coherent subdivisions give a continuum realization under explicit completeness assumptions. The best shift overlap with only total missed light known has geometric tails. Finer aligned grids monotonically reach the sharp minimum spread permitted by the interior density and missing mass. The finite-pixel bound can be loose. Intensity leaves phase and any upper bound undetermined.
* **Checks.** [224 grids](camera.csv) · [318 truncated optimizations](completion.csv) · [63 spectra](spectrum.csv) · [Prospective precision](precision.csv) · [Readout and rejection](pixels.md#what-a-physical-test-needs). Lost light, a failed optimizer and divergent slit variance are retained. The momentum scale remains external. These are simulations and a design, with no new experimental evidence.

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
python3 -B StateGeometry/orbits.py
python3 -B StateGeometry/arcs.py
python3 -B StateGeometry/pixels.py
python3 -B StateGeometry/window.py
git diff --stat -- StateGeometry
~~~

[Calculation](dial.py) and [plot](figure.py). Seed 230023 plus offsets 0–3. Absolute tolerances $10^{-12}$ on pair arithmetic and $10^{-11}$ on rotation and quadrature checks. A separate 99% simultaneous Hoeffding band covers the random block estimates. Hull refinements concern angular interpolation. Last floating digits, plotting and facet calculations can vary by platform.

[Mixer reconstruction](pairs.py) uses seed 230024 and a frozen maximum absolute error of $10^{-10}$. The negative controls are intentional. The real and complex matrix exponentials have independent state representations.

[Stationary evolution](orbits.py) uses seed 230025 and absolute tolerance $10^{-10}$ for the bounded comparisons and rank cut. [Rate check and plot](arcs.py) read the orbit outputs. Rebuild plots after data.

[Camera and optimizer checks](pixels.py) use seed 230026 and absolute tolerance $10^{-9}$ on the model inequalities. The initial solver diagnostic may vary by platform. The independent tridiagonal method supplies the recorded solutions. [Plot](window.py) reads the camera and precision tables.

**Next step.** Begin [composition](../RESEARCH_PLAN.md#24-compose-independent-systems) by screening reconstructions from local tomography, positivity of product outcomes and controllable interactions. Read the earlier [two-system comparison](../ProjectionGeometry/README.md) first.
