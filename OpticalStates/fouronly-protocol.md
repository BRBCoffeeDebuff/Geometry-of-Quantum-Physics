# 58B · Can the spare mode be removed?

31 December 2026 UTC · [Source 79451fd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/79451fd2c75f283ef70d43e032a792a23a280f8f) · [Plan](../RESEARCH_PLAN.md)

## Exact problem

[58A](wholeframe-proof.md) relied on a fifth empty mode. Keep exactly four complex modes, rank-two occupied projector, nonnegative continuous readings of fixed total two, darkness on the empty plane and unchanged joint laws under orthogonal completion in all bases. Grant the complete ideal six-pair calibration in a regular tetrahedron. Test whether the conclusion really needs another mode. Do not stipulate extension into a larger apparatus or an identification of different dilations not provided by these assumptions. If exact recovery fails, try to quantify the failure or identify an independent measurable condition removing it.

## Screen and comparator

* [58A prior comparisons](wholeframe-protocol.md) cover the shorter two-particle calculation, the detector correlations and familiar calibration. [Rout, Horodecki and Bhattacharya, preprint 2611.33559, Theorem III.3](https://arxiv.org/pdf/2611.33559#page=6) use a zero diagonal and full rank of a four-by-four probability table to force extremal local POVMs in any **two-qubit** realization. Their §IV examines tetrahedral noise. A pair of separately measured systems and a joint state are different inputs from one four-mode set of real readings.
* [Wright and Weigert, J. Phys. A 52 (2019), Theorem 3](https://arxiv.org/pdf/1808.08091#page=10) require frame functions respecting projective-simulable measurements. [Fiorentino and Weigert, Phys. Rev. A 113 (2026), Theorem 2](https://arxiv.org/pdf/2511.15607#page=6) extend a marginal frame result using composition hypotheses. Neither directly supplies a two-dimensional conditional frame law under orthogonal completion alone. [57Z](noiseshape-protocol.md) covers bilinear covariance on the four-dimensional space. Targeted searches of records, related work and cited developments, 31 December UTC. No general priority claim.
* Quantum determinant counting has no repeated ports and the six calibration patterns have equal weights. A single positive coherency matrix giving classical powers cannot hit any ideal pattern here since the tetrahedral effects corresponding to the two zeros span the occupied space. A stochastic model must specify more than a random choice of such matrices.

## Tests

Use the finite symmetries of the tetrahedron if appropriate, preserving positivity and the common partial distributions. Try rotating just two meters, conditioning on measured outcomes, and demanding consistency of overlapping pairs. A proposed counterexample must be defined for all bases. Keep failures that work only at moment level. Include a nontrivial held-out rotation, an independent exact or numerical comparison and a deliberately broken control. Seed 55802 and tolerance $10^{-9}$. Account for any new assumption explicitly.

## Queries

~~~text
1 site:arxiv.org Gleason measures finite dimensional four orthonormal frames function on pairs third order non-contextual probabilistic orthogonal measures conditional distributions qubit
2 site:arxiv.org noncontextual frame functions dimension four two dimensional qubit subspace Gleason unextendible binary joint measurement extension ancilla
3 site:arxiv.org quantum probability measures extendibility ancilla generalized probability consistency dimension Gleason noncontextual frame subspaces elementary Pitowsky
4 site:arxiv.org tetrahedral POVM singlet probabilities anticorrelation no double stochastic detection qubit joint exclusion tetrahedron qubit classical measurement theory 2025 2026
5 frame function quantum probability conditional on orthogonal ray qubit POVM SIC zero diagonal classical anti-correlation rank joint probabilities extension Naimark dilation weak measurements
6 measures on orthogonal flags Gleason bounded frame functions Grassmannian quantum algebra conditional outcomes dimension 4 orthonormal subspaces covariance quasi-linear operator Gleason theorem
7 noncontextuality extension finite set measurements to all orthonormal bases compatible distributions Kolmogorov Gleason joint marginals dimension 4
~~~

## Follow-up before testing a smoothness premise

A possible branch is to require that at the binary calibration a forbidden double reading appears with probability smaller than first order in a signed mixer angle. Check whether a differentiable bounded readout statistic suffices. This is an **additional** regularity premise unless derived. [Gessner and Smerzi, Phys. Rev. A 97 (2018), §II](https://arxiv.org/pdf/1712.04661) discuss statistical speeds including Hellinger distance. [Pollard, Hellinger differentiability, p. 14](https://www.stat.yale.edu/~pollard/Manuscripts%2BNotes/Paris2001/Lectures/DQM.pdf#page=14) distinguishes quadratic mean differentiability and singular parts. Use only the elementary lower bound on squared Hellinger distance contributed by a previously impossible event. We add no differentiability assumption to the main four-mode problem. Test a cusp against ordinary smooth evolution and report an accessible extra setting if that closes the gap instead.

~~~text
8 differentiability in quadratic mean vanishing probability singular support events o(t^2) Pollard Le Cam Fisher information Hellinger
9 quantum metrology zero probabilities differentiable Fisher information Hellinger shot noise smooth quantum probability parameter rank change events forbidden joint measurement arxiv
10 site:arxiv.org photon Hong Ou Mandel suppression zero output probability quadratic perturbation multiport unitary matrix angular variation certification
11 site:arxiv.org classical Fisher information finite smoothness Hellinger distance probabilities vanish square root differentiability support discontinuity outcomes quantum measurement
~~~
