# 52N · Can an interference bit check the pair orbit without measuring occupancy?

30 December 2026 UTC · [Source f9111cc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f9111cc1a94cdee251f82255a5d71a0483578aef) · [Plan](../RESEARCH_PLAN.md)

## Freeze before calculation

Keep [52M](singleturn-proof.md), order two and transmission 0.75 with interval 0.745–0.755, but remove the detector of the blank's zero order. Allow a **separately controlled** comparison of the passive mixer with a bypass using a two-state auxiliary system. One binary output per launch. Test the same null of at least ten percent weight in higher spins. Compare unknown common bypass phase, calibrated relative phase, partial visibility and a corrupted control. Consider mixed preparations at the specified magnetic weight. Require a test valid without cancellations between higher sectors. Try the 50/50 splitter as a sign control. Treat as a separate proposed design.

## Prior results

[Sjöqvist et al., PRL](https://doi.org/10.1103/PhysRevLett.85.2845), [Eq. 8](https://arxiv.org/pdf/quant-ph/0005072#page=2), already give the interferometric amplitude for a mixed state. [Araújo et al., New J. Phys.](https://doi.org/10.1088/1367-2630/16/9/093026), [Eq. 1 and the no-go argument](https://arxiv.org/pdf/1309.7976#page=2), explain why the physical ability to control an unknown unitary requires more than its input-output channel. See [Friis et al., PRA](https://doi.org/10.1103/PhysRevA.89.030303) for implementations of physical control. [52M's literature](singleturn-protocol.md) covers the matrix estimate. The comparison of that estimate with a complete auxiliary event record is the remaining application. No novelty in controlled interference or the no-go result is claimed. Search limited to indexed material.

## Direct checks

Simulate system and control jointly and compare the measured count fraction with the amplitude formula. Include mixed magnetic-weight inputs, complex phases, a noninteracting control misidentified as a working device, total dephasing and deliberately using the wrong balanced setting. Hold out a spin above 30. Seed 5214, probability tolerance $10^{-9}$. Require a separate physical explanation for control and calibration. Do not count this and [52M](singleturn-check.md) as independent discoveries.

## Queries

~~~text
1 Mach Zehnder interferometry measure mixed state trace U phase visibility controlled operation comparison matrix element Hadamard test quantum optics Sjöqvist
2 site:arxiv.org coherent control unknown unitary no go bypass paths physical optical interferometer global phase control operations Araujo Friis controlled quantum operations
3 site:arxiv.org interferometry controlled state overlap phase reference verification unitary trace Hadamard test controlled SU(2) Wigner matrix representation spectral witness mach zehnder single beam splitter
4 site:arxiv.org testing unitary group representation high spin single controlled phase measurement quantum optics path interference bounded global phase unknown reference simultaneous quadratures 2026
5 site:arxiv.org controlled passive linear optics gate polarization multiphoton photon number routing superposition interferometer path quantum switch interference global phase control unitary 2026
6 site:arxiv.org measuring overlap without controlled operations quantum state verification classical shadows SWAP test Hadamard controlled interferometry 2026
7 site:arxiv.org no control theorem unknown operations quantum controlization relative phase controlisations black box channel vacuum extension unitary operational coherent superposition control 2026
8 site:arxiv.org switch particle number controlled linear optics controlled phase gate two paths single rail quantum optical beam splitter qubit controlled mode mixing
9 site:arxiv.org certification angular momentum spectrum by ancilla interference controlled rotation eigenstate symmetry projection expectation Wigner d projection total spin
~~~
