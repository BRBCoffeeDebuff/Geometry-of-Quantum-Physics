# 71P · Can a single local energy calibration rule out a fluctuating field scale?

1 January 2027 UTC · [Source c0111f0e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c0111f0e18311c0f9f16009838612a37cfab43f2) · [Plan](../RESEARCH_PLAN.md)

## Smallest target

In the [70W Maxwell family](onecenter.md) keep a calibrated local energy proportional to $(E^2+B^2)/2$ with $c=1$. Ask whether this identifies the factor in [71O](twoledgers.md). At each field factor use a spatial Gaussian cutoff, then square and average along a fixed inertial worldline in Gaussian time. Permit one cutoff-dependent scalar zero of energy. Does finite vacuum variance as spatial resolution improves at fixed time width force one scale? Try subtracting a central operator instead. Compare the formal total charge on wave packets with the time generator.

## Prior results and differences

* [Horoshko, Phys. Rev. A (2022), (45)](https://arxiv.org/pdf/2201.12138#page=6), [DOI](https://doi.org/10.1103/PhysRevA.105.013708), relates transverse field energy and normal variables. [Fewster, Ford and Roman, (41)–(43)](https://arxiv.org/pdf/1204.3570#page=8), [Phys. Rev. D (2012)](https://doi.org/10.1103/PhysRevD.85.125038), reduce electromagnetic connected moments to scalar ones on a worldline. These known ingredients use a fixed normalization.
* [Hollands and Ruan, Theorem III.1](https://arxiv.org/pdf/gr-qc/0108032#page=12), [Ann. Henri Poincaré](https://doi.org/10.1007/s00023-002-8629-2), characterize continuity on an extended Wick algebra by regularity of the higher truncated functions and a Hadamard pair function. [Fewster and Verch, Theorem 2.2](https://arxiv.org/pdf/1307.5242#page=9), [Class. Quantum Grav. (2013)](https://doi.org/10.1088/0264-9381/30/23/235027), use finite fluctuations for a family of differentiated squares in a scalar Fock class. Here the commutator can itself be central and non-scalar, and the target is one particular electromagnetic observable.
* [Dütsch and Rehren, §3](https://arxiv.org/pdf/math-ph/0209035), [Ann. Henri Poincaré](https://doi.org/10.1007/s00023-003-0141-9), exhibit a singular stress tensor for a mass-distributed generalized free field. That source of divergent fluctuations differs from a common scale multiplying a massless field. Search also covered reducible commutators, point splitting, later stress fluctuation and finite-resolution studies. No exhaustive priority claim. Treat the vacuum integral and charge expansion as conventional.

## Before computing

First derive the averaged operator's vacuum second moment with only the polynomial assumptions, then examine the additional readout model. Use unit reference coefficients. Spatial smoothing has width $\epsilon$ and time smoothing has width $\tau=1$ (Gaussian standard deviations). Compare $\epsilon=2,1,.5,.25,.125$ with an additional held-out .0625. Compare separate-frequency and sum-and-fraction integration at two orders to absolute tolerance $10^{-9}$ at fine order. Check a single normal mode with two scale sectors, and a real classical Gaussian wave with the same symmetrized covariance. Retain a poor quadrature control. Check normal energy against the generator in finite occupation matrices.

A prospective measurement assumes access to the raw finite-resolution quadratic form as one observable per preparation. Normalize by its independently known mean. At $\epsilon/\tau=.5$ compare fixed scale one with equal weights on .8 and 1.2. Count absolute deviations above .10 from one. Assume calibrated reading error at most .01 plus at most .01 error in the event probability including missing launches. Reject fixed scale at more than half of 20 independent launches. Require conservative risks below .001 via second moments and independent trials. No assumed probability density inferred from moments. Use numerical binomial tails as a check, no generated laboratory observations. Additional controls are diagnostic. Deterministic integration needs no seed.

## Search log

~~~text
"generalized free fields" "stress-energy tensor" central commutator random normalization Dutsch Rehren local energy density Wick square
site:arxiv.org "generalized free fields" stress energy tensor Wick product singularity infinite vacuum fluctuations normalization random scale
site:arxiv.org "Wick polynomials" non quasifree states Hadamard smooth truncated n point functions necessary sufficient Hollands Ruan renormalization
site:arxiv.org stress energy finite fluctuations necessary Hadamard point splitting all Wick powers Fewster Verch
site:arxiv.org Maxwell field point splitting stress tensor energy density normal ordering total Hamiltonian rigorous second quantization K generator free electromagnetic field
site:arxiv.org vacuum Maxwell electric magnetic energy density temporal sampling Minkowski fewster Ford moments worldline probability fluctuations
site:arxiv.org quantization electromagnetic field energy Hamiltonian photon modes total energy normal ordered stress energy plane waves frequency helicity
"random Planck" "Wick" random normalization field renormalization zero point stress fluctuations reducible quantum field theory
"central commutator" "stress-energy" free field Wick square scale generalized central CCR field vacuum normal ordering
"generalized free field" "central" operators vacuum stress energy field strength renormalization normal ordering nontrivial center
site:arxiv.org electromagnetic stress tensor energy density scale invariance normal ordering Hadamard Maxwell quantum inequalities Fewster Pfenning
site:arxiv.org quantum field theory "stress tensor" role of hbar normalization local commutator generates translations Schwinger Dirac conditions
site:arxiv.org Wick square finite fluctuations test Hadamard scalar Fock necessity electromagnetic "Fewster and Verch" time averaged energy density non-gaussian vacuum
site:arxiv.org electromagnetic stress tensor time Gaussian switching second moment exact energy density normal ordered Minkowski probability gaussian sampling Minkowski EM Ford Fewster
site:arxiv.org "Wick" "center" quantum commutation relations reducible fields normal ordering multi vacuum central element vacuum energy density point splitting
site:arxiv.org reducible CCR normal ordering energy vacuum energy cutoff Czachor free field stress tensor "vacuum energy"
site:arxiv.org "Maxwell" "Hamiltonian" "photon number" sum energy density electric magnetic vacuum field operators transverse modes normal ordering energy free field
site:arxiv.org "electromagnetic field" energy density "fluctuations" two point "Gaussian" quantum field vacuum sampling temporal variance stress tensor worldline
~~~
