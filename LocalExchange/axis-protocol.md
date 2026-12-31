# 62V · Can the bit reveal an unknown interaction direction as well as its gap?

31 December 2026 UTC · [Source 11fb84ce](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/11fb84ce2b1b4694072db8cbaad65adee3e2c065) · [Plan](../RESEARCH_PLAN.md)

## Narrow question

In [62U](slope.md) replace $X$ by an unknown fixed equatorial Pauli direction, keeping an arbitrary Hermitian contact coefficient. Allow the rest to be unobserved. For each of several preparations or observation windows, use only changes and uniform-time averages of $X,Y$. Seek a rank test separating the intrinsic rotation from the unknown transverse torque. Include a finite precision rule, an ambiguity with too few readings and a physical example in which the data never identify a unique frequency. Distinguish algebraic candidates from pairs realized by Hamiltonians.

* [Qubit coupled to an N-level system, Eq. 6 and preceding derivative discussion](https://arxiv.org/pdf/1401.1058#page=3) already uses local spin equations to infer interactions. [62U](slope-protocol.md) credits the integrated Hamiltonian-learning method and [62S](offset-protocol.md) input-output equivalence. Matrix rank under a rank-one perturbation, projection onto null spaces, least squares and singular-value perturbation are standard. Here the available data are two local components, the environment may vary, the contact direction is unknown but fixed and measurements use finite integrals. Selective preprint search only. No priority claim.

## Fixed design

Use both equatorial positive-axis inputs, a common initial position at site zero, real link phase 0.4 radian, frequency 1.25 and total step 1.5. Compare durations $2/3$ and $4/3$ on 36 sites. Fit from the four resulting columns and hold out duration 1 for a phase-shifted input. Examine the two shorter columns alone, a free spin, an exactly aliased pair and a deliberate change of axis at the second duration. Check the integrated matrix by independent quadrature, refine size, require defects below $10^{-8}$. Compare standard full propagation.

Take 200,000 independent signed readings for each of six coordinates (two start, two end, two time averages) in each of five columns, sampling radius 0.010 and total bias allowance 0.002. Bound the singular-value perturbation before excluding frequencies in $[0,2]$. This is a conservative precision design. Report if it cannot separate an apparent alternative.

## Search log

~~~text
site:arxiv.org system identification single qubit unknown coupling axis hidden spin process tomography Jordan discrete ambiguity dynamics environment
site:arxiv.org qubit Hamiltonian identification unknown environment one qubit observables local Hamiltonian reconstruction XY unknown dephasing direction
site:arxiv.org quantum learning Hamiltonian simple qubit coupling axis unknown noise interaction simultaneous decoherence observables derivatives hidden qubit
site:arxiv.org matrix pencil common generalized eigenvalue identifiability rank one perturbation data dynamic unknown input observer subspace numerical range
site:arxiv.org learning Hamiltonian Ehrenfest single qubit unknown observables identifiability sparse partial measurement Lindblad 2026
~~~
