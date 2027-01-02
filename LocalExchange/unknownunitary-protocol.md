# 77E · Does a dark comparison certify a single linear optical device across photon numbers?

1 January 2027 UTC · [Source f81e61e2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f81e61e264aace4694adb4937fa4368cc43d99d8) · [Plan](../RESEARCH_PLAN.md)

## Target

[77D](changeorder.md) assumed deterministic waves for the linearity bound. Keep the same two circuits but suppose each independent device is the same unitary on $d$ bosonic modes, preserving total photon number. Use randomized coherent inputs with mean photons $\nu$ per mode. Seek a bound from the ratio of **mean** difference energy to mean total incident energy to the entanglement infidelity of a passive linear optical transformation chosen after the fact, using the matching thermal input. Require all number sectors. Check rare large photon numbers, a common phase on each number sector and differing devices. Do not assume the mean field is a noiseless unitary.

## Closest results

* [Certification of continuous-variable gates, Thm. 3](https://arxiv.org/pdf/1812.01968#page=4), [Quantum Sci. Technol.](https://doi.org/10.1088/2058-9565/ac051a), targets a specified Gaussian gate with average fidelity witnesses. [LOQC state fidelity witness, Thm. 1](https://arxiv.org/pdf/2602.12269#page=7), preprint. [Multicopy non-Gaussianity, Thms. 2–4](https://arxiv.org/pdf/2608.03755), revised preprint. Interference of several copies is established. Distinguish an input state property from existence of some passive device.
* [Thermal operator basis, Thm. 1](https://arxiv.org/pdf/2303.07155#page=7), [PRA](https://doi.org/10.1103/PhysRevA.108.062419). [Gaussian Markov generators, Thm. 3.3](https://arxiv.org/abs/2504.12162), revised preprint. Gaps, oscillator eigenfunctions and the variance estimate are familiar machinery. Try to derive the needed bound directly by the displaced oscillator and the Gaussian expansion in [77D's sources](changeorder-protocol.md). This is an application, with no priority claim. Indexed and accessible material only.

## Comparison before computing

Use $d=2,\nu=.5$, one number preserving map in every use and coherent copies implemented by passive splitting of bright known preparations. Keep all 20,000 launch attempts. Aim for a certificate of thermal entanglement fidelity at least .90 to some passive unitary using only threshold events in the difference ports, a total photon tail allowance above 20 and a one-sided sampling risk .001. Assume independently established joint click efficiency at least .8 conditional on one or more photons, absolute event probability mismatch at most .0001, independent background probability at most .00001 per trial and .001 joint calibration risk. Choose a low-count rule with at least .95 power at matched ideal linear optics. No exclusion of failed or missing records. State the data and calibration needed. No hardware claim.

Test on Kerr, rare sector phases and a two-mode unitary mixing within number sectors. Compare directly summed Fock-space commutators and thermal traces with coherent-state output integrals, include an exact example, vary number cutoff and quadrature or sampling independently, test .01 absolute accuracy. Seed 77005. Compare deterministic classical maps on the same amplitude labels. Reject claims of worst-case control unless proved.

## Search log

~~~text
quantum Poincare inequality thermal oscillator commutator annihilation operator gap quantum Ornstein Uhlenbeck number preserving Lindbladian eigenvalues
site:arxiv.org spectral gap Gaussian quantum Markov semigroups boson thermal oscillator number operator eigenoperators damping basis annihilation
site:arxiv.org linear optics testing passive unitary bosonic Fock space Gaussian coherent probe verification optical unitaries gate certification fidelity
site:arxiv.org beam splitter commutation passive linear optical unitaries characterization two copy coherent inputs invariant non Gaussianity channels
site:arxiv.org testing gaussian unitaries continuous variable channel certification coherent state average fidelity passive optical network
site:arxiv.org thermal norm annihilation commutator quantum poincare inequality bosonic beam splitter Poincaré constant
site:arxiv.org two copies gaussian pure state testing Gaussian unitary via convolution quantum beam splitter Gaussification passive linear optics
site:arxiv.org bosonic Poincaré inequality bosonic quantum Fisher information thermal state commutator annihilation operator Beigi Goodarzi
site:arxiv.org thermal quantum maximal correlation Gaussian states Beigi orthonormal polynomials creation annihilation L2 field thermal noise
site:arxiv.org entanglement fidelity coherent state average channel fidelity Gaussian prior purification energy benchmark state channel non Gaussian verification
site:arxiv.org certification unknown unitary testing linear optics photon-number passive bosonic operation characterisation coherent probe closeness property testing quantum devices
"Quantum Maximal Correlation for Gaussian States" publication doi IEEE
bosonic Poincare inequality Gaussian thermal state commutators ladder operators noncommutative spectral gap recent Quantum Poincare boson thermal states Beigi
site:arxiv.org fidelity entanglement fidelity quantum communication Gaussian distributed coherent input energies comparison average photon number entanglement infidelity benchmark
site:arxiv.org mean photon-number-based fidelity witness Gaussian gates unitary displaced vacuum projection thermal
~~~
