# 76S · How accurately can the returned signal tell us what the memory received?

1 January 2027 UTC · [Source 95718430](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/95718430ccba8b5e17e6786cc313c78fa5d5acb9) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and closest results

Replace [76R](wheretheenergywent.md) by a quantitative test. Assume exact additive endpoint balance. Seek a bound on the mean square difference of the two centered energy labels in terms of accessible exchange readings from [76Q](roomforlabels.md). Avoid dividing by the least occupied memory weight. Then try to dispense with the entangled references for two equal binary spectra.

* [Scarani et al., Eqs. (4)–(6)](https://arxiv.org/pdf/quant-ph/0110088#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.88.097905), already give the excitation preserving binary parametrization for thermalizing machines. Treat consequences for populations as known collision physics. Check whether weaker assumptions suffice for a readout. Compare the exact [charge motion literature](wheretheenergywent-protocol.md) and [exchange measurements](roomforlabels-protocol.md).
* [Girling, Cirstoiu and Jennings, Thms. IV.1–IV.2, Eq. (28)](https://arxiv.org/pdf/2303.02662#page=7), [PR Research](https://doi.org/10.1103/PhysRevResearch.6.023090), treat pairs of channel unitarities, in particular complementary outputs of isometries. The physical memory of a mixed implementation can miss part of the purifying environment. [Covariant codes, Thm. 1](https://arxiv.org/abs/2005.11918), [Quantum](https://doi.org/10.22331/q-2021-08-09-521), constrain correction under noise, a different observable.
* [Zhou and Harrow, Thm. 2 and App. C](https://arxiv.org/abs/2204.10341), [PRB](https://doi.org/10.1103/PhysRevB.106.L201104), start from entanglement velocity. [Perturbed circuits, Secs. I–III](https://arxiv.org/abs/2006.07304), [PRX](https://doi.org/10.1103/PhysRevX.11.011022), study correlations during circuit dynamics. Here use one finite channel, a hidden mixed memory and actual energy readings. Indexed text and open manuscripts, no priority claim.

## Checks

Compare a direct quantum calculation including memory coherence, a classical input-output balance, full exchange and an incomplete two-level exchange. Check larger dimensions, degeneracy, unmatched spectra, energy shifts, singular states, loss of balance and retained input information invisible to the populations. Try to saturate the bound. Fixed numerical tolerance $10^{-9}$, seed 76019.

One binary readout test if the shortcut holds. Independent fair input bits, equal spacing, all preparations, 4,000 shots. Reject hidden mismatch at least .10 against a .02 target with total systematic probability error at most .005. One-sided binomial risk .001, joint calibration risk .001, power target .95. Check 20,000 synthetic campaigns. Include the cost of using two exchange signs instead. Larger cases algebraic checks only.

## Search log

~~~text
approximate dual unitary gates charge conservation robust solitons near dual unitarity error bound
arxiv "dual-unitary" "charge" weakly perturbed soliton transport conserved diffusion near circuits 2026
arxiv approximate symmetry preserving quantum erasure dimension thermalization channel transfer no-hiding energy fluctuations bound
robust no hiding theorem mixed ancilla energy preserving quantum channel approximate input independent environment
unitarity of quantum channel norm complementary conserved charges erasure error tradeoff additive covariance decoupling trace
approximate dual-unitarity gate "Frobenius" distance entanglement entropy approximate theorem Zhou Harrow
energy preserving quantum channels coherence time twirling environment dephase superoperator covariance
approximate Eastin Knill theorem charge fluctuation complementary channel conservation erasure bound reference
quantum unitarity "depolarizing" "energy" collision model imperfection swap energy conserving norm lower bound
site:arxiv.org dual unitary approximate near dual unitary dynamics perturbed circuits generic 2025 2026
site:arxiv.org "approximate dual" Zhou Harrow maximal entanglement approximate unitarity
site:arxiv.org new perspectives covariant quantum error correction conservation charge fluctuations decoupling
site:arxiv.org "no-hiding" robustness mixed ancilla complementary channel information disturbance theorem
site:arxiv.org thermal operations covariance dephasing twirling time translations energy conservation thermal coherence Lostaglio bound
site:arxiv.org unitarity "complementary" channels no-hiding tradeoff unitarity approximate
site:arxiv.org "dual-unitary" conservation perturbed symmetry crossings ballistic charge diffusion phase swap
site:arxiv.org bound on transport from low channel unitarity "purity" shielding energy time translation covariant
energy conserving qubits swap error probability heat exchange probability covariance two point measurement transition binary
two level system qubit energy conserving thermal operation generalized amplitude damping contraction swap angle heat expectation channel population
binary quantum memory erasure energy transfer probability output input correlation qubit bath swap formula
two qubits excitation conserving exchange energy probability transition single excitation partial swap universal thermalization scarani
covariance relation energy exchange conditional outcome quantum heat finite bath two qubits partial swap
arxiv energy preserving qubit thermal operations population damping transition probability Ziman thermalization swap
~~~
