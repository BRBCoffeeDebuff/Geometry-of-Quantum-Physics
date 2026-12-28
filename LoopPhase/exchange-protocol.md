# 29I · Did the indicated receiver actually get the energy?

28 December 2026 UTC · [Source fdda740](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fdda74015320f381ee2619035f098f978f3ab2d6) · [Why verifying the label is insufficient](pulse.md)

**Narrow claim.** Given independent thermal preparations of a source and two receivers, reversible transition probabilities, and a signed transfer label that pairs under time reversal, can aggregate energy balances and label frequencies alone check that the indicated port gained the proposed amount on every transition? Do not impose a clock ladder or assume zero work in the main theorem. Count independent temperature settings and quantify a finite error limit.

## Precedents

* [Jarzynski and Wójcik, PRL 2004](https://doi.org/10.1103/PhysRevLett.92.230602), [Eqs. (2), (6) and (15)](https://arxiv.org/abs/cond-mat/0404475), compare exchanged heat and its negative, with an explicit caveat on switching work. [Andrieux et al., New J. Phys. 2009](https://doi.org/10.1088/1367-2630/11/4/043014), [Eq. (28)](https://arxiv.org/abs/0811.3687), give the finite forward/reverse identity with multiple reservoirs. Use its cyclic, energy-only case with three components. The physical exchange relation is prior work.
* [Gómez-Marín et al., PRE 2008](https://doi.org/10.1103/PhysRevE.78.011107), [Eqs. (3)–(4)](https://arxiv.org/abs/0807.1027), decompose relative entropy under coarse-graining. [Wimsatt, Boyd and Crutchfield, J. Stat. Phys. 2025](https://doi.org/10.1007/s10955-025-03422-z), [Theorem 1, Eqs. (17)–(19)](https://arxiv.org/abs/2207.03612), identify a class-conditioned divergence. The class can be a transfer report. We must not claim the scalar equality case as new.
* [Nguyen, Wainwright and Jordan, IEEE Trans. IT 2010](https://people.eecs.berkeley.edu/~jordan/papers/nguyen-wainwright-jordan-ieeeIT-2010.pdf), Eq. (8), and [Otsubo et al., Commun. Phys. 2021](https://doi.org/10.1038/s42005-021-00787-x), [Eq. (9)](https://arxiv.org/abs/2010.03852), give the variational divergence and a corresponding short-time entropy-production method. Here the test function is fixed in advance by a proposed energy change. The question is how much of the **vector** of actual changes these scalar tests constrain with the same apparatus.
* [Micadei et al., Nat. Commun. 2019](https://doi.org/10.1038/s41467-019-10333-7), [Fig. 1](https://arxiv.org/abs/1711.03323), explicitly test heat flow with correlated inputs. Local thermal marginals are insufficient for the product-state argument. Searched hidden currents, effective affinities, energy balances, trajectory classes, exchange relations, multi-bath tomography and later inference papers. Open manuscripts and indexed excerpts used. No claim of an exhaustive citation search or priority.

## Comparison fixed before calculation

1. Use inverse temperatures in reciprocal units of the proposed deposit. Test a common row $(1,1,1)$ and two rows $(1,3,1)$ and $(1,1,3)$. Challenge with $(1,3,3)$ where both receivers have the same temperature. Seek a nonnegative score per setting using only means of actual changes and signed reports in the two directions. Check rank, missing work, forward/reverse label mismatch, no change, unmeasured channels and common support. Try to bound the probability of a half-step error at one receiver in the common preparation without assuming that the frequency of individual transitions stays fixed.
2. Build a three-state source with two equal-energy launch labels and two receivers each with energies $0,1/4,3/4,1$. Couple only two resonant pairs. Compare a lossless whole transfer to a quarter-step diversion at the same source label, with equal transition amplitudes. The record comes only from the source endpoints. Compare all available means and label probabilities at equal receiver temperatures. Simulate forward and reversed matrices independently, verify against the direct two-state calculation, include partial rotations and nonconserving transitions. Break temperature independence deliberately. Check random complex unitaries. Tolerance $10^{-9}$ in deterministic tests. Record simulation and sampling uncertainties separately.
3. Primary challenge is the quarter diversion at $(1,3,1)$ with complete swaps. Use fresh independent bounded initial energy, final energy, forward label and reverse label batches. Do not match actual energies to reports. Use size .01, power .95 and a total bounded systematic allowance .001 on the dimensionless score. Compare an easier model-specific label test. Keep failures and reverse flows. Separate a statement about measured endpoint changes from a claim about an unobserved intermediate history. No assumption of realizability of a thermal control wire or a free reset.

## Search ledger

~~~text
m4584  quantum exchange fluctuation theorem two systems heat distribution time reversal Jarzynski Wójcik multiple reservoirs finite unitary heat exchange initial Gibbs
m4585  multiterminal exchange fluctuation theorem joint currents multiple reservoirs temperature affinities heat statistics Esposito Andrieux Gaspard quantum reversible forward reverse protocol
m4586  coarse grained fluctuation theorem relative entropy lower bound dissipation equality sufficient statistic trajectories Kawai Gomez Marin hidden work coarse graining
m4587  exchange fluctuation theorem coarse graining energy measurement Jensen tight entropy production visible currents equality hidden heat distributions multiple affinities
m4588  coarse grained entropy production saturated lower bound if log likelihood ratio observed label iff sufficiency trajectory class fluctuation theorem conditional detailed balance
m4589  observing partial currents infer hidden heat exchange from multiple affinities temperatures effective affinities marginal fluctuation theorem stalling currents irreversibility
m4590  thermodynamic inference entropy production multiple driving forces determine microscopic currents heat increments coarse grained labels multiple measurements detailed balance affinities quantum jumps
m4591  detector calibration inferred heat quantization from fluctuation theorem current distribution temperature photon exchange mesoscopic calorimetry microwaves counting detector shot transfer quanta
m4592  thermal exchange fluctuation theorem photon heat transfer between microwave resonators calorimetry quantum circuit single quantum heat probabilities two point measurement
m4593  coarse graining entropy production exact equality observable fluctuation theorem data processing local detailed balance converse near equality hidden entropy production stochastic thermodynamics
m4594  measuring energy quanta from detailed balance ratio of absorption emission unknown energy coupled reservoirs stochastic heat spectroscopy fluctuation theorem hidden channels 2026
m4595  multi reservoir exchange fluctuation theorem charge energy and heat vector currents temperature pairing Bernoulli detector bias thermodynamic consistency quantum local detailed balance finite two measurements
m4596  strong coupling exchange fluctuation theorem correction work contribution initial correlations hidden heat fluctuation relation Jarzynski Wójcik finite systems quantum 2026
m4597  fluctuation theorem sufficiency of entropy production trajectory class theorem ratio forward reverse mesoscopic currents multiple bath inference heat circulation topology thermodynamic tomography
m4598  unknown charge vector trajectories multiple affinity Gibbs states coarse graining recover heat from fluctuation theorem equality thermodynamic inference tomography changing temperatures cyclic currents
m4599  variational entropy production inference weight function exp minus one thermodynamic variational representation Kullback Lebler for jump processes optimum neural estimator NEEP Kim entropy production
m4600  fluctuation theorem infer heat vector unknown transferred energy calibrate multiple baths inverse temperatures rank constraints trajectory coarse graining equality local detailed balance experiment
m4601  thermodynamic inference local detailed balance detect hidden work reservoir multiple temperatures cycle affinities coarse grained stochastic thermodynamics identifiability waiting transition charge currents
m4602  generalized exchange fluctuation relations joint statistics finite temperature bath energy changes quantum $\Delta E_i$ interferometry Jarzynski Wójcik driven system strong coupling conditional jumps
m4603  trajectory class fluctuation theorem irreversibility saturation coarse graining equality heat Crooks Wimsatt Crutchfield exact condition KL production
m4604  full counting statistics inverse problem exchange fluctuation theorem identifying effective charge fractional transfer quantum dot hidden sequential tunneling thermal asymmetry
m4605  probabilistic thermodynamic inference tight entropy production bounds coarse currents sufficiency cycle detection hidden currents thermodynamic forces spanning statistics Boltzmann
m4606  quantum thermodynamic tomography infer microscopic energy jumps from classical records fluctuation relation heat current equality multiple affinities local detailed balance calorimetry
m4607  quantum fluctuation relation Jarzynski Wójcik exchange heat unitary interaction switching work term correction initial product thermal states exact finite microreversibility two energy measurements
m4608  quantum stochastic thermodynamics validating energy conservation exchange quantum jump with Jarzynski bound calorimetric detection reverse time quantum measurement Kraus forward reverse probability thermal suppression
m4609  variational representation relative entropy estimating entropy production neural networks experimental trajectories optimal current Nguyens theorem 2019 partial information
m4610  2026 thermodynamic inference hidden dissipation entropy production lower bound fluctuations coarse graining different temperatures reservoirs heat vector local detailed balance
m4611  variational representation Kullback Leibler divergence sup E f - E exp f + 1 Nguyen Wainwright Jordan variational estimation Theorem ratio f divergence convex risk minimization 2010
m4612  Bregman divergence exponential relative entropy difference estimate pointwise penalty log density ratio exp minus 1 variational representations KL divergence fgan
m4613  fluctuation theorem thermodynamics conditional equality entropy production hidden currents label coarse graining affinity vector exchange tomography recover multiple energy transfer components two point measurements rank
m4614  Carr Wingreen definition heat vector Fluctuation theorem temperatures gradients infer individual energy transfer multiple reservoir current coarse records fluctuation bound
m4615  log cosh entropy production errors sharp estimate exponential loss two variables fixed difference variational inequality logistic hyperbolic secant relative entropy bound cross fluctuation thermodynamics
m4616  Wimsatt trajectory class fluctuation theorem journal DOI Boyd Crutchfield 2024
m4617  heat exchange fluctuation theorem experimental two qubits finite time NMR heat transfer reversing two baths correlations experiment conditional Gibbs calorimetry
m4618  three bath heat exchange fluctuation relations joint heat thermal machine strong coupling thermodynamic local calorimetry detailed balance currents routing experimental 2026
~~~
