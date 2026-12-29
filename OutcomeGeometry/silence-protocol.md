# 35A · Can a silent light meter always give the wave back?

29 December 2026 UTC · [Source f18e8af](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f18e8af3c8dd41470f324c80f270e946d9495a62)

**Question.** Translate [34Z](../RayGeometry/meter.md) into an ideal path-controlled field. On path $j$ attach a pure coherent light pointer with known complex label $\alpha_j$ using the wave overlap of [34J](../RayGeometry/budget-proof.md). Permit a general measurement on that field and classical communication of its result. Seek equal conditional success on all paths with zero wrong labels. On silence, require in addition that each detailed auxiliary message permits exact phase correction of the unknown path state. A joint inverse acting on path and pointer is a different resource. Test the smallest obstruction and try to make the resulting boundary sharp.

## Prior work and access

* [Eldar, §4.1 Eq. 33](https://arxiv.org/pdf/quant-ph/0206093#page=14) gives the least Gram eigenvalue for equal-probability unambiguous discrimination. This constrained optimum is prior, distinct from optimizing the average with unequal efficiencies. [Coherent Gram characterization, Theorem 1 Eq. 19](https://arxiv.org/pdf/1809.05187#page=5) characterizes the allowed light matrices. [29Z](../LoopPhase/reader.md) treats a different, energy-restricted reader.
* [Buscemi, Chiribella and D’Ariano, Theorem 2 and Eq. 8 on pp. 2–3](https://arxiv.org/pdf/quant-ph/0504195#page=2) explain environment-assisted reversal by classical feedback, including the difference between three and four paths. [Harris et al., Theorem 2.2](https://arxiv.org/pdf/1807.06491#page=4) recall the convex hull criterion for mixed unitary Schur multipliers. Use these as established. Related [geometric decoherence work](https://arxiv.org/pdf/1508.04027#page=2) analyzes extremal correlation matrices. [Fagnola et al. §5.1, citing Kümmerer and Maassen Prop. 2.2.1](https://arxiv.org/pdf/1811.11784#page=22) give the circle-or-line criterion for an essentially classical dilation of a one-operator semigroup. A fixed interrogation strength is a different question.
* Crucially, the four-phase inequality is known. [Cuts and semidefinite liftings, Eq. 57 and Lemma 12](https://arxiv.org/pdf/2402.04731#page=19), [journal version](https://doi.org/10.1007/s10107-024-02147-3), attribute it to [Jarre, Lieder, Liu and Lu](https://openurl.ebsco.com/contentitem/gcd%3A142372356). Use the published cut, including its conjugate, rather than rediscover it. Check its sharpness for a symmetric coherent pointer, not for arbitrary four-by-four matrices.
* Searched phase damping, environment-assisted correction, unambiguous discrimination, Gram geometry and convex optimization. Checked equations in preprint texts, the earlier optimization article through a later explicit reproduction and bibliographic information. No priority claim. No full citation census.

## Frozen test

Use one vacuum label and three equal coherent labels at angles $0,2\pi/3,4\pi/3$ in one normalized temporal mode. Set their squared radius $A$ to .25 action units for the primary trial. Also examine zero, .1, .5, 1, 2, 4 and the large limit. Compare an incoherent distribution of phase shifts and perfect path reports to the ordinary controlled-coherent-state evolution. Check one frequency, shifted labels, three paths and pulses on a line. Try to construct exact recoveries wherever allowed. Separate impossibility even at zero report rate from a penalty at positive rate.

Evaluate Eq. 57 by preparing a random balanced pair of paths on a spoke or triangle edge, with equal probabilities for each of the six pairs. Read the corresponding real or imaginary interference quadrature in a binary analyzer with the sign chosen for positive cyclic phase. Test the mean plus rate unconditionally. Use .001 absolute total systematic allowance, .01 directional risk per law. Keep ambiguous and missing trials, with no selection by the meter's reply. Other cases are checks. Independently compute Gram matrices in a number basis, check direct phase constructions and search for counterexamples to $10^{-10}$ on finite checks. Include all input action scales, phase reference and control assumptions in the explanation.

## Search ledger

~~~text
n7967  coherent state pointer dephasing channel random unitary four states non random unitary environment assisted correction bosonic bath coherent states
n7968  quantum erasure unambiguous path discrimination multi path interferometer path distinguishability coherent states optimal visibility failure eraser partial path information
n7969  dephasing channels classical simulability diagonal Lindblad operators eigenvalues circle line markovian four levels random unitary coherent state generator
n7970  correlation matrices random unitary dephasing quantitative lower bound coherent states regular triangle qubit qutrit extremal Schur channel distance random unitary
n7971  unambiguous discrimination coherent states equal conditional success Gram minimum eigenvalue quantum erasure which path information feedback
n7972  random phase matrices toroidal correlation matrices rank 4 environment assisted error correction decoherence erasure quantum capacity mixed unitary Schur
n7973  coherent states infinitely divisible correlation matrices random unitary quantum dephasing Bargmann phase Schur multiplier Gaussian pure dephasing vectors
n7974  site:arxiv.org pure dephasing Markovian random unitary Lindblad spectrum circle or line coherent states nonclassical dephasing impossibility diagonal operators
n7975  site:arxiv.org phase damping random unitary environment assisted correction four dimensions coherent phase damping channel Schur correlation matrix
n7976  site:arxiv.org random unitary dephasing coherent states nonclassical Hamiltonian ensemble four states geometry circle Kümmerer Maassen quantum noise diagonal
n7977  site:arxiv.org failure unambiguous discrimination partial quantum eraser path information orthogonal quantum erasure multiple paths unambiguous path distinguishability state separation
n7978  site:arxiv.org unambiguous discrimination equally probable success per state Gram minimum eigenvalue reciprocal states eigenvalue equal efficiencies Chefles
n7979  site:arxiv.org erasing decoherence quantum erasure random unitary assistance three dimensional Buscemi Gregoratti Werner environment
n7980  site:arxiv.org mixed unitary rank Schur channel distance witness four-dimensional toroidal correlation matrices explicit dephasing coherent qudit random phases
n7981  site:arxiv.org markovian dephasing purity random classical Hamiltonian coherent states geometric Hamiltonian obstruction essentially classical dilation Kummerer Maassen
n7982  site:arxiv.org coherent states channel dephasing genuine quantum decoherence random unitary maximal entanglement restoration distinguishability Gram tetrahedron
n7983  site:arxiv.org mixed unitary correlation matrix extreme 4 four dephasing channel 4x4 witness tetrahedron classical environment convex hull phases
n7984  site:arxiv.org dephasing random unitary four level phase damping channel genuinely quantum dynamical map finite time spectrum circle Markovian diagonal Lindblad witness
n7985  site:arxiv.org mixed unitary rank correlation matrices convex hull 4 complex cut polytope extreme dual inequality 4 elliptope 4-torus unit modulus stable rank
n7986  site:arxiv.org coherence unambiguous discrimination equal success minimum eigenvalue Gram matrix optimal probabilistic transformations separation Chefles Eldar
n7987  site:arxiv.org coherent states unambiguous discrimination which path measurement erasure phase feedback dephasing minimum eigenvalue efficiency
n7988  site:arxiv.org phase damping four-dimensional matrix 'random unitary' witness distance phase damping Helm Strunz example
n7989  site:arxiv.org dephasing random unitary phase matrices correlation semigroups Schur channels dilation line circle classical Hamiltonian ensemble phase damping tetrahedron
n7990  site:arxiv.org correlation matrices phase hull unimodular complex cut polytope 4 variable validation valid inequalities triangle CHSH Grothendieck
n7991  site:arxiv.org Gram matrix set coherent states quantum information Hadamard powers classical mixtures phases dephasing matrices infinite divisibility multimode possible embeddings
n7992  "mixed unitary" "correlation matrices" four explicit inequality complex cut polytope order four toroidal phases Jarre
n7993  phase correlation matrices convex hull 4x4 unit modulus complex cut polytope extreme inequalities complex elliptope valid inequality
n7994  phase damping channel 'coherent states' 'random unitary' genuine decoherence four level Helm Strunz Markovian dephasing incoherent qubit tetrahedron
n7995  coherent states vacuum trine 4-state unambiguous discrimination Gram minimum eigenvalue three phase shift keyed vacuum erasing feedback measurement
n7996  erasure path discrimination 'quantum eraser' failure unambiguous discrimination interferometer residual state erasure random unitary correction multi path
n7997  site:arxiv.org exact inequalities phase convex hull 4 complex cut polytope complex unit circle elliptope C4 rank one inequalities complex SDP
n7998  site:arxiv.org dephasing Lindblad coherent states four level random phase correlations Gram matrix convex geometry finite time dephasing Schur multiplier
n7999  complex cut body unit modulus convex hull 'Jarre' correlation matrices inequality 4 2020 six matrix four phases
n8000  "complex unit modulus" convex hull inequality Jarre Lieder Liu 4 torus h matrix Hermitian
n8001  phase damping coherent states 'complex cut' convex hull Jarre classical phase unitary environment assisted erasure
~~~
