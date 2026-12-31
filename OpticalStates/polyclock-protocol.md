# 51X · How many rotations must the intermediate reading respect?

30 December 2026 UTC · [Source 419ae8e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/419ae8e08272ab61b6b7402a9597fa200edca1f0) · [Plan](../RESEARCH_PLAN.md)

## Relaxation and restriction

For the [51W](triplet-proof.md) ideal uniform binary list with three final symbols, first allow a record of any collection of angles that rotate together and any invariant context, all compressed before disclosure. Assume joint covariance as a **law**. Ask whether extra invariant labels repair the single-angle model with any nonnegative spectrum of integral orders. Then specialize to a source supported on orders 0, 1, 2 and mean order at most 0.5. Weaken covariance to the cyclic group of $q$ rotations. Derive the best risk for $q\ge3$, including unrestricted direct detection, and state why $q=2$ may differ. Compare a general angle-shaped code with no transformation law.

## Prior work

* [Discrete-to-continuous transition, §VI](https://doi.org/10.1103/PhysRevA.96.032319) treats subgroup covariance of phase estimators for a discrete prior. [Shor, discussion of Davies' theorem](https://arxiv.org/abs/quant-ph/0009077) concerns accessible information and multiple orbits, [implementation of group-covariant POVMs](https://arxiv.org/abs/quant-ph/0407054) covers the measurement technology. Here the input remains uniform on the full circle and the subgroup acts on the intermediate outcomes before compression.
* [Holevo first-harmonic cost as summarized in Eqs. 10–12](https://arxiv.org/pdf/2606.18169#page=3) and [optimal clocks](https://doi.org/10.1103/PhysRevLett.82.2207) are the relevant adjacent-order bounds. Under three-mode support the opposite-pair score loses all but the first oscillation. [Quantization of regular polygon boundaries](https://arxiv.org/abs/2008.02681) concerns a continuous boundary and squared error. The planned problem concerns grouping discrete roots of unity by the norm of their vector sums.
* The [51V comparison](anglebins-protocol.md) starts with a single covariant angle. Check exactly which generalizations affect the result. Searches are limited to accessible papers and do not establish priority.

## Fixed checks

Classify the regular triangle, square and hexagon and a large cyclic group. Exhaustively check every three-label grouping through $q=10$. Compute output probabilities from state vectors and positive effects as an independent check. Verify the direct three-mode bound, the full rotation limit, deliberately alias two phases and defeat a mere outcome-label constraint. Absolute tolerance $10^{-8}$ in the finite-state integrals. Keep the unrestricted mean-energy and three-level comparisons separate.

## Queries

~~~text
1 discrete covariance phase POVM finite cyclic group continuous measurement additional labels covariantization lifting covariant time estimation quantum group average phase discrimination side information
2 site:arxiv.org subcovariant phase estimators discrete prior discrete subgroup continuous outcomes Pegg Barnett phase estimation group Holevo clock covariant state discrimination
3 site:arxiv.org accessible information symmetric states real qubits N gon POVM decision coarse grained measurement qubit postprocessing polytopes cyclic rotations measurement outcomes trine
4 site:arxiv.org optimal quantization k points regular polygon uniform discrete vertices circle chordal distance number bins angular phase quantization cosine clustering
5 site:arxiv.org finite group covariant measurements decomposition seeds orbit group uniform phase canonical phase observable Davies theorem rank one mean energy label discrimination
6 site:arxiv.org role shared reference frames classical phase hidden variable rotational covariance postselection twirl clock time translation resource theory asymmetry
7 site:arxiv.org uniform ensemble qubit equatorial states minimum distortion quantum estimation finitely many guesses fidelity three guesses optimal phase covariant pure states clock qubit estimation discrete output number
8 site:arxiv.org optimal phase estimation first Fourier harmonic cosine cost finite support covariant measurement average phase Holevo shift canonical adjacent coefficients optimal clock three levels phase probability
9 site:arxiv.org compact group covariant POVM measurement symmetrization additional nuisance labels cyclic quantum estimation phase seeds multiple orbits coset quantum states time
~~~
