# 70D · Can every distance look stationary without one common law of time?

31 December 2026 UTC · [Source 3616e1b8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3616e1b837444dc1722e34704b8718530639e875) · [Plan](../RESEARCH_PLAN.md)

## Candidate

Extend [70C](clocklift.md) to finitely many continuous pure histories of finite span on a common open interval, with all self and cross squared overlaps depending only on the time difference. Compare existence of one constant Hermitian generator to independent ones. Try to extract frequency differences on the graph connecting preparations whenever some cross overlap is nonzero. Look for cycles that forbid one common generator and for a minimal example. Separate a measured gap from an omitted comparison or a tested zero. Use an observable with no absolute phase calibration of individual rays.

## Closest results

* [Chien and Waldron, Theorems 3.2 and 4.3](https://arxiv.org/pdf/1312.5393#page=11), [SIAM J. Discrete Math.](https://doi.org/10.1137/15M1042140), classify static projective unitary equivalence by cycles. [Gram matrix tomography, p. 7](https://arxiv.org/pdf/2610.06736#page=7), October 2026 preprint, uses spanning trees and graph components. [Oszmaniec, Brod and Galvão, Fig. 1b and Theorem 1](https://arxiv.org/pdf/2109.10006#page=2), [New J. Phys.](https://doi.org/10.1088/1367-2630/ad1a27), give the controlled cycle test and reconstruction.
* [Menssen et al., p. 2](https://arxiv.org/pdf/1609.09804#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.118.153603), separate the triad phase from pair delays. [Collective phases, Theorem 2, Eq. (11)](https://arxiv.org/pdf/1707.03893#page=5), [PRA](https://doi.org/10.1103/PhysRevA.98.033805), already exhibit cyclic overlaps with a free phase. [Sparse interferometry, Eqs. (22)–(23)](https://arxiv.org/pdf/2205.09780), [Phys. Rev. Research](https://doi.org/10.1103/PhysRevResearch.4.023134), reduces optical depth. Take the static cycle and the need for higher comparisons as prior work. The question here is compatibility of **entire histories**, including all unequal-time transitions, and the number of phase rates that suffice under stationarity.
* Checked references, forward applications, phase synchronization, quantum transformations and stationary histories through available papers and indexed excerpts. No priority claim. Standard quantum and classical amplitude evolution both allow different drives for different preparations. Neither requires such drives to be a common free motion of the prepared states.

## Before computation

Try three two-component superpositions around a ring of three orthogonal modes. Give the second component a phase $e^{-it}$, where time is in units of inverse programmed frequency. Test full unequal-time data, arbitrary changes of phase convention and basis, a zero link, a graph with no cycle, a zero-sum frequency assignment, a triangle hidden by coincident-time orthogonality, a missing edge, and longer rings. Independently fit a common Hermitian generator to the actual projector derivatives without using loop rates. Refine time samples and difference steps separately. Seed 70004, exact tolerance $10^{-9}$ and five standard errors for count means.

One test — randomly prepare all three states at zero or $\pi/3$. Measure the real cyclic product using a calibrated controlled cyclic permutation and a reference qubit. Reverse signs for the second time and retain misses using fair random signs. Assume constant .8 triple efficiency, aggregate absolute bias .01 on the mean sign. Reject a common generator at 4,725 or more positives in 9,000 fresh independent blocks. Require both directional risks below .001 against the equal ring. Other comparisons diagnostic.

## Search log

~~~text
site:arxiv.org "triad phase" time delay three photons constant pairwise distinguishability ring internal modes phase equal time quantum evolution
site:arxiv.org "collective phases" cyclic interference distinguishability photons internal states four n cycle pairwise constant overlaps independent phases
site:arxiv.org "Bargmann invariants" projective unitary equivalence Gram matrix frame graph chordal cycles Wigner Chien Waldron same overlaps
site:arxiv.org quantum time orbit multiple preparations projective unitary group common Hamiltonian identification Stationary transition probabilities Wigner symmetry Schrödinger Hamiltonian learning
site:arxiv.org "unitary" "projective equivalence" time evolution Gram matrix pure states transforms necessary sufficient Chefles Jozsa Winter connected sets overlap graph
site:arxiv.org Wigner theorem restricted subsets continuous one parameter symmetry partial transition probabilities sets pure states phase embeddings
site:arxiv.org "transition probabilities" "one-parameter" unitary evolution stationary on orbit Bargmann graph cyclic quantum states time
site:arxiv.org unitary equivalence families of pure states Gram overlaps common Hamiltonian time evolution test temporal symmetry Wigner constraints
site:arxiv.org phase synchronization graph cohomology difference cycles gains signed magnetic matrix Hamiltonian gauge frame phases tests connection Laplacian
site:arxiv.org spin "triad phase" invariant distinguishability arbitrary states n photons collective phases cycle sparse overlaps Gram rank 2026
"stationary" "common Hamiltonian" histories angular frequencies pure-state transition probability curves time shifts cyclic products lifts Wigner
site:arxiv.org "unitary" "orbits" distance-preserving complex projective Hilbert restricted subspace unitary symmetry Bargmann invariants simultaneous orbits
site:arxiv.org "collective phase" photonic distinguishability sparse interferometry cycle absence distinguishability 2025 2026 direction optical modes spherically cyclic experimental phases
site:arxiv.org angular synchronization least squares noisy edge offsets Laplacian unwrapped differences pairwise comparisons Hodge rank cohomology cycle gradient Jiang
site:arxiv.org "Gram" "Hamiltonian" time propagation states simultaneously phase loops Bargmann Wigner characterization unknown quantum channel stationarity histories
site:arxiv.org "common unitary" maps set pure states transform congruence Gram matrix shifts Hamiltonians compatibility quantum stationarity
site:arxiv.org relational information Gram matrix gauge transformation "Bargmann" approximate unitary stability robust partial distinguishability states graph 2026
~~~
