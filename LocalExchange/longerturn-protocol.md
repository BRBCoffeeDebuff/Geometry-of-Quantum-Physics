# 75K · How much extra state-space length do two interference readings force?

1 January 2027 UTC · [Source 60f4bb5d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/60f4bb5d693bd7d3b0027f6b198b3d706870b928) · [Plan](../RESEARCH_PLAN.md)

## Prior work

Retain the two analyzer directions of [75J](freeazimuth.md). Relax the shortest-path assumption to an arbitrary rectifiable pure-state turn between orthogonal endpoints. Ask for a bound on the excess of its ray length above $\pi/2$ given the sum of the two signed measurements. Distinguish a fixed length cap from a bound on the ensemble mean. Allow both polar reversals and changing azimuth. A precise implicit result or a counterexample to a simple estimate is useful.

* [Anandan and Aharonov, Phys. Rev. Lett. 65, 1697](https://doi.org/10.1103/PhysRevLett.65.1697) give the fundamental ray distance and integrated energy uncertainty relation. [Rossetti, Cafaro and Alsing, §II A, Eq. (1)](https://arxiv.org/pdf/2408.14230#page=3), numerical and geometric comparisons in the linked preprint v2, use a convention with orthogonal distance $\pi$. Our ray length is half that. [Cafaro and Alsing](https://doi.org/10.1088/1361-6382/acce1a) analyze speed-optimal qubit geodesics.
* [Mohan and Pati](https://doi.org/10.1103/PhysRevA.106.042436), [Eqs. (3), (7)](https://arxiv.org/pdf/2112.13789), bound changes of observables using quantum evolution. The question here is an inverse minimum with fixed endpoints and two different axes at ordered interruptions. The controls are otherwise free. No claim of new quantum speed limits in general.
* Searches covered path efficiency, spherical geometry, later control and observable bounds. Selected preprints and index records, including searches by equivalent geometry. No priority claim. Do not count an energy spread as energy spent or a measured quantum of action.

## Test design

1. Use only unit vectors on the Bloch sphere and two axes $120^\circ$ apart on its equator. Set the endpoint poles exactly, calibrate the sum of two signed projections on separate launches sampled from the same path law. Check the shortest ceiling one and the algebraic maximum two. Compare a restricted equatorial phase change with unrestricted paths. Include unequal latitudes, phase reversals, common rotations, zero speed, ensemble mixing and nearly shortest curves. Test direct matrix propagation and numerical optimization independent of any reduced analytic solution. Distinguish a proven bound from a numerical extremum. Analytic constructions within $10^{-8}$, independent optimizations within $10^{-5}$ or explain failures.
2. Sole prospective comparison at the earlier score $.65\sqrt3$. Test whether an ensemble can have at most .002 radians extra mean ray length using a proven inequality if available. Use 32,768 independent launches per setting, .002 absolute binary probability error per setting including misses, one-sided sampling level .001 and 20,000 synthetic experiments with seed 75011. Keep all launches and times. Record any failure of power and revise the next experiment separately.

## Search log

~~~text
qubit geodesic deviation minimum Fubini Study length excess intermediate expectation Bloch sphere endpoints shortest curve stability quantum speed limit
multi point quantum speed limit intermediate states fixed endpoints path length sum Pauli expectation maximum observable trajectory arcs geodesic curvature
optical interferometer qubit brachistochrone maximum excursion probability intermediate angular constraints pulse shortest length time non stationary geodesic
Hamiltonian action cost observable path length witness shortest Bloch curves excess two time rotating quadrature mean quantum speed efficiency
spherical broken geodesic antipodal endpoints stability transverse coordinate length bound triangle excess minimum spherical perimeter inequality equal chords
"deviation" "quantum geodesic" excess length geometric efficiency geodesic curvature qubit time optimal control observers 2026
two time qubit expectation bound integrated energy uncertainty control path length open dynamics quantum speed limit Mandelstam Tamm Anandan Aharonov
optimal control qubit meridian bounded spin inversion intermediate targets stereographic conversion geodesic expectation observable maximization
Anandan Aharonov 1990 geometry quantum evolution equation dS 2 delta energy hbar PRL original
"Quantifying Deviations" shortest geodesic paths quantum evolution Cafaro geodesic efficiency time integral uncertainty arxiv
arxiv "geodesic efficiency" "energy uncertainty" minimum duration nonstationary quantum evolution qubits applied field
variational problem fixed endpoints sphere maximize weighted sum projections subject to length curve constraints Fenchel excess angles Bloch
spherical triangle excess side length angle robust geodesic inequality antipodal points optimization latitude bounds spherical law of cosines
multi-time speed limit fixed initial final states quantum trajectories Bloch sphere unknown intermediate energy uncertainty observables "speed limits"
~~~
