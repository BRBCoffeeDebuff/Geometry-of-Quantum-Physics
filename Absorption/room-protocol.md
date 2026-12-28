# 30J · Do two accepted labels need many unresolved states?

28 December 2026 UTC · [Source a954475](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a9544754f2d64a3eb0bf156499106a46c928e38c) · [Earlier construction](comb-proof.md)

## Question and screen

The [30I design](comb.md) grows both the number of initial energies and the number of orthogonal outputs at **one** total behind a valid label. Can one keep a fixed positive correct-minus-wrong advantage as the unknown quadratic phase range grows while restricting that second resource only? Count the whole accepted output including any environment. Keep the initial span fixed, allow any energy law within it, and keep the variable residual energy separate from the number of directions at a fixed total.

* [Rastegin, Quantum Information Processing](https://doi.org/10.1007/s11128-009-0128-7), [Theorem 4.1, Eq. (4.6)](https://arxiv.org/abs/0903.4543) identifies sums of the largest distinguishability contributions using effects of trace at most one. [Ky Fan principle, Eq. (2.13)](https://arxiv.org/abs/0912.5149), [published](https://doi.org/10.1007/s11128-010-0184-z). Treat the optimal finite-rank score for given matrices as known. Here the rank counts a refinement of two public labels and there is an unbounded rank blank.
* [Malabarba et al., PRE 2014](https://doi.org/10.1103/PhysRevE.90.012121), [Theorem 1, Eqs. (6)–(8)](https://arxiv.org/abs/1402.1093) is a close bound by low rank and purity of a finite-time average. It compares a state with its equilibrium under a Hamiltonian, using concentration of its spectral measure. See also [Short and Farrelly, Theorem 1](https://arxiv.org/abs/1110.5759), [NJP](https://doi.org/10.1088/1367-2630/14/1/013063), [García-Pintos et al., Theorem 6](https://arxiv.org/abs/1509.05732), [PRX](https://doi.org/10.1103/PhysRevX.7.031027) and [later review](https://doi.org/10.1007/978-3-319-99046-0_18). Here the two labels share the same random coefficient. A single state's concentration bound may fail for a clock with atoms. Try using the difference of the averaged states directly, integrated over the conserved total. Dispersion averaging does not represent elapsed receiver time.
* [Pellonpää, Foundations of Physics](https://doi.org/10.1007/s10701-013-9764-y), [§§II and IV, Theorem 1](https://arxiv.org/abs/1206.2506) separates effect multiplicity from Kraus rank. [Van Enk, 2017](https://doi.org/10.1088/2399-6528/aa90ce), [Eqs. (3)–(5)](https://arxiv.org/abs/1705.09640) relates effect purity and dimension. [Nunn et al., PRL](https://doi.org/10.1103/PhysRevLett.101.260502), [p. 2, capacity before Fig. 1 and the normal kernels below](https://arxiv.org/abs/0807.1250), count singular directions of a memory with high mean storage and retrieval efficiency. Here one need only absorb and label the time. No faithful retrieval of the frequency or an arbitrary state is demanded.

Search included continuous-spectrum equilibration, rank-constrained measurements, photon detectors, memory modes and time-bandwidth arguments, including later references and citation searches. Some papers were available only through indexed abstracts, including recent hardware papers. No priority conclusion. The open comparison here is a uniform limit over arbitrary initial clocks for this particular averaged time-label score.

## Frozen test and assumptions

Use 30I with a stationary closed receiver, fixed total range, arbitrary blank subspace, and independent time labels and dispersion. Distinguish two nondegenerate accepted states **per total** from two visible labels of any multiplicity. Keep all failed or invalid trials at zero. Quantum mechanics predicts the same bounds. Classical coherent modes have the same linear algebra up to intensity readout. They alone do not predict these counts.

* Test equal and irregular clock laws, a single energy, and a discretized continuous reference. Scores at D = 0, 16, 64, 256 and withheld D = 91. Test one, two and unrestricted output directions per label with 4, 8 and 16 input sites, with 7 held out. Check a direct phase integral against the averaged operator, energy sectors against refined quadrature, swapped outputs, complete clock dephasing and a reader told the coefficient. Target $10^{-9}$ for matrix identities and $10^{-6}$ absolute for resolved integrated scores. Separate energy discretization from quadrature. No extrapolation from finitely many clocks constitutes a proof.
* One prospective comparison with independent triangular dispersion on [−8192,8192]. Challenge one accepted direction per label at each total for an arbitrary initial clock of span .75. Compare the 30I construction with 32,768 sites. Use 65,536 independent launches, reject at signed sum at least 5,800 with the 30I energy and vacuum checks and .003 adverse mean bias. Require size at most .01 and power at least .95. Withdraw if the bounds fail or the bias cannot be certified. These choices assume ideal resolving interactions. State explicitly which are speculative.

## Search ledger

~~~text
m5417  number of orthogonal accepted modes rank measurement output degeneracy stationary detection photon time energy dispersion cancellation discrimination unknown spectral phase hidden memory
m5418  time bandwidth product capacity multimode quantum memory rank singular values orthogonal modes spectral dispersion photon frequency pulse processing number of modes delay
m5419  output multiplicity quantum measurement energy preserving operations rank constraint conservation law discrimination effects rank one pointer measurement Kraus dimension multiplicity reference
m5420  upper bound distinguishability Hilbert Schmidt rank restricted effects quantum state discrimination Cauchy Schwarz trace distance measurement rank binary score
m5421  rank constrained measurement distinguishability low rank orthogonal accepted projection inconclusive quantum binary hypothesis testing Ky Fan
m5422  temporal modes photon detector POVM rank entropy Propp van Enk discrimination time frequency quantum capacity mode selective photodetection
m5423  distinguish time bins unknown group delay dispersion averaged state post measurement output rank cancellation wavepackets Fourier reference quantum receiver time bandwidth
m5424  Michael Landau Pollak necessary dimension signals time bandwidth approximate n width unknown dispersion finite time bandwidth rank subspace effective degrees of freedom
m5425  quantum measurements time independent energy conserving operations measurement nondegenerate output multiplicity time phase coherent reference system Wigner Araki Yanase effect rank eigenvalue
m5426  frequency dependent phase unknown spectrum coherence number of modes group delay dispersion temporal mode photon measurements mixedness quantum pulse detection 2025 2026
m5427  quantum coherence effective dimension time averaged distinguishability energy gaps purity equilibration Short Farrelly bounds rank observable energy dephasing finite times
m5428  bounds low rank projectors equilibration typical measurements distinguishability finite time Schwartz energy gap states Malabarba Garcia-Pintos
m5429  finite time equilibration bound rank initial apparent energy gap Short low rank projector observables 2024 2025 2026 dimension purity IPR
m5430  photodetection POVM rank frequency bin degree of freedom mode projector unitarity subspace internal memory detection efficiency Schmidt mode selective dispersion 2025 2026
m5431  'Quantum systems equilibrate rapidly for most observables' low rank projectors energy gap finite time bound 2025 2026 continuous spectra pure states equilibration
m5432  'Photodetector figures of merit in terms of POVMs' bandwidth effective modes rank detection purity applications single photon detector number modes unitary limit
m5433  partitioned trace distance distinguishability low rank measurement effects partial spectral sum Rastegin Ky Fan norm projections discrimination pairs density operators quantum hypothesis testing low rank constraint
m5434  time energy dispersion averaging opposite frequency phases Hilbert Schmidt norm distinguishability memory modes one photon number selectivity efficiency temporal modes rank detectors passive limits quantum pulse gate
m5435  'time-bandwidth' singular values optical memories photon optimal capacity quantum memory multimode Nunn 2008 number of modes
m5436  equilibration low rank continuous spectrum energy gaps finite time distinguishability observables quantum systems degeneracies unresolved phase bounded support unknown dispersion
~~~
