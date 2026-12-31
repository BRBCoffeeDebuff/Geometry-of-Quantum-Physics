# 58F · Can unseen modes pass a four-port calibration and imitate whole pairs?

31 December 2026 UTC · [Source 35caf7d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/35caf7d309e674015ed49d9d432a328792b681cb) · [Plan](../RESEARCH_PLAN.md)

## Question

Extend [58E](sameinstant.md) to an arbitrary finite-dimensional linear lossless mixer with four unresolved output groups. Test a weak calibration that checks equal trace weights and equal Hilbert–Schmidt overlaps (including self overlaps) against the same quantities for a tetrahedral qubit with multiplicity. Can every trial yield two ones and two zeros with the correct six frequencies? Seek a sharp, independently measurable upper bound on the fraction with a low pair totaling at most $\ell$ using signed coherent returns through the mixer. Distinguish the premise that each output effect is at most half the identity from ordinary power conservation.

## Prior work and search boundary

- [Savchuk, Algebra Discrete Math. 2004 no. 3, 126–134, p. 129 before Theorem 1](https://dspace.luguniv.edu.ua/xmlui/bitstream/handle/123456789/124/adm-n3-10.pdf?isAllowed=y&sequence=1#page=4) explicitly lists the sphere of two-dimensional representatives and the one-dimensional degeneracies for four projections summing to twice identity. [Journal record](https://admjournal.luguniv.edu.ua/index.php/adm/article/view/1004). These representatives are known. They govern the special case of effects equal to half projections.
- [Fickus, Jasper, Mixon & Watson, 2017 manuscript, Theorems 5.1–5.2](https://arxiv.org/pdf/1708.08879#page=7) distinguish fixed trace overlap and fixed principal angles, citing Lemmens and Seidel (1973), Ref. 8. [Fickus, Gomez-Leos & Iverson, arXiv:2404.06417, Remark 3.4](https://arxiv.org/pdf/2404.06417#page=6) revisits the latter classification in half dimension. Use this distinction as prior. These are subspace constraints. The proposed test is on a distribution of input fields measured with the same apparatus, including nonprojective effects.
- Search covered indexed web, accessible journal text and arXiv. Citations followed through the frame papers. No exhaustive forward index. No priority claim for the optical application or inequalities.

## Before simulation

Hold total action two. Record continuous integrated powers on every launch. Use the same ensemble for a calibration that changes output phases by zero or pi, reverses the mixer and collects only the original input space. Compare one and two such rounds against direct matrix products. Test arbitrary basis changes, a nonprojective isometry and an ensemble mismatch. Check all pair labels without postselection. Tolerance $10^{-10}$ for ideal identities. One admissible device suffices to refute the trace-only inference. Reject any proposed frequency bound violated by a legal mixture. Require attainable equality examples before calling a constant sharp. The comparator is ordinary linear optics in the same modes. Particle exchange and irreversible detection are outside this model.

## Queries

~~~text
1 site:arxiv.org four projections sum 2 I classification representation four subspaces Coxeter anticommutator Kruglyak Samoilenko quadruple projections
2 site:arxiv.org equiisoclinic tight fusion frames four half dimensional subspaces Clifford algebra EITFF Radon Hurwitz tetrahedron
3 site:arxiv.org equichordal tight fusion frames four subspaces classical commuting design six coordinates fourth moments spectral distance Welch
4 site:arxiv.org qubit POVM tetrahedral SIC self testing extra dimensions optical calibration hidden modes higher rank detector dimension
5 site:arxiv.org equi isoclinic equichordal projectors fourth moment trace operator norm principal angles Welch bound fusion frames 2025 2026
6 site:arxiv.org high rank symmetric informationally complete POVM Clifford anticommuting four symmetric effects direct sum orthogonal measurements two output probability
7 four projections adding up to twice identity classification 2 irreducible subspaces Brenner Kruglyak 4 x projections sum 2 I irreducible dimension 2
8 'four' projections 'sum' scalar 2 irreducible subspaces tame star graphs algebra P4,2 representations four subspaces math arxiv
9 site:arxiv.org four projections summing twice identity Clifford algebra universal representations 2I D4 normal form Pauli quantum isomorphism
10 site:arxiv.org Savchuk algebra four projections sum equal 2 representation classification anticommutation self testing quantum correlation
11 site:arxiv.org four binary measurements steering robust self testing tetrahedron qubit SIC calibration average sum of squares fourth moment pair concentration optical mode
12 "Savchuk" "four projections" "2" anticommuting E Albeverio sum projections representation theorem generators central squares
~~~
