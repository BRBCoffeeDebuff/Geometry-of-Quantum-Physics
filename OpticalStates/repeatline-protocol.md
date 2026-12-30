# 43F · How large can the order-sensitive coefficient be?

30 December 2026 UTC · [Source a24295f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a24295f0c7f6ec6846bb45fb36efa698f7964bad) · [Plan](../RESEARCH_PLAN.md)

## Screen and claim

Use [43D](mixedprobe-proof.md) and [43E](separated-proof.md). Seek the sharp upper limit on $b_{12}$ at given two-point matrix $\Gamma$ using only positivity of a state with **two identical complex insertions**. Compare the limit with one spin pair. Check whether the strength is quantized, and distinguish a vanishing vector from a physical detector rule.

* [Nielsen, Cirac and Sierra](https://doi.org/10.1088/1742-5468/2011/11/P11014), published 2011, [Eq. (6) and its verification](https://arxiv.org/pdf/1109.5470#page=5), give the familiar lowest null vector of the affine spin module. In the vacuum at level one the square of the first raising current vanishes. [Dong and Mason, Theorem 3.1](https://arxiv.org/pdf/math/0601569#page=4) covers integrability under stronger vertex-algebra hypotheses. Root length estimates such as the symmetric-space calculations in [Liu, §§5–6](https://arxiv.org/pdf/math/0505626#page=12) use a known algebra and metric. Here neither a level nor a closed Lie algebra is supplied.
* [Tichy, Bouvrie and Mølmer](https://doi.org/10.1103/PhysRevA.86.042317), published 2012, [Eqs. (1)–(5)](https://arxiv.org/pdf/1208.5985#page=2), give the exclusion and purity calculation for composite excitations. [40Y](chargecost-protocol.md) and [the pole study](onepole.md) cover rank-one pulses, lattice realizations and the origin of the charge scale. These mechanisms are prior, as are affine four-current formulas in [43E's screen](separated-protocol.md). The question is how far the low-order result extends on a translation line.
* Searched unitarity bounds, current bootstrap, null vectors, Lie metrics and wave-packet exclusion. Public texts and selected references only. No claim of priority.

## Fixed comparison

1. Normalize a nonsingular measured pair to the same variances as the spin example, handling a singular matrix separately. Test complex linear polarization and a one-sided pulse of one pole on the line. Justify the noncompact limit using smooth compact tests. Determine all allowed strengths or leave gaps explicit. Test real polarizations, perturb the pulse and compare higher harmonics. Avoid assuming an action quantum or a compactified theory for the unknown fields.
2. Check the repeat norm independently by exterior products of occupied transitions, including a bosonic auxiliary channel, a held-out intermediate strength, rank two and a complex pulse with smooth truncation. Compare with the four-point inference. Require $10^{-8}$ error on finite examples and demonstrate convergence to the one-pole limit. Refine Fourier and level cutoffs separately. Deliberately count the lower edge or permit distinguishable repeated fermions. Examine an attempted strength above the spin value.
3. Give a concrete conditional preparation and readout if one exists. Use a single controlled repeated insertion with a recorded failure outcome as well as success. Specify interaction, truncation or sector, comparator, systematic allowance, and a one-sided .01 size and miss calculation. Separate any calibration of the insertion operator from properties of the unknown field.

## Queries

~~~text
1 affine su2 null vector repeated raising current J+ -1 vacuum highest weight level k norm Kac Moody integrability exclusion principle
2 site:arxiv.org affine SU(2) null vector current J+ vacuum k+1 integrability highest weight unitarity level 1 norm
3 site:arxiv.org invariant inner product compact Lie algebra bound norm of commutator highest root sectional curvature biinvariant metric equality
4 site:arxiv.org current algebra four point positivity bootstrap Kac Moody upper bound structure constants central charge continuous nonabelian
5 site:arxiv.org conformal bootstrap affine level unitary k bound chiral currents OPE coefficient su(2) Kac-Moody four current positivity
6 site:arxiv.org chiral current level 1 SU2 exclusion principle fermions weak null vector vacuum current-current relations principal subspace
7 site:arxiv.org quantum Hall two electron minimal excitations lorentzian pulses leviton singular values Hankel rank one Hardy projection Pauli
8 "null vector" "SU(2)" WZW current algebra vacuum level k+1 site:arxiv.org Nielsen Cirac Sierra
9 site:arxiv.org principal subspaces integrable representations affine sl2 relations currents k+1 vertex operator algebra Georgiev Feigin
10 site:arxiv.org normalised root highest long root length 2 commutator Lie norm maximal sectional curvature compact group symmetric space
11 site:arxiv.org chiral current exclusion spinon Yangian symmetry SU(2) level 1 null fields spin 2 WZW
~~~
