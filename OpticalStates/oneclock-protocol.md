# 46J · Can one local delay detect partial deposits?

30 December 2026 UTC · [Source c194381](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c194381b93b9b502e4f9fde734dd35b0ad298dda) · [Plan](../RESEARCH_PLAN.md)

## Narrow comparison

[46I](splitloss-proof.md) permits arbitrary divisions of a fixed loss. [37I](local-proof.md) already uses a Ramsey test with random input and pad phases and classical label corrections to check complete payments on a full-support input. We now assume a narrower input and balance. A known energy budget $E=b\omega$ and initially empty bodies fix $0\le X=H_M/E\le1$ in the final local record, without a spacing assumption. Test an unknown distribution on the two endpoints against at least fraction $\alpha$ of all launches with $X\in[\delta,1-\delta]$. Compare one controlled delay per fresh launch up to one period, no coherent memory between launches. Determine the best single-setting probability separation and the best ideal asymptotic error exponent, allowing classical feedback in the latter. Test sensitivity to bad calibration and aliasing. Include the possibility of measuring the endpoint weights separately.

## Earlier and neighboring results

* [Goold et al., Eq. (6)](https://arxiv.org/pdf/1401.4088#page=2) ([PRE](https://doi.org/10.1103/PhysRevE.90.020101)), [Mazzola et al.](https://doi.org/10.1103/PhysRevLett.110.230602) and the [37I screen](local-protocol.md) already give the characteristic function method. [Field-detector heat distribution, preprint](https://arxiv.org/abs/2609.06185) uses an interferometric formulation. With an initially sharp zero, a single final rotation suffices. This does not require reversing the unknown device.
* [Acín, unitary distinguishability](https://doi.org/10.1103/PhysRevLett.87.177901) treats overlap minimization for a pair of unitary evolutions. [Audenaert et al., quantum Chernoff bound](https://doi.org/10.1103/PhysRevLett.98.160501) treat state discrimination. [Composite channel discrimination](https://arxiv.org/abs/2303.02016) considers more general strategy classes. [46F §4](oneshell-proof.md) supplies the elementary transcript argument. [Levitin and Toffoli, Thm 1](https://doi.org/10.1103/PhysRevLett.103.160502) and [more recent saturation analysis](https://doi.org/10.1016/j.physleta.2026.131465) address speed-limit equality under moment constraints. Here the deposit law has a support bound, no known mean.
* Screened arc discrimination, characteristic functions, bounded spectra, fractional transfers, heat, parity, energy filters and subsequent work. Some sources available only in indexed excerpts. Treat the interferometer and elementary harmonic moments as prior methods. The precise comparison concerns optimal robust separation of these composite hypotheses and one-period cost. No priority claimed.

## Before simulating

1. Use the full rotation interval $0\le\theta\le2\pi$. Specify exactly what is controlled and what the measurement can reveal. Try a fake gate, extra work, a continuous deposit arbitrarily close to an endpoint, loss of coherence and a delayed optical phase without access to the meter. Compare against direct calorimetry and classical phase readout.
2. Propagate a joint quantum state with a controlled phase, including entanglement with the other body. Compare signs and probabilities with analytic formulas. Search both time and readout angle independently by grids and refinement, using $\delta=.1,.25$ and held-out .4. Target $10^{-9}$ absolute error for exact rates and refined optima. Compare finite error exponents and include deliberately broken delays.
3. Use $\delta=.25$ and $\alpha=.2$ as the sole prospective decision. At a full period bound effective phase error including bandwidth by .04 radian, common visibility in [.98,1], remaining absolute probability bias .003 including missed trials and contamination outside the energy budget. Compare one fixed threshold using exact binomial tails with directional errors at most .01 in the independent model. Every trial gets a bit. Alternate delays serve as numerical checks only. No claim of experimental feasibility without independent Hamiltonian calibration.

## Queries

~~~text
1 phase interferometry full counting statistics detector local energy exchange Ramsey experiment measuring characteristic function photon heat absorbed calorimeter quantum thermodynamics
2 geometric quantum speed limit characteristic function support energy spectrum saturation two energy levels mean half Margolus Levitin orthogonality boundary arc
3 site:arxiv.org quantum heat full counting statistics calorimeter characteristic function interferometric measurement heat distribution ancilla Ramsey energy statistics heat exchange single bath
4 site:arxiv.org ancilla interferometric characteristic function energy exchange heat absorbed distribution Ramsey Tasaki Dorner Mazzola
5 site:arxiv.org characteristic function zero first time supported probability distribution extremal half period sin bound energy range quantum survival probability semicircle
6 site:arxiv.org time energy quantum speed limits orthogonalization fastest energy bandwidth two levels bound stability Tian Margolus Levitin half period
7 site:arxiv.org partial fractional charges probability distribution fractional charge counting statistics integer quantization characteristic function 2pi periodic finite detection Ramsey
8 site:arxiv.org clock energy eigenvalues expectation sin lower bound partial energy detector interior spectral weight support bound positive sine phase estimation
9 site:arxiv.org Ramsey interferometry photon parity cavity QED single atom measure parity dispersive coupling microwave quantum state energy characteristic function photon
10 site:arxiv.org spectral width maximum minimum eigenvalue orthogonalization time overlap cos half angle Fleming quantum speed limit semicircle bound mean expect
11 site:arxiv.org single time energy verification quantum phase characteristic function support arc trigonometric moments tight interval estimates bandlimited probability bound expectation e i phi
12 site:arxiv.org local heat interferometric probe Ramsey phase thermodynamic distribution fractional energy single photon heat detector measurement clock bound
13 site:arxiv.org discrete energy GKP spectroscopy unitary spectral gap arc convex hull quantum phase discrimination semicircle Acin orthogonality
14 site:arxiv.org heat distribution Ramsey interferometry quantum energy changes measurement of heat distribution 2026 Calorimeter Dorner Goold
15 site:arxiv.org binary hypothesis minimax channel discrimination convex hull unitary mixtures one qubit energy interval composite hypotheses robust quantum phase estimation promise gap rotation
16 site:arxiv.org Acin statistical distinguishability unitary operations convex hull shortest arc rotation single input phase
17 site:arxiv.org energy phase estimation filter single qubit eigenvalue intervals one step controlled evolution optimization gap polynomial phase detection QSP
18 site:arxiv.org quantum thermodynamic work characteristic distribution bounded support statistical testing first trigonometric moment lower bound heat fractional visits semicircle convex hull optimal time
19 site:arxiv.org simple spectral gap tests quantum complexity verification eigenstate energy threshold phase evolution optimized Ramsey one qubit phase detection
20 site:arxiv.org quantum channel discrimination phase shift unknown eigenvalue unambiguous phase detection single qubit Chernoff null adaptive spectroscopy controlled one query orthogonality probability
21 site:arxiv.org quantum nondemolition Ramsey testing occupied excitation fractional charge quantization visibility statistics phase 2pi periodicity integer charges counting field
22 site:arxiv.org characteristic function Ramsey binary verification fidelity spectrum phase gate width half turn Helstrom Chernoff energy dephasing spectroscopy 2026
~~~
