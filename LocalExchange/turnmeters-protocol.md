# 85V · Does the finite sweep itself constrain two ordinary deposit moments?

2 January 2027 UTC · [Source 00ca571e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/00ca571e43db6fa7826c0531817fb72df30a67f2) · [Plan](../RESEARCH_PLAN.md)

## Link to the original model

Use the [Note 12 sweep](../PhaseRouting/README.md), uniform binary residual ray and per-trial normalized action deposits. Ask if the angle whose squared sine is one measured fraction obeys the [85U](twoturns.md) sensitivity constraint with a cost set by duration and detunings alone. Seek a bound on a product of two actual deposits after accounting for the center. Remove equal coupling and test zero links. Distinguish a measurement of continuous fractions from a photon counter.

## Prior and scope

* [Pang & Jordan, Eq. (7)](https://arxiv.org/pdf/1606.02166#page=3), [Nature Communications](https://doi.org/10.1038/ncomms14695), give the integrated eigenvalue-spread bound on parameter information for time-dependent Hamiltonians. [Wootters, statistical distance](https://doi.org/10.1103/PhysRevD.23.357) and [Gessner & Smerzi, §II](https://arxiv.org/pdf/1712.04661#page=2), [PRA](https://doi.org/10.1103/PhysRevA.97.022109), give the established statistical geometry. We use a direct norm proof. The [85U](twoturns-protocol.md) literature covers the geometric rearrangement.
* [13](../PhaseRouting/FollowUp/deposits.md) addresses a tail near a symmetric crossing. [84M](metervariance.md) gives a slow-sweep law for products in the many-port apparatus. Here the desired inequality uses the measured first moment at finite time, with no specified transfer profile or winning label. The literature search included laser control, information geometry and metrology. Selected sources only. Applying known bounds does not establish priority.

## Frozen tests

Use .70 at durations 1, 8, 16, 32 and 128 and the reflected .30, an unequal-link run and a zero-link control. Compare a norm-preserving split evolution with a separate adaptive ODE at selected draws (aim for $10^{-6}$ on refined populations) and check the original 3,200-cell table. Refine the share grid separately from time. Always subtract the actual central term before claiming sharing. Test a discontinuous assignment with identical first mean. Include one held-out instrument rule that propagates error on the mean and product.

## Search log

~~~text
"parameter" "integral" quantum speed limit Fisher information Hamiltonian eigenvalue spread Pang Jordan sensitivity time dependent controls
site:arxiv.org quantum parameter estimation Fisher information eigenvalues derivative integrated time dependent eigenvalue range Pang Jordan
site:arxiv.org statistical distance Wootters binary arcsin sqrt Fisher Rao projective geodesic distance quantum angle Bhattacharyya measurement bound
site:arxiv.org measurement quantum Fisher information classical Fisher information upper bound variance generator binary projective measurement Braunstein Caves
site:arxiv.org optimal control ensemble adiabatic passage gradient detuning transfer bound width occupation transition slope spectral derivative
site:arxiv.org adiabatic passage multistate central level transfer equal couplings linear slope Demkov Osherov partial transfer near degeneracy
frequency chirp adiabatic passage finite time transfer distribution smooth threshold transition width detuning laser pulse Lipschitz metrology signal processing
site:arxiv.org "adiabatic passage" nearly degenerate two final states population transfer unresolved pulse duration probability distribution
"Optimal adaptive control for quantum metrology with time-dependent Hamiltonians" arxiv Pang Jordan
"Statistical distance and Hilbert space" Wootters probability square root angle 1981
site:arxiv.org "time-dependent Hamiltonians" quantum Fisher information "maximum eigenvalue" "Pang" duration
"photon" "controlled" speed limit Fisher information maximal eigenvalue range parameter quantum metrology Pang physical review 2025
site:arxiv.org "Fisher information" "statistical distance" Hellinger measurement two-outcome Bhattacharyya classical Wootters
"spherical" quantum metrology "Lipschitz" statistical distance Fisher information variance bound isoperimetry
~~~
