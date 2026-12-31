# 38V · Can two ordinary beams expose the phase cost?

29 December 2026 UTC · [Source c0c5d80](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c0c5d80ccb4a09b04771fda9ca9585a9e1cc3f3f) · [Residual phase](debit-phase.md)

## Question and literature

Given a calibrated one-step output, measure the success-weighted complex mean of the surviving light against a reference. Does this reveal the phase error in 38U without input number superpositions prepared separately? Compare exact functions of brightness with two real settings. Allow a common unknown delay and unobserved matter. Specify which phases cannot be reconstructed. This concerns optical holography in the sense of [27U](../WaveHistory/hologram.md), with one spatial mode.

* Coherent-state process tomography is prior work. [Rahimi-Keshari et al., NJP 2011](https://doi.org/10.1088/1367-2630/13/1/013006), [Eq. 12](https://arxiv.org/pdf/1009.3307#page=5), use derivatives in the probe amplitude. [Ghalaii and Rezakhani, PRA 2017](https://doi.org/10.1103/PhysRevA.95.032336), [Eqs. 5–7](https://arxiv.org/pdf/1704.02858#page=2), formulate moment reconstruction. [Cooper et al., NJP 2015](https://doi.org/10.1088/1367-2630/17/3/033041), [Figs. 1 and 7](https://arxiv.org/pdf/1410.6920#page=4), apply tomography to a conditional Fock-state filter. Compare [Wang and Chau, October 2026 preprint, p. 2, point 2](https://arxiv.org/pdf/2610.04581#page=2) on predicting Fock statistics from probe settings. [33O](../ActionScale/bins-protocol.md) and [36I](emission-protocol.md) include earlier searches and finite scores.
* [Goyeneche et al., PRL 2015](https://doi.org/10.1103/PhysRevLett.115.090401), [Eq. 3 and following discussion](https://arxiv.org/pdf/1411.2789#page=2), reconstruct pure states using neighboring coherences and identify failures at zeros. [Baldwin, Deutsch and Kalev, PRA 2016](https://doi.org/10.1103/PhysRevA.93.052105), [§II](https://arxiv.org/pdf/1510.02736#page=2), address uniqueness among positive matrices. Credit all tomography, phase stepping and matrix completion methods. The application is to the specific phase prediction after resonant exchange, with access only to the first field moment and success count. The public literature and web searches, including predecessors and later applications, are partial. No claim of priority.

## Frozen comparison

* Primary case $K=9$ in 38U. Use coherent states of known phase and mean photon numbers 1 and 6. Condition the optical **score** on rotor momentum one by scoring zero on every other launch. Mix the surviving mode with a coherent reference of mean 4 in a balanced mixer. Count both ports at relative phases $0,\pi/2,\pi,3\pi/2$. Estimate the output mean divided by input amplitude at both settings, denoted $F_1,F_6$. Test the signed area $\mathrm{Im}(F_1\bar F_6)$ against zero for any one-step response with nonnegative amplitudes and a common delay. Keep the primary pair even if sensitivity is poor. Compare identical survival probabilities. Include deliberate brightness-dependent phase, a phase-insensitive meter and an invisible ancillary memory. Hold out means 0.5, 2, 4, 8 and 10.
* Use the midpoint for the two predicted areas, family risk 0.01 over all estimated components, adverse bias 0.002 per normalized component. Count all trials. Bound tails of the optical score, give a sufficient sample size if resolved, and compare with the earlier direct test. A reference delay varying between settings is a systematic error. Test distinguishability and full phase reconstruction separately.
* Check balanced mixing by an independent optical propagation from complex output amplitudes, with brightness, number cutoff and rotor cutoff varied separately. Target absolute $10^{-9}$ for resolved primary moments. Compare full rotor and resonant pair. Retain counterexamples for arbitrarily many brightnesses. Do not interpret a single intensity contrast as a test of the Born law.

## Search ledger

n9887–90 used literature search. The rest used web search.

~~~text
n9887  quantum process tomography optical photon subtraction coherent illumination mean quadrature measured output moments photon nonlinear phase transfer conditional gate inference Fock matrix
n9888  coherent state process tomography moments homodyne reconstruction single moments phase coherence photon subtraction modes probabilistic quantum processes
n9889  coherent state probes conditional photon subtraction reconstruction kernel dependence weak holography interference visibility pure instrument adjacent matrix elements tomography
n9890  density matrix completion nearest neighbors intensity optical quantum state purity certification adjacent coherences saturation Cauchy Schwarz visibility
n9891  site:arxiv.org coherent state quantum process tomography Rahimi Keshari conditional photon subtraction moments output expectation value quadratures process tensor
n9892  site:arxiv.org coherent state process tomography moments normal ordered coherent optical phase process conditional photon addition subtraction trace nonpreserving detection
n9893  site:arxiv.org phase-sensitive optical holography quantum operation conditioned photon subtraction output interference heralded conditional mean reference phase shift coherence fidelity photon
n9894  site:arxiv.org quantum state preparation adjacent coherence incomplete tomography positive semidefinite matrix completion pure state saturation neighboring elements
n9895  site:arxiv.org conditional loss quantum process tomography optical coherent illumination finite samples decoy intensities normal phase mean incomplete process output photon subtraction 2024 2025 2026
n9896  site:arxiv.org optical coherent state tomography finite samples estimation photon number expectation measurement bounds decoy sources 2025 2026 Fock
n9897  site:arxiv.org time delay invariant holography phase intensity changes mean phase Kerr medium transmission phase reference Susskind Glogower photon subtraction two intensities measurement
~~~


## Completion check following the numerical examples

29 December 2026 UTC. After testing hidden memory and before classifying exact identification, checked equivalence to positive semidefinite matrix completion on a path. See [Dreyer, manuscript, Theorems 5.1–5.2](https://arxiv.org/pdf/2112.03758#page=10) for Schur complements and one constructive completion. The uniqueness of a determinant maximizer concerns an extra optimization choice. Here ask when **every** compatible set of ancillary states gives the same optical map. Treat the path argument as elementary matrix completion.

~~~text
n9898  positive semidefinite completion uniqueness chordal graph path partial correlation matrix rank singular adjacent saturation unique completion clique separators Barrett Johnson
n9899  site:arxiv.org unique positive semidefinite completion partial matrix chordal graph uniqueness rank separator clique PSD path graph correlation
n9900  site:arxiv.org decoy quantum process tomography interpolation finite Poisson moments truncated unbounded input nonuniqueness Vandermonde coefficients extrapolation
n9901  "unique positive semidefinite completion" "chordal" Laurent Varvitsiotis stress matrix graph path zero correlation determinant unique PSD completion every edge
n9902  "unique semidefinite completion" chordal PSD graph sufficient condition clique rank minimal separators positive semidefinite completion framework
~~~
