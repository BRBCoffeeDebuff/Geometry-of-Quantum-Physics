# 63B · Can a conserving probe tell how much energy an existing mark stores?

31 December 2026 UTC · [Source 66ec2cc4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/66ec2cc45851d0694366418bbda5c53d04fc111b) · [Plan](../RESEARCH_PLAN.md)

## Screen and scope

Keep [62S](offset.md), bare gaps $0.25,1.25$ and compensated step $0.5$. Use $J=\hbar=1$. Ask whether a **common** interaction with a probe initially in a fixed ground state can tell the alternatives apart from a stable set bit without losing that mark, or when applied to the original live wave. Include a pure state in a degenerate ground space. Distinguish exact conservation of uncoupled energy throughout the interaction from conservation of that energy only after the probe leaves. Also distinguish a returned mark from a mark always present. A probe implementing a Hamiltonian-dependent controlled gate by assumption is outside the comparison.

* [Stroboscopic two-stroke heat engines, Eq. 5 and Appendix A](https://arxiv.org/pdf/2008.07512#page=3), [PRA 102](https://doi.org/10.1103/PhysRevA.102.042217), distinguish a strict commutator condition from switching work. [62S](offset.md) already proves invisibility of the gap on the wave's invariant subspace. Check what strict conservation for both candidate Hamiltonians implies for that subspace.
* [Aharonov, Massar and Popescu, Eqs. 34–36](https://arxiv.org/pdf/quant-ph/0110004#page=8), [PRA 66](https://doi.org/10.1103/PhysRevA.66.052107) address general unknown-energy measurement and time. [Unknown frequencies of many qubits, Eq. 2](https://arxiv.org/pdf/1611.03994#page=2), [PRA 95](https://doi.org/10.1103/PhysRevA.95.062106) uses coherent drives and a probe to implement approximate controlled evolution. [Interaction-free channel discrimination, Theorem 2.9](https://arxiv.org/pdf/2010.00623#page=11) concerns distinguishable interactions in channel dilations. None supplies our strong common-commutator premise.
* [Sjöqvist, Eqs. 5–8](https://arxiv.org/pdf/1511.00911#page=4) and [Holonomic quantum control in diamond, Fig. 1 and Eq. 2](https://arxiv.org/pdf/1705.00654#page=2), [PRL 119](https://doi.org/10.1103/PhysRevLett.119.140503), already give the detuned square cycle, including dark and bright amplitudes, phase and solid angle. [Hyperbolic secant gates](https://arxiv.org/pdf/1704.00803#page=1), [PRA 96](https://doi.org/10.1103/PhysRevA.96.042339), give a smooth alternative. These are prior results. [Atom readout, pp. 1–3](https://arxiv.org/pdf/1106.1854) minimizes emission while distinguishing states. Here the same state is prepared with two possible bare energies. Selected preprints and journal links only. No priority claimed.

## Prospective comparison

For strict conservation check joint states on a live chain under a common commuting coupling and control. For a stored mark after separation, try the established square cycle on a three-level probe with two ground directions and one excited level at the midpoint. Use equal reference and coupled ground amplitudes. Tune one constant coupling and duration to close the two cycles and produce orthogonal readings. Preserve controls for an empty mark, a wrong duration, an erroneous probe gap and a missing reference. Compare analytic populations, full complex matrix exponentials and independent differential evolution. Check commutators, bare energy, interaction energy and bit loss **during** and after the contact. Absolute tolerance $10^{-9}$ for ideal identities, direct timing scan and 40 random cases at seed 630201. A final response with different mark populations or an uncounted energy source fails the stated test.

Primary designed experiment with known set marks uses one signed quadrature at the end, final loss and the loss at the prescribed halfway time on separate runs. Use 5,000 independent launches per setting per gap, systematic bias at most 0.01 per event rate, reject for an absolute rate discrepancy above 0.05 in any of the six comparisons. Ordinary unitary evolution is the comparator. Classical coupled modes give intensities. No inference of counts from intensity alone.

## Search log

~~~text
site:arxiv.org measuring unknown energy eigenvalue without disturbing eigenstate time energy conservation measurement unknown Hamiltonian Aharonov Massar Popescu
site:arxiv.org energy conserving unitary quantum nondemolition measurement unknown energy eigenvalue autonomous measuring energy Wigner Araki Yanase
site:arxiv.org unknown energy gap quantum nondemolition spectroscopy passive probe single qubit virtual excitations full return ancilla frequency two-level
site:arxiv.org Hamiltonian discrimination reversible zero loss interaction free phase discrimination evolution subspace no-go theorem
site:arxiv.org passive spectroscopy nondestructive energy measurement without energy exchange dispersive photon circuit QED virtual transitions
site:arxiv.org energy conserving unknown Hamiltonian thermal operations commuting both Hamiltonians discrimination gap programmable measurement
site:arxiv.org distinguishing quantum channels without interaction amplitude loss bomb tester multi pass information disturbance
site:arxiv.org cyclic detuned Rabi rotation phase gate resonator conditional phase dark bright auxiliary level square pulse detuning cyclic
site:arxiv.org reflectionless Rosen Zener pulse full return arbitrary detuning phase gate hyperbolic secant auxiliary qubit
site:arxiv.org strong energy conservation instantaneous bare energy interaction switching work thermal operations energy conserving unitary drum
site:arxiv.org "Measuring Energy" Popescu unknown Hamiltonian nondemolition energy eigenstate time discrimination control 2026
site:arxiv.org "measuring" energy conserving coherent probe unknown level spacing state nondemolition clock autonomous switching work
site:arxiv.org cyclic bright dark single shot holonomic nonadiabatic gate detuned 2016 phase rotation
site:arxiv.org Sjöqvist nonadiabatic holonomic detuned bright states "Holonomic Quantum Control" 2025 off resonant single shot spin experiment
site:arxiv.org "Projective measurement of energy" unknown Hamiltonian qubits eigenvalue estimation universal 2026
site:arxiv.org strict energy conservation "on/off" work interaction "stroboscopic" autonomous thermal operations unknown gaps 2025
~~~
