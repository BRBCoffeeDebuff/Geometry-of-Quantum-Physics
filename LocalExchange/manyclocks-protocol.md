# 68J · Can hidden internal clocks hide a fractional turn in a nearly perfect fringe?

31 December 2026 UTC · [Source 2c842c00](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2c842c00bd1afe38a0a353038a226f2e16de0d31) · [Plan](../RESEARCH_PLAN.md)

## Smallest question

Replace the [single phase](twocaps.md) by a continuous unitary return $U(t)$ on an unknown finite number of channels, for a sweep of loops with cap area fraction $0\le t\le1$ and identity at both ends. Use the equal-weight fringe $\mathrm{tr}(U)/r$. Test whether a fractional integrated mean turn (determinant winding divided by dimension) forces a visible dip independent of dimension when an independent bound is supplied on the **mean squared spread of turn rates**. The spread is geometric cost per channel, in turns squared on a unit interval. No correspondence to a physical action is given. Try a finite grid and a deliberate alias between grid points.

## Prior work and access

* [Khoury et al., (11) and following paragraph](https://arxiv.org/pdf/1711.01890#page=2), [PRA 97, 042343](https://doi.org/10.1103/PhysRevA.97.042343), already give the normalized trace boundary for SU(d) through maximally entangled overlap. Its lowest radial maximum is $1-2/d$. After removing the determinant phase a nontrivial center endpoint must cross such a direction or pass through zero. This fixed-dimension obstruction is prior work. They cite Milman and Mosseri for qubits. [Matoso et al., Fig. 3](https://arxiv.org/pdf/1706.02415#page=4), [PRA 94, 052305](https://doi.org/10.1103/PhysRevA.94.052305), examine photonic qudits.
* [Sugawa et al., (1) and subsequent trace definition](https://arxiv.org/pdf/1910.13991#page=2), [npj Quantum Information](https://doi.org/10.1038/s41534-021-00483-2), measure matrix transport. [Yu, Herzog-Arbeitman and Bernevig, Appendix on non-Abelian Stokes and Wilson loop winding](https://arxiv.org/pdf/2501.00100#page=10), [journal DOI](https://doi.org/10.1103/mp2c-zzkt), relate total absolute eigenphase change to quantum geometry. [Fine, Thm. III.1 and introduction](https://arxiv.org/pdf/math/0002072#page=2), [JMP](https://doi.org/10.1063/1.533348), relates path energy and curvature on surfaces. These are neighboring costs. No equivalence to optical energy assumed.
* [Pang and Brun (16)](https://arxiv.org/pdf/1504.07718#page=4), [PRA 92, 012120](https://doi.org/10.1103/PhysRevA.92.012120), bound postselection probability in terms of weak value and variance. [Parks, pointed phase discussion pp. 10–11](https://arxiv.org/pdf/1304.2562#page=10), [book chapter](https://doi.org/10.1007/978-88-470-5217-8_18), links overlap phase and weak energy. The pointwise argument is standard. Seek the integrated, unknown-dimension comparison for a closed trace measurement at finitely many cap areas. Searches included later Wilson loop results, citing work, phase speed limits and sampling. Retrieved texts and indexing only. Absence of an exact match confers no priority.

## Comparison fixed before proof and computation

Assume absolutely continuous paths and a certified integrated normalized variance budget. Try Cauchy–Schwarz after removing the common phase, then bound missed dips between samples. Benchmark distance to the nearest integer at least .49 and budget at most .30. Use 64 equal intervals, a signed quadrature per point independently aligned or fixed in advance, .015 absolute total systematic tolerance, false and miss below .001 each for rejecting this family against a perfectly aligned unit fringe. Control all errors for the entire scan. If no useful test survives, record why. Equal weights and independent calibration are hypotheses. Compare standard control interferometry, a classical multi-arm average and a scalar phase. Deliberately break weight balance and the rate budget.

Check a split spectrum, a concentrated winding, a moving eigenbasis, a common basis change and reversal. Compare matrix increments with an independent analytic rate or derivative and refine grids separately from trial noise. Require $10^{-9}$ on algebraic identities and five standard errors for simulated diagnostics, seed 68010. Assess whether the variance budget does more work than topology.

## Search log

~~~text
site:arxiv.org Wilson loops eigenvalues flow winding Chern number determinant phase spectral flow theorem bands
site:arxiv.org non-Abelian holonomy Wilson loop geometric phase visibility trace interferometer mixed states Chern number fractional
site:arxiv.org "antipodal" unitary projective unitary geodesic noncontractible diameter systole PU(n) eigenvalues determinant winding
site:arxiv.org noncontractible loops projective unitary group PU(n) trace modulus Fubini Study distance entanglement fractional topological phases
site:arxiv.org "visibility" topological phase fractional maximally entangled qudits zero overlap SU(d) trace boundary
site:arxiv.org projectively flat complex vector bundle S2 curvature proportional identity determinant sphere line bundles gauge connection
site:arxiv.org unitary discrimination convex hull origin eigenvalues antipodal perfectly distinguishable tracenorm
site:arxiv.org Yang Mills connections two sphere holonomy energy loop group winding determinant holonomy map Gravesen
site:arxiv.org 2025 bound Wilson loop winding quantum metric lower bound non abelian spectral flow Chern
topological phase fractional SU(d) trace "visibility" minimal visibility crossing 1-2/d maximally entangled states locus overlap
site:arxiv.org maximally entangled qudits "topological phases" "visibility" trace locus fractional minimum fractional evolution Khoury Milman Cartan
site:arxiv.org "boundary" "overlap" evolution maximally entangled qudits topological phase "2/d" visibility trace hypocycloid
site:arxiv.org SU(d) "hypocycloid" normalized trace paths phase gate fundamental group visibility
site:arxiv.org "Yang-Mills" "energy" sphere holonomy map loop group Gravesen Swoboda energy inequality
site:arxiv.org Chern number eigenvalues of Wilson loop continuously ordered theorem smooth 2026 Berry Abelian phase determinant
site:arxiv.org speed limits "visibility" "geometric phase" mixed states phase variance Mandelstam Tamm trace winding number
site:arxiv.org geometric phase area isoperimetric winding velocity open curves Pancharatnam phase overlap quantum speed limit variance
site:arxiv.org Wilson loops trace determinant "winding" energy cost trace visibility curvature bound measure unpolarized
site:arxiv.org quantum speed limit accumulated geometric phase visibility interferometer dynamical phase changing contrast trace unitary
site:arxiv.org projective unitary cyclic evolution "geometric phase" Hilbert Schmidt speed limit holonomic gates isoholonomic inequality time energy
"Intrinsic bounds of a two-qudit random evolution" overlap visibility phase maximally entangled qudit 2024 2025 citations
site:arxiv.org optical mixed states gauge invariant geometric phase argument derivative visibility tangent Pancharatnam connection Pati phase uncertainty
site:arxiv.org measurement winding number sampling error speed phase winding finite sampling unitary matrix visibility topological invariant Lipschitz
"geometric phase" "visibility" Pati instantaneous rate change relative Pancharatnam phase uncertainty bound tangent weak value visibility geometric phase
site:arxiv.org "weak value" "postselection probability" variance bound anomalous weak values Cauchy Schwartz inequality weak value squared
site:arxiv.org "weak value" Berry connection geometric phase weak energy phases Pati time optimal instantaneous weak energy
site:arxiv.org geometric phase "quantum speed limit" cyclic geometric phase pure states Hörnedal Sönnerborn time optimal holonomic gate
site:arxiv.org geometric bound action accumulated geometric phase visibility minimum maximum overlap reference state strong weak value tradeoff 2026
~~~
