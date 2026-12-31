# 29D · Can one input establish a translation law?

28 December 2026 UTC · [Source e359124](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e359124e79685138a9d0889b528f4e14a83f6eec) · [Origin of this assumption](loop-proof.md) · [Earlier search on the instrument](loop-protocol.md)

**Claim to test.** Assume only two strongly continuous one-parameter unitary groups of calibrated pushes, an input vector and ideal comparison of the two orders. Does perfect fringe contrast for all rectangles on that input force a phase proportional to signed area and a Weyl relation on the states made by the pushes? No phase formula supplied. Seek finite-error statements and a counterexample to any unjustified extrapolation.

## Precedents and limits of the search

* [Shemesh, Linear Algebra Appl. 1984](https://doi.org/10.1016/0024-3795(84)90085-5), Theorem 3.1 as reported in [Jamiołkowski and Pastuszak, Theorem 1.1](https://arxiv.org/abs/1306.0083), uses the common kernel of commutators of powers of two matrices. The latter [published extension](https://doi.org/10.1080/03081087.2013.865734), manuscript Theorem 2.4(1), proves invariance for kernels built from commutators of ordered products. See also [Białończyk et al.](https://doi.org/10.1063/1.5027616), [§III](https://arxiv.org/abs/1711.02354), on channels. Treat invariance in the commuting case as familiar. Here phases are unknown, controls are continuous and the Hilbert space may be infinite.
* [Ozawa, Foundations of Physics](https://doi.org/10.1007/s10701-010-9462-y), [Theorems 1 and 2](https://arxiv.org/abs/0911.1147), relates joint determinateness to common eigenstates and a joint distribution. [Digernes and Varadarajan](https://doi.org/10.1142/S021902570400175X), [§3.2](https://arxiv.org/abs/math/0409299), derive an alternating bicharacter from the multiplier of a projective representation. **Closest algebraic step.** The existence of a scalar multiplier on a space of states is just what we must justify here. Once justified the representation theory in 29A applies.
* [Chubb and Flammia, J. Math. Phys.](https://doi.org/10.1063/1.4998921), [Definition 1 and Theorems 1–2](https://arxiv.org/abs/1608.02600), study finite-dimensional twisted commutation and approximate symmetries restricted to a ground space with a gap. [Meyer et al.](https://arxiv.org/abs/2508.01071), preprint, Theorem 1, use entangled systems in finite dimension. Neither apparatus is this trusted, single-system test with two additive pulse axes. Stability of approximate additivity on restricted domains has its own literature. See the Skof result quoted in [Jung and Park, Taiwan. J. Math., p. 1504](https://doi.org/10.11650/twjm/1500404881), search excerpt only. Give the interval estimate explicitly without claiming a sharp constant.
* For conventional displacement loops, phase-sensitive order interference and their classical analogues see [the 29A search](loop-protocol.md) including Pikovski, Song, Yin and Armata. Use the same physical controls in both arms. A path-dependent phase reference can counterfeit a nonzero slope. Matched contrast alone cannot rule it out.
* Screened commutators on states, matrix powers, common invariant spaces, geometric phases, projective representations, approximate tests and later applications. Used open manuscripts for theorem numbers, publisher metadata and some indexed excerpts. No exhaustive citation index or priority claim. The question remaining from this screen concerns the unknown scalar on one ray, propagation to accessible states and what remains testable for finite controls.

## Comparison before calculation

1. Try to force the scalar phase first and then the operator relation. Check sign by reversing one push. Test zero slope, a disconnected set of pushes, a bounded continuous window, a regular grid, axis addition, relative phase errors and unobserved sectors. Seek a bound for a specified finite sequence from directly compensated fringes, even if global robustness fails.
2. Compare ideal translations and phase ramps against ordinary linear wave optics with a sinusoidal phase ripple, all with the same normalized input on a unit interval. Nominal slope .90 rad per area. Ripple amplitude 1.20 rad for one vertical step, period one horizontal step. Calibrate only at integer horizontal shifts. Hold back half a step at unit vertical setting. Use a unitary spatial propagation by Fourier shift against an independent integral and a closed form, double mesh at least twice, nominal tolerance $10^{-9}$. Keep signed complex fringe and dark output separately. Test an irregular closed path and weak quadratic phase distortion as a second check of the bounds. No use of a commutation law to evolve the field.
3. Compare the held-out dark fraction with one binary threshold at size .01, power .95 and total bounded bias .01 per model. Independent input trials only, no conditioning on successful detection. Other controls are diagnostics. A rejection challenges the calibrated phase law and apparatus together. Both classical coherent propagation and standard quantum theory with the same transformations can produce the fringes. Do not infer an energy quantum.

## Search ledger

~~~text
m4369  "Weyl relations" "cyclic vector" hold on vector Weyl relation on a single cyclic state Weyl operators commutation canonical pair representation
m4370  state dependent Weyl commutation hold on one state implies on cyclic span unitaries group action commutator phase Heisenberg group representation
m4371  "state-dependent" "Weyl relations" robust self testing quantum oscillator canonical commutation infinite-dimensional continuous variables phase space displacement self-testing
m4372  "state-dependent commutation" "on the state" extends to arbitrary words generated cyclic vector commutation state-dependent operators Weyl representations self test
m4373  "on a cyclic vector" "commutation relations" Weyl relations algebraic quantum field theory CCR vacuum phase conditions single generator
m4374  "projective" "cyclic vector" Weyl cocycle representations scalar commutator central extension group positive definite Weyl CCR unique geometric phase state
m4375  "state-dependent" "Weyl" approximate Pauli commutation phase low degree generator representation self-testing Weyl-Heisenberg group noncommuting unitaries
m4376  operator commutation on one state all powers unitaries extend to cyclic subspace common eigenvector commutator phase Weyl powers q-commuting matrices
m4377  "commutators of powers" "common eigenvector" Shemesh common invariant subspace matrices unitaries q commutation phase powers relation kernel cyclic span
m4378  "q-commuting" "Shemesh" common invariant subspace commutator powers Weyl unitaries matrix pair on subspace q commutation
m4379  "joint determinateness" "commute in a state" all spectral projections cyclic subspace Ozawa unbounded observables commutativity common invariant subspace
m4380  "commutativity in a state" unitaries Weyl functions cyclic subset quantum observables Ozawa state-dependent product formula weak commutativity projections
m4381  "commuting on a state" all operators group product of powers unitary two projections cyclic subspace rotations commutation on state transitivity approximate representation
m4382  "canonical commutation" single vector exponentiated weak Weyl relations quantum characteristic function closed displacements GNS Stone von Neumann continuous selftesting
m4383  Weyl CCR finite precision bounded energy canonical commutation self testing continuous variable quantum verification displacement operators approximate on state
m4384  "almost commuting" Weyl matrices state norm local consistency approximate commutation group representations stability Gowers Hatami twisted pair Hamiltonian witness
m4385  "geometric phase" "Weyl" optical closed loop displacement experiments certify commutator on vacuum nonlinear interactions missing phase calibration imperfect pulse repeated state
m4386  "Fejer" approximate scalar phase Weyl pair almost commutation bounded products clock shift finite dimensional approximate Weyl relations truncation
m4387  direct testing of Weyl commutation relation using quantum switch conditional oscillator displacement single probe input phase arbitrary path group commutator
m4388  "quasi-commuting" unitary twist approximate pair quantum clock Weyl operators state approximate commutator finite dimensions lower bounds Regev Chubb Flammia
m4389  operator algebra "Weyl relations" on a vector orbit von Neumann algebra Weyl pair multiplicative equality group property local commutator
m4390  quantum phase displacement loop robustness commutator witness state single vector additional primitive operations GNS representation tomography phase space Weyl covariance
m4391  commutativity in a state "commutator" state vector functions projection-valued spectral measure equivalence Ozawa operator joint probability cyclic subspace 2026
m4392  "Shemesh" "common eigenvector" kernels of commutators A k B l invariant subspace theorem matrix powers proof arxiv
m4393  "state-dependent" "commutation" all powers contractions commutation on cyclic subspace two self-adjoint unitaries Ozawa Theorem projectors Hilbert space
m4394  "commute in" state spectral measures "cyclic subspace" X Y projections state-dependent commutation quantum Ozawa probability determinate observables theorem
m4395  PVM joint determinateness Ozawa cyclic space "commute" all projection generators commuting on a state H Gudder simultaneous measurability
m4396  "scalar commutator" one vector Weyl operators bicharacter one parameter groups commute up to a phase preserving common eigenvector all powers
m4397  "scalar commutators" Heisenberg group unitary representations commutator on a common vector all translations character bicharacter
m4398  unitary groups commutator phase on one state common eigenvector strongly continuous one parameter groups Weyl delta group canonical commutation on state cocycle
m4399  "commute up to a phase" "bicharacter" one-parameter unitary groups representations Pauli Weyl central phase uniqueness cyclicity orbit group states commutator
m4400  geometric phase group commutator parallel transported phase cocycle Berry group symmetry displacement ordered rectangle closure state Bargmann phase projective representation
m4401  projective representation multiplier bicharacter unitary commutators Heisenberg group translation dipoles Stone von Neumann theorem Mackey abelian groups Weyl relations derivation
m4402  "commutator bicharacter" projective representation locally compact abelian group multiplier continuous classification Weyl system
m4403  approximate state-dependent scalar commutator one vector Cauchy functional equation stability unitary projective representation Weyl relations
m4404  group orbit commutators preserve ray rectangle holonomy implies constant curvature homogeneous phase space projective representation central commutator harmonic oscillator unitary
m4405  unitary representation Heisenberg group representations canonical commutation from phase space translations symmetries vacuum coherent states commuting group quotient ray generator elementary derivation
m4406  "loop" "geometric phase" robust Weyl relations approximate scalar commutator quantum self test state dependent on vacuum uncertainty displacement operation continuation 2026
m4407  "additive" function stability on compact interval Hyers-Ulam Cauchy equation approximate bicharacter real phases continuous restricted domain constants
m4408  "Shemesh" 1984 common eigenvectors two matrices theorem maximal invariant subspace commutation generalized arxiv Jamiołkowski Pastuszak
m4409  "common invariant subspace" q commutation criterion Shemesh theorem matrices Weyl commutation q-commute on vector common all powers
m4410  "commuting in a state" "cyclic subspace" spectral projections state Ozawa 2004 2026 joint determinateness criterion commutator functions theorem
m4411  "restricted domain" Cauchy local Hyers Ulam theorem stability additive function bounded interval real Skof constant doubling
m4412  "bounded interval" "stability of the Cauchy" function on [0,1] restricted domain Hyers Ulam additive approximate constants
m4413  "weyl relations" local "unitary groups" analytic vectors canonical commutation local interchange operators supporting vector commutation Neumann
m4414  "scalar commutator" two strongly continuous unitary groups commutation relation Bargmann on rays eigenvalue exponential commutator product proof
m4415  two non commuting unitary operators commutator has eigenvector all powers common invariant subspace projective commutation q-commuting cyclic pair self test Weyl
m4416  "phase" "cyclic vector" commutation relations ray stabilizer projective unitary representation alternating cocycle local bilinear form coherent states Lie group geometric phase translates homogeneous curvature
m4417  "phase-space" unitary commutator geometric phase loops position translation finite angular local coherent path phase witness geometry optical noncommutativity pulse covariant Heisenberg group multiplicative commutator
m4418  Hyers Ulam restricted bounded interval theorem Skof 1983 Tabor stability Cauchy equation bounded domain additive function x+y interval theorem Jung restricted interval
m4419  Hyers Ulam on compact interval stability Cauchy equation approximate bicharacter cocycle local projective unitary representation on state displacement loops
m4420  Weyl displacement order phase nonlinear quadrature grating phase interferometry periodic phase translation Bessel fringe Talbot dephasing phase grating
m4421  Weyl commutation all powers up to phase common eigenvector Shemesh quantum plane deformed q matrices common invariant subspace 2026
m4422  generalized Shemesh criterion common invariant matrices Pastuszak DOI Theorem 2.4
m4423  Digernes Varadarajan Models for the irreducible representation of a Heisenberg group publication DOI
~~~
