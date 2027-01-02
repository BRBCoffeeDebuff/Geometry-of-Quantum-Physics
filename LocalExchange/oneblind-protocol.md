# 81H · Can an untested input direction hide incompatible measurements?

1 January 2027 UTC · [Source 71391f4c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/71391f4c833b11b845fb7da102ccc1089eea946b) · [Plan](../RESEARCH_PLAN.md)

## Claim to try

Retain [81G's two orthogonal questions](priceofchoice.md), the public preparation geometry and a recorded pair of sign guesses before the setting. The receiver may now use arbitrary auxiliary levels, memory, back action and later access to the record. Trust only the incoming qubit, independent private choices, no other description of the fresh input reaching the receiver, and fixed output definitions. Calibration inputs are both eigenstates for each question. Can perfect early prediction on just **one** pure input force compatibility of the final measurements on *all* inputs? What changes with an extra level? Seek a finite-error bound on the actual prediction and calibration records.

## Prior work and boundary of the question

* [Schlösser et al., July 2026 preprint, Eqs. 3–8 and Observation 1](https://arxiv.org/pdf/2607.08697#page=2) give the common early measurement representation and the equivalence for **full rank** inputs. They explicitly flag the obstruction from subspaces after Eq. 8. Appendix B treats subsets of later settings. Here use the same target state for all, including rank deficient states. No priority claim.
* [Heinosaari and Wolf, J. Math. Phys., Proposition 1](https://arxiv.org/pdf/1005.5659#page=5), [DOI](https://doi.org/10.1063/1.3480658) connect sharp effects to commutation. [Phys. Rev. A 91, 022110, sharp observables discussion](https://arxiv.org/pdf/1402.4263#page=2) gives the sequential context. [Phys. Rev. A 103, 022203, direct sums on p. 6](https://arxiv.org/pdf/2010.04048#page=6) already exhibit subspace dependence. Distinguish compressing a measurement from reproducing all its effects with a perfect predictor on a subspace.
* [Anderson–Trapp maximum, recalled before Definition 3](https://arxiv.org/pdf/1610.00558#page=4), [DOI](https://doi.org/10.1016/j.jmaa.2016.07.050) supplies the greatest part of a positive operator supported on a subspace. [Incompatibility weight, Eq. 7](https://arxiv.org/pdf/1601.07450#page=3), [DOI](https://doi.org/10.1103/PhysRevA.93.052112) uses a scalar mixture. Check whether an operator residual confined to the kernel is the right object.
* [Carmeli et al., Sec. VI, Theorem 2 applied to two conjugate bases](https://arxiv.org/pdf/1804.09693#page=13), [DOI](https://doi.org/10.1103/PhysRevA.98.012126), treat prior versus posterior information. The compatible qubit calibration ceiling is standard. [Phys. Rev. A 95, 062305, Theorem 1](https://arxiv.org/pdf/1703.03330#page=5) bounds another trusted-source guessing task by semidefinite programming. Related searches include [sequential instruments](https://doi.org/10.1088/1367-2630/ab3773), [steering](https://arxiv.org/abs/2603.12024), [broadcasting](https://arxiv.org/abs/2608.08329) and [maximal randomness](https://arxiv.org/abs/2612.37114). Different receiver or side information assumptions. Searches of cited works and subsequent mentions, including the title of the July paper, are limited by indexing and accessible text.

## Checks

Work in finite dimension and with finite settings and outcomes. Try a common parent plus invisible residual. Test both directions, singular early effects, mixed inputs, a pure target in dimension three, changing targets and a rank-deficient compression that gives the wrong inference. Compare direct matrix factorization with a basis-free construction to $10^{-9}$. For the two axes, seek an inequality between mean error $e$ on matched eigenstate calibrations and mean disagreement $d$ with the early record on the target. A receiver with no calibration error and a classical controller told the state label are controls. Simulate sequential quantum instruments directly, including weak early readings, seed 81008 and frequencies within .004. Prespecify one main test, one-sided .01, all triggers, no selection of successful detections. Investigate the minimal trust removed before any fundamental interpretation.

## Search log

~~~text
site:arxiv.org quantum joint measurability two projective measurements common prior measurement sharp POVM scalar commutant no information without disturbance arbitrary instrument sequential
site:arxiv.org robust no information without disturbance testing eigenstates classical side information guessing probabilities prepare and measure BB84 arbitrary Eve sharp measurement compatibility
site:arxiv.org simultaneous measurement side information outcomes known calibrated input eigenstates classical adversary two bases untrusted detector guessing probability measurement device independent randomness qubit BB84
site:arxiv.org prepare measure certification randomness classically correlated untrusted measurement devices qubit known inputs sharp projective measurements errors 2026
site:arxiv.org MDI QRNG guessing probability pure test states nonorthogonal two settings trusted eigenstates source untrusted measurement devices qubit classical register before basis selection
site:arxiv.org uncertainty relation sequential guessing preceding instrument jointly measurable approximate observables two orthogonal unsharp qubit observables common measurement record distortion
site:arxiv.org joint measurability qubit binary effect with two orthogonal effects triple common instrument BB84 eavesdrop shallow guessing error
site:arxiv.org classical causal models prepare and measure hidden record sequential untrusted early instrument quantum guessing probability test basis energy store prediction
site:arxiv.org qubit guessing sequential outcome early record arbitrary common marginal assemblage device independent source trusted "post-measurement information" two measurement settings approximate compatibility Robuste POVM
site:arxiv.org semi device independent source trusted two measurement settings delayed choice untrusted measurement two complementary bases calibrated qubit states guessing probability witness
site:arxiv.org prepare measure randomness "untrusted" sequential detector self testing measurement nonlocal steering input trusted quantum states hidden steering
site:arxiv.org "prior information" guessing two mutually unbiased bases state discrimination with intermediate partial measurement quantum memory measurement robustness 2025 2026
site:arxiv.org sequential quantum random access code early register two measurements Bob Charlie tradeoff biased measurement independent instruments exact tradeoff
site:arxiv.org two trusted inputs calibration four BB84 calibration source randomness self testing prepare measure with instrument qubits early classical measurement guess other measurement
site:arxiv.org quantum guessing probability trusted quantum inputs untrusted measurement sequential instrument certification measurement outcomes delayed input arbitrary common marginal assemblage
site:arxiv.org "state-dependent" measurement incompatibility qubit one state perfect predictability two POVMs state dependent contextuality compatibility pure state
site:arxiv.org jointly measurable POVMs compatible common refinement deterministic on pure state rank one effects postprocessing single state guessing probability incompatibility qubit
site:arxiv.org certify randomness incompatible measurements prepare measure source trusted measurements arbitrary randomness guessing probability common marginal assemblage qubits perfect predictability
site:arxiv.org state discrimination postmeasurement information BB84 guessing probability qubit Ballester Wehner Winter Carmeli HeInosaari complementary basis delayed information
site:arxiv.org quantum intrinsic randomness measurement assemblages incompatibility guessing probability incompatibility one pure input different settings 2026
site:arxiv.org measurement incompatibility perfect guessing probability zero randomness quantum steering assemblage single input arbitrary measurements incompatibility 2025
"2607.08697" "full rank" prepare measure quantifying randomness measurement incompatibility pure qubit
"Quantifying randomness with measurement incompatibility" pure qubit extension classical full rank common kernel
site:arxiv.org 2026 measurement incompatibility "full-rank" "pure" guessing probability "compatible" Eve prepare and measure source trusted randomness
site:arxiv.org qubit rank deficient input kernel dimension one incompatibility compression measurements jointly measurable Eve perfectly predict all measurements
site:arxiv.org "incompatibility" "compression" jointly measurable on every subspace measurements Heinosaari incompatible reducible dimension
site:arxiv.org "incompatibility" "perfectly guess" Eve quantum randomness "prepare" full rank pure 2026
site:arxiv.org source trusted qubit classical Eve robustness joint measurability full rank assumption "guessing" Bell theory classical side information quantum randomness
site:arxiv.org "shorted operator" greatest positive operator range subspace Anderson Trapp formula Schur complement positive semidefinite
site:arxiv.org "shorted" quantum measurement POVM rank one compatibility largest subobservable kernel postmeasurement perfect guessing
site:arxiv.org measurement incompatibility convex weight compatible fraction jointly measurable part common conclusive measurement quantum steering decomposition
site:arxiv.org "incompatibility weight" compatible fraction subnormalised jointly measurable POVM optimal decomposition arbitrary state measurement
site:arxiv.org measurement incompatibility kernel guessing probability prepare and measure rank deficient state supported subspace common part deterministic measurement shorting
site:arxiv.org qubit "guessing probability" "jointly measurable" measurement incompatibility generation state full rank "prepare-and-measure" 2026 common kernel
~~~
