# 71Q · Can a work meter detect the field-dependent vacuum subtraction?

1 January 2027 UTC · [Source 4236d374](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4236d374567ec2ca7539450fae0fc732e9c1ce9c) · [Plan](../RESEARCH_PLAN.md)

## Question and known results

At fixed spatial resolution [71P](vacuumzero.md) gives two definitions differing by a multiple of the central variable $V-1$. At fixed laboratory volume, examine a cyclic drive, two-time work, and a coherent phase comparison. Determine which distinguishes the subtraction and what must be assumed about the meter. Gravity requires a tensor source and will be screened separately.

* [Campisi, Hänggi and Talkner, Rev. Mod. Phys. (2011)](https://doi.org/10.1103/RevModPhys.83.771), [§ on gauge freedom, (33) and following](https://arxiv.org/pdf/1012.2268#page=7), give the endpoint change in work and discuss how the measurement fixes a convention.
* [Ortega et al., Phys. Rev. Lett. (2019)](https://doi.org/10.1103/PhysRevLett.122.240604), [Eq. (2) and Ramsey protocol, p. 2](https://arxiv.org/pdf/1902.03258#page=2), develop work characteristic functions for quantum fields. [Later static curved-spacetime treatment](https://arxiv.org/abs/2510.08265), [journal DOI](https://doi.org/10.1103/d26w-cj7z), extends this setting. These work comparisons use two branch histories.
* [Araújo et al., New J. Phys. (2014)](https://doi.org/10.1088/1367-2630/16/9/093026), [global-phase argument, p. 2](https://arxiv.org/pdf/1309.7976#page=2), show why supplying a controlled operation adds information to a unitary channel. [Fewster, Phil. Trans. R. Soc. A](https://doi.org/10.1098/rsta.2014.0238), [Eq. (6)](https://arxiv.org/pdf/1502.04642#page=12), exhibits stress as a commutator in response to background perturbations. That response misses any central term.
* Searches included references on superselection, passivity, Hamiltonian estimation and subsequent relativistic work. This is an application of established invariance, with the extra issue that the shift can depend on the sector and the phases of different coherent arms need accounting for. Partial citation coverage, no priority claim.

## Predeclared comparison

Use a two-level driven field substitute with two equally likely conserved scale labels .8, 1.2. Set the sector phases of the proposed offset over one unit duration to $-\pi/2,+\pi/2$. Compare complete transition and work tables with and without the shift for a cyclic drive at several angles. Include a noncyclic change of reference, a second coherent arm receiving the same shift, a one-arm shift and a coherent sector-mixing control. Hold out one unequal mixture. Compare time integration at two tolerances against matrix exponentials to $10^{-9}$ on the tighter run. No calculated gauge correction in the evolution.

The sole primary analogue is a two-arm echo on a plus-state control. Reject the identical-arm model if the fraction returning plus is below .75 in 200 independent launches. Compare with the deliberately one-sided phase implementation. Require both errors below .001 with .02 absolute probability bias from independently calibrated control phase, balance, dephasing, readout and all losses. Seed 71017, check sampled rates at 200 and 20,000 against five standard errors plus $10^{-10}$. Conventional coherent optics gives the same contrast. No assumption that such a conditional energy coupling exists in nature.

## Search log

~~~text
quantum work gauge arbitrary additive time dependent constant Hamiltonian two time measurement inclusive work Campisi Talkner gauge freedom energy shift cyclic processes
site:arxiv.org "work" "gauge" quantum fluctuations Hamiltonian additive constant time parameter inclusive two point cyclic protocol
site:arxiv.org algebraic quantum statistical mechanics passive state KMS work cyclic operations add center derivation Hamiltonian Pusz Woronowicz relative Hamiltonian
site:arxiv.org local energy density generators dynamics stress tensor relative Cauchy evolution commutator stress energy central ambiguity identity locally covariant
site:arxiv.org "stress-energy" "central" elements relative Cauchy evolution stress tensor ambiguity up to central term observables
site:arxiv.org center superselection global phases Hamiltonian sectors unobservable Ramsey interference phase relative quantum controls shift zero energy work
site:arxiv.org global phase unitaries controlled unknown quantum operations global phase control impossibility physical implementations
site:arxiv.org Hamiltonian additive constant measurement of global phase controlled Hamiltonian energy levels absolute energy quantum reference spectroscopy
site:arxiv.org Casimir force energy differences vacuum energy zero point absolute baseline gravity shifts Jaffe
site:arxiv.org "ground state energy" quantum estimation shift invariance Hamiltonian oracle uncontrolled time evolution ground state energy differences
site:arxiv.org work distribution interferometry Ramsey two point measurement characteristic functions Dorner Mazzola Campisi quantum field theory
site:arxiv.org "work distributions" KMS relativistic QFT detector Ramsey work unitaries spacetime smeared
site:arxiv.org quantum superselection central observable sector phases "unobservable" Giulini center relative phase superselection
site:arxiv.org cyclic work KMS central decomposition states vacuum thermodynamic equilibrium passivity C*-algebras energy transfer
~~~
