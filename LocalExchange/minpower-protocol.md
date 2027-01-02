# 64H · How much energy must a continuous wave bring if meters can discard arbitrarily?

31 December 2026 UTC · [Source c56a625c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c56a625caff01a8e6b8f5fc5bbb6211e2ba61ed5) · [Plan](../RESEARCH_PLAN.md)

## Prior and smallest claim

In [64G](doublepass.md), keep a setting-independent random incident field and the same contraction $U$ once or twice on one arm, with no injection in other inputs. Now allow either meter to discard arbitrary energy, even as a function of the field and setting. Demand only that the calibrated nonnegative reported **retained energy** at each port never exceed that port's incident wave energy. Bound the mean supply from the larger short reading and the long minus reading, taken on different launches. Seek sharpness using just those marginal distributions, allowing arbitrary spectra and settings-dependent discard. No restriction to a known input band for the competing model.

* [Puccetti and Wang, Theorem 2.1](https://arxiv.org/pdf/1512.03232#page=8), [Statistical Science](https://doi.org/10.1214/15-STS525), give the familiar common-rank coupling for a supermodular reward. Apply it to negative cost only if the optical cost has the required sign. [40F](../OpticalStates/reserve-proof.md) addresses discrete energy stock with a prescribed menu of inputs.
* [Peters et al., pp. 5–6](https://arxiv.org/pdf/1411.5056#page=6), [Foundations of Physics](https://doi.org/10.1007/s10701-014-9857-2), consider efficiency and heralded second-order correlation in tests of random field models. See [64G's earlier experiments](doublepass-protocol.md). The present condition is a pathwise energy inequality with arbitrary loss, independent of how a trigger is formed. Search includes related detector efficiency bounds, contractions and transport. No novelty inferred for general operator inequalities or coupling theory.

## Design

Use energies in units of a central single-excitation payment. Compare a monochromatic mode with short relative phase $\pi/2$ at 100%, 85% and 70% capture. Check the same finite band $[1,1.2]$ and delay as 64G, with input number weights 0.02, 0.95 and 0.03 for zero through two incident excitations. Include a readout with external energy and a mismatched long arm. Record all zero, one and two results. Compare a bound using means with one using both full distributions.

Test a pointwise cost against scalar phase minimization and a coupling against linear programming at small finite grids to $10^{-7}$. Refine spectral meshes to a change below $10^{-6}$. For the primary finite-band 85% case, cap each recorded statistic at 2.4 and use 100,000 independent launches per setting, seed 64008. Require combined absolute systematic allowance of 0.025 in the energy difference after including energy input calibration, detector errors and invalid trials. Reject a passive continuous supply model on an excess above 0.06 in the linear bound tangent at equal energies. Separate an error in reading energy from physical loss.

## Search log

~~~text
site:arxiv.org comonotonic optimal coupling submodular cost rearrangement inequality theorem Monge quantile minimal expectation Puccetti Wang
site:arxiv.org minimum energy classical field detector loophole threshold detector coincidence classical pulse model optical passive detectors energy per click minimum energy efficiency
site:arxiv.org optical classical random wave detection threshold detector efficiency 75 percent single photon coincidence Mach Zehnder two settings energy conservation
site:arxiv.org calorimetric classical bounds unknown losses threshold anticorrelation minimum classical input energy single photon photodetection deterministic signal energy
site:arxiv.org quantile threshold integral tail bounds optimal transport single photon measurement efficiency witness quantum optical energy distributions 2026
site:arxiv.org trigonometric inequality characteristic functions double argument variance real part attenuation Hilbert unitary contraction output powers first second
site:arxiv.org Puccetti Wang Extremal dependence concepts Theorem 2.1 comonotonicity supermodular cost
site:arxiv.org "Experimental Bounds on Classical Random Field" detection efficiency semiclassical calorimetry photon energy
site:arxiv.org "Sz.-Nagy" unitary dilation contraction power U^n Hilbert theorem
site:arxiv.org "coherent" optical detector efficiency calorimeter classical pulse threshold losses energy conservation nonclassical statistics 2026
~~~
