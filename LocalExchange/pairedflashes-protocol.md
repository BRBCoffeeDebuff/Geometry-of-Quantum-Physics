# 91L · Does finite brightness force an extra wait for independent phase programs?

2 January 2027 UTC · [Source 4f4aefb6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4f4aefb6282e43f7f83e53c2c6825cfef65a1eb4) · [Plan](../RESEARCH_PLAN.md)

## Separate the true finite-peak optimum from two trial schedules

Keep [91K's independent clocks](phasebudget.md) and unit maximum pairwise phase speed. Add the density cap $1/A$ per second. Can the endpoint averaging argument detect an unavoidable **positive** additional duration? Can an independent program improve the four-sign upper bound by illuminating part of the motion? Seek explicit lower and upper bounds. Do not infer optimality from failure to find faster examples.

* [91K's prior screen](phasebudget-protocol.md) covers the established optical Hadamard receiver and design-curve literature. [91I](fastphase.md) already solves the two-signal subproblem. Orthogonality of product codes and time-shifted pulses is standard. [Probabilistic frame potentials, published article](https://www.sciencedirect.com/science/article/abs/pii/S0378375811003454) concern average frame moments. The issue here is how quickly an open, speed-limited path with a maximum exposure rate can generate those moments. Follow-up searches included continuous modulation, coded synthesis and waveform duration. Indexed abstracts and open manuscripts cannot establish priority.
* The possible four-label construction and the idea of moving the two reference endpoints inwards were chosen before simulated tests. Compare a direct product with ideal instantaneous transitions as a control. Check failed simultaneous phase rotations against the **pairwise** derivative constraint.

## Test

At $m=4,A=.60$ compare sign plateaus, harmonics and paired equal flashes with a separate outer switch. Audit time spent in every illuminated and dark segment and the full matrix of mode overlaps. Hold out 8 and 16 labels. Optimize a shifted-reference inequality and compare with linear programs on exposure grids at fixed duration, controlling quadrature separately. Numerical tolerance $10^{-8}$ for analytic integrals and orthogonality. Seed 91012.

For a single measured comparison use the [return port](phasebudget.md) for four signals in 1.50 cycles with $A=.60$, moving each endpoint inward by .125 cycles and retaining the same extra quarter-cycle weight at each new end. Use 100000 independent trials and .005 additive adverse bias in probability at one-sided risk .005. Treat every missed or ambiguous trigger as a return. An instantaneous reset into four orthogonal phases is the broken control. Compare the same optical measurement with ordinary coherent waves. Only an excess speed or other failed premise is at issue.

## Search log

~~~text
bounded exposure tight frame curves positive density prescribed speed minimum length probability kernel cosine squared distance packing optimization finite peak time trigonometric designs arclength
site:arxiv.org shortest tight frame curve optimal temporal phase coding zero correlation waveform design continuous bandwidth peak constraint orthogonal signals
Hadamard orthogonal modulation fast phase transitions constant envelope phase shaping orthogonality Walsh functions continuous phase trajectory slew-rate phase only shaping Hadamard optical code
orthogonal waveforms chirp Lipschitz bounded phase functions minimum time constant envelope Walsh phase transitions finitely supported unit amplitude MIMO radar phase ramps
~~~

## Exploratory follow-up after seeing the mesh

The optimized reference in the numerical test concentrated near three interior points below duration 1.65 and the discrete optimum was close to .25 at 1.65. Examine only the four-label .60 case at that duration. Try to prove an exact exposure bound using three reference points, then test whether its equality conditions are compatible with four independent phase programs. This follow-up was chosen after inspecting numerical results. No additional statistical decision. The [minimax literature on sums of translates, §4 and following results](https://doi.org/10.1112/tlm3.12010) treats, among other cases, strictly concave kernels on a torus. The clipped cosine squared here has a flat tail and the unknown illumination has a density ceiling. Only indexed text of the follow-up paper was used. Additional queries were

~~~text
optimal polarization positive definite compactly supported raised cosine kernel interval capacitated measure max min potential Chebyshev quadrature translated kernel maximin
linear programming kernel polarization interval concave convex translates optimal equioscillation Fejer Farkas level sets minima peaks upper constraint measure
~~~
