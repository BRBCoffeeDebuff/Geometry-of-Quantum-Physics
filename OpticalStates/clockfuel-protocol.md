# 52A · How much reference does a conserving six-phase measurement need?

30 December 2026 UTC · [Source 4c68369](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4c6836980c4022a40c82d03a8d66ddb077bd8963) · [Plan](../RESEARCH_PLAN.md)

## Claim and fair comparison

Keep the [51Z](sixclock-proof.md) six equally likely phases, two equally likely settings and prescribed scoring rule. A signal of amplitudes $(3,\sqrt6,1)/4$ has generator orders $0,1,2$. Give the receiver one independent reference state per trial, with known phase convention and generator bounded below. The total generator is additive. Each allowed effect commutes with every total spectral projection. Equivalently allow energy-preserving unitaries, degenerate blank memory and invariant readout. No uncontrolled drive or label of the true phase. The reference can be consumed. First compare a switch-selected measurement and a common prior measurement **both** restricted to this reference. Then compare the first to the unrestricted common bound from 51Z. Include both finite width and mean cost. The physical unit of energy per order is stipulated, and could equal $\hbar\Omega$ in a frequency experiment.

## Originality screen, nearest results

* [Navascués and Popescu, §5.1 Eqs. 32–34 and §5.2 Eqs. 36–39](https://arxiv.org/pdf/1211.2101#page=16), [PRL 112, 140502](https://doi.org/10.1103/PhysRevLett.112.140502), already optimize neighboring amplitudes for energy-restricted qubit measurement accuracy with a dimension or mean constraint. The sine vector, Bessel recurrence and general block method are prior work. [Marvian and Spekkens, mode trace norm discussion pp. 6–7](https://arxiv.org/pdf/1312.0680#page=7), [PRA](https://doi.org/10.1103/PhysRevA.90.062110), identify mode monotones. [Ozawa](https://arxiv.org/abs/quant-ph/0112154) addresses measurement noise under conservation. A recent [spin-conserving model study](https://arxiv.org/abs/2606.02861) concerns a different target.
* [29Y](../LoopPhase/ladder-proof.md) prices partial exchange and [29Z](../LoopPhase/reader-proof.md) the readable record left over by that interaction. [34O](../RayGeometry/energyref-proof.md) uses total spectral measures in a one-sided acceptance test. [50U](paidref-proof.md) charges a coherent reference under total photon counting. Our total is the phase generator and the signal has two simultaneous neighboring coherences. Determine whether they can both exploit the same mixed and possibly degenerate reference in both games. No claim of priority from this limited indexed search.

## Predetermined checks

Compute direct block probabilities without inserting the proposed optimal error into the measurement. Check an energy eigenstate, a phase-scrambled state, a complex pure reference, degenerate mixed blocks, absence of a resonant gap and an illegal drive. Test consecutive widths from one to ten levels and hold out 17. Require independent agreement within $10^{-8}$ for risks and positivity. Check the mean threshold by both recurrence or dual bounds and direct finite matrices. Report when an apparent separation depends on how the competing receiver is charged. All launches count.

## Queries

~~~text
1 bounded phase reference operational distinguishability superselection U(1) first mode coherence adjacent energy quantum discrimination maximum visibility quantum information
2 site:arxiv.org exact measurement error Wigner Araki Yanase bounded phase reference qubit sine state adjacent coherence energy conservation diamond norm
3 site:arxiv.org postmeasurement information discrimination phase measurement compatibility finite phase reference energy constraints covariant U(1) reference frame asymmetry noncommuting measurements
4 site:arxiv.org bounded reference frames phase discrimination superselection optimal reference phase POVM adjacent number coherences mode trace norm resource asymmetry Marvian
5 site:arxiv.org energy conserving quantum measurements battery finite average energy optimal discrimination adjacent square root sum amplitudes Navascues Popescu Bessel 2026
6 site:arxiv.org six phase measurement incompatibility multiport compatibility constrained additive conservation laws quantum clocks measurement apparatus energy reference adjacent sector 2026
7 site:arxiv.org Marvian Spekkens phase reference measurement optimal alignment mode 1 shift operator trace norm covariant modes density matrix additive energy
8 site:arxiv.org finite energy battery measurements Navascues Popescu 2026 bounds asymmetry measurements optimal sine state quantum battery coherent shift cost
9 site:arxiv.org Wigner Araki Yanase POVM phase measurements finite reference frame number constraints exact simultaneous noise incompatibility post measurement conservation law
10 site:arxiv.org superselection rule which path single photon entangled reference coherence energy conservation phase discrimination Paterek Wiseman harmonic sine maximum
11 site:arxiv.org reference frames measurement incompatibility relative phase observables covariant finite frame compatibility threshold Weyl symmetry 2026
~~~
