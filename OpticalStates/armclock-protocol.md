# 44J · What does a reversible phase pointer actually read?

30 December 2026 UTC · [Source a4e87c1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a4e87c1280f9b3a9884d9fafe854cfde7ab7624a) · [Plan](../RESEARCH_PLAN.md)

## First comparison

[44H](sameblank-proof.md) and [44I](thirdpath-proof.md) connect a histogram to the probability of an empty port after reversal. Does the calibrated wave norm plus reversible Hamiltonian phase coupling to a bounded classical pointer force this identity for one occupied input? Check the smallest balanced example as well as a general splitter. Separate a single outcome from an average across repeated trials.

## Closest work

* [Counting statistics with one qubit, Eqs. (3)–(7)](https://arxiv.org/pdf/1603.03896#page=2), [Phys. Rev. B](https://doi.org/10.1103/PhysRevB.93.115140), gives the Ramsey visibility as a component of a characteristic function. [Mazzola et al., Eqs. (1)–(3)](https://arxiv.org/pdf/1301.7030#page=2), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.110.230602), give the corresponding ancilla approach to work. [Ekert et al., Fig. 1 and controlled swap discussion](https://arxiv.org/pdf/quant-ph/0203016), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.88.217901), distinguish linear measurements and estimating nonlinear functions using copies.
* [Survival and correlation hole, §3, Eqs. (5)–(6)](https://arxiv.org/pdf/1702.04363#page=4), [Phil. Trans. R. Soc. A](https://doi.org/10.1098/rsta.2016.0434), gives squared Fourier magnitude from a pure-state survival measurement. [Vaníček, Eq. (18)](https://arxiv.org/pdf/quant-ph/0506142), [Phys. Rev. E](https://doi.org/10.1103/PhysRevE.73.046204), discusses a semiclassical dephasing representation for fidelity. None of these measurements equates a classical zero-energy event with a coherent projection without specifying the readout.
* [33G](../ActionScale/boundary-proof.md) supplies the positive action norm, [35P](../OutcomeGeometry/meter-proof.md) a separate statistical equality, [43R](oneport-proof.md) a coherent Fourier register. The latter already starts with amplitude vectors and squared norms. [29W](../LoopPhase/survival-proof.md) concerns repeated quantum inspections. Treat the wave rotation, survival identity and affine dependence on classical mixtures as established. The task is to audit their physical identification here. Some sources limited to preprints or extracts. Search coverage including later work is incomplete. No priority claim.

## Frozen design

1. One real mode pair, one excited input with fixed action $s$, normalized fraction $p$, bounded spin with azimuth and conjugate action. Generate the phase advance and pointer rotation by a reversible coupling. Keep the reciprocal torque, units, controls and reset explicit. Measure returned action, actual empty events and clock components. Compare with a pure quantum number input and phase-generated survival. Try a readout given only one sampled value of the intermediate arm. Include bias, unequal mixing and an uncoupled control.
2. Integrate the Hamiltonian equations independently, check against exact rotation and reverse the complete operation. Hold out $p=.7$ and compare with balanced and endpoint cases. Include finite angle error, backaction, step refinement and source variation. Target $10^{-8}$ for the resolved motion. Distinguish deterministic grids from trials.
3. One prospective wave-analogue test uses a 70/30 splitter, half-cycle turn, same physical units, fixed incident action and blank second input. Test an asserted equality of squared mean pointer and actual blank frequency. Require a bound .02 on each reported mean error from calibration. Aim for .01 size and .01 miss. All other examples exploratory. This tests a proposed implication for an engineered meter.

## Queries

~~~text
1 site:arxiv.org quantum survival probability characteristic function of energy distribution absolute square return Loschmidt echo Taddei pointer
2 site:arxiv.org classical work characteristic function Ramsey measurement ancilla rotor quantum interferometry generating function probability single particle phase space
3 site:arxiv.org phase space Loschmidt echo classical fidelity dephasing representation characteristic function comparison quantum classical overlap Hamiltonian Prosen
4 site:arxiv.org classical measurement von Neumann pointer momentum coupling classical characteristic function backaction position conjugate Hamiltonian rotor finite pointer
5 site:arxiv.org classical simulation statistics coherent interference from phase space optical wave intensity threshold classical binary measurements beam splitters nonclassicality
6 site:arxiv.org quantum survival classical return speed limits Liouville overlap echo characteristic function qubit precession time reversal probability 2026
7 site:arxiv.org probability survival quantum speed limits classical systems expectation observable classical Liouvillian Margolus generator Fourier energy distribution overlap
8 site:arxiv.org full counting statistics interferometer characteristic function von Neumann meter classical mechanics 2025 Ramsey phase measurement nonlinear two mode interferometer
9 site:arxiv.org Koopman classical dynamics quantum measurement echo phase accumulation characteristic functions phase space trajectories Hamiltonian reversible interference complex amplitudes
10 site:arxiv.org "survival probability" "Fourier transform" local density states strength function power law decay Torres Herrera Santos quantum quench
11 site:arxiv.org von Neumann measurement classical Hamiltonian classical pointer classical case unequivocal measurement coupling system observable J measurement classical mechanics pointer shift
12 site:arxiv.org 2025 full counting statistics measurement single qubit Ramsey counting Lesovik generating function spins charge third cumulant 1603.03896
13 site:arxiv.org classical interferometer Mach-Zehnder time reversal probability intensity fraction input divided single photons one port output which path Englert Greenberger Yasin
14 site:arxiv.org measuring nonlinear functionals of probability distribution two copies purity characteristic function overlap single copy affine Ekert direct estimations
15 site:arxiv.org classical nonlinear functional estimation collision probability unbiased estimator pair no single sample U statistic order two characteristic function
~~~
