# 70B · What breaks when more and more weak modes carry the response?

31 December 2026 UTC · [Source f0709e6f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f0709e6f966ee302e73ecb097f87b073a383792b) · [Plan](../RESEARCH_PLAN.md)

## Target

Challenge both finite span and the use of approximate data in [70A](turnloops.md). Start with a spin-two reversal line. Attach a globally defined pair of coherent oscillator modes whose displacement is a real isometric embedding of direction into complex amplitudes but whose imaginary inner product singles out an axis. Compare every pair intensity under rigid rotations, oriented triangle phases, phase winding and mean occupation. Truncate the total occupation, normalize and seek a uniform pair error bound independent of the sampled directions.

## Screen

* [Bargmann invariants of Gaussian states, Eq. (29)](https://arxiv.org/pdf/2508.07155#page=4), [J. Math. Phys.](https://doi.org/10.1063/5.0306797), gives the oscillator overlap. [Continuous-variable kernels, Eq. (10)](https://arxiv.org/pdf/2401.05647#page=7), [Quantum](https://doi.org/10.22331/q-2024-12-17-1570), uses the unnormalized expansion. [Coherent states and symplectic areas, abstract](https://arxiv.org/pdf/math/9903190), arXiv version, gives the geometric background. Treat Gaussian overlaps and their area phases as standard.
* [Menssen et al., p. 2 on the triad phase](https://arxiv.org/pdf/1609.09804#page=2), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.118.153603), already separate three-photon phases from pair indistinguishability. [Cycle tests, Fig. 1b](https://arxiv.org/pdf/2109.10006#page=2), arXiv version, give an operational readout. [Cuesta and Wolf, Theorems 2 and 3](https://arxiv.org/pdf/1812.10019), [J. Math. Phys.](https://doi.org/10.1063/1.5087539), address dimension-dependent stability of transition-preserving maps of full state spaces. The present question is a continuous sphere at fixed winding, exact rotation invariance of all pairs in the limit and finite approximants at bounded mean occupation.
* Searched subsequent papers on loop invariants, kernel methods, projective isometries and approximate symmetries. Full texts where available, otherwise indexed metadata. No priority claim.

## Test

Use $\alpha=\sqrt{1.5}(n_x+i n_y,n_z)$, an equilateral triangle on the northern cap of cylindrical radius 1/3 with positive azimuth order, and its half-turn about x. Compare no tag, purely real displacements and the complex tag. Compute by direct oscillator coefficients, closed forms and controlled cyclic permutation on small factors. Check gauge, random rotations, finite cutoffs, same angles, overlap zeros, flux and local phase. Seed 70002, tolerance $10^{-9}$ after including any stated analytic tail bounds, and five simulation standard errors.

Primary comparison — for each fresh triple of complete normalized outputs select either orientation at random. Measure a cyclic permutation in the quadrature perpendicular to the spin-two triangle phase. Reverse the score sign for the southern orientation. At .8 calibrated joint efficiency, replace misses with unbiased random signs, retain all launches. Null is equal loop product under rotation. Allow .005 absolute bias on mean sign. Reject at 6,270 or more positive signs in 12,000 independent blocks. Aim for both directional risks below .001 for the chosen alternative. Other variants diagnostic.

## Search log

~~~text
site:arxiv.org coherent states overlap symplectic area triangle Bargmann phase transition probability homogeneous Euclidean translations geometric phase oscillator
site:arxiv.org "Bargmann invariant" overlaps phase same fidelities coherent states geometric phases real Gram canonical coherent states embedding symplectic area triangles
site:arxiv.org infinite dimensional counterexample "Wigner theorem" transition probabilities preserving on sets coherent states orthogonal transformations symplectic unitary
site:arxiv.org phase of coherent states inner product translation rotation isometry Euclidean distance non symplectic orthogonal map coherent states Wigner theorem
site:arxiv.org "Gaussian" coherent states kernel complexity embedding classical data encoding phases kernel squared overlap quantum feature maps complex phases displacement
site:arxiv.org counterexample unitary equivalence preserving transition probabilities finite dimensional approximate Wigner theorem stability Cuesta Wolf dimension dependency
site:arxiv.org "Bargmann" invariants phase reconstruction coherent states overlap dependence metrics phase symplectic triangle 2026
site:arxiv.org coherent states truncated Fock expansion tail photon number energy approximation dimension bound coherent state compression approximation number modes
site:arxiv.org "projective" approximately homogeneous transition probabilities stable Wigner map quantum symmetry dimension rigidity angular line group cocycle
"coherent state" "transition probabilities" non unitary isometry symplectic Wigner theorem Mankoc quantum mechanics phase equivalence quantum coherent systems
site:arxiv.org measured cyclic overlap Hadamard test controlled permutation interferometer three photon Bargmann invariants indirect phases cold atoms experimentally phase measurement overlap
site:arxiv.org geometric phase Bargmann three photons triad phase cycle measurement pairwise identical overlaps distinguishability quantum photonic tests
site:arxiv.org overlap coherent states formula symplectic Gaussian triangles Bargmann invariants oscillator phase imaginary displacement amplitudes laser coherent states
site:arxiv.org constant transition probabilities varying triad phase pure photons same distinguishability interference Gram matrix geometric phase coherent pulse pairs
"Gaussian" "Bargmann" "Kähler" coherent states quantum geometry triangle phase reconstruction transition probabilities symplectic coherent states optical kernel 2026
~~~
