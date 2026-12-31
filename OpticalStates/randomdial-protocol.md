# 55Q · Can random durations certify the motion between clock ticks?

30 December 2026 UTC · [Source af91043](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/af910439aae28b0b3e90c07c1ae2f95922ed11c6) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Use the same repeatable signal, coherent reference and three individually controlled arms as in [55P](steporder.md). Fix one orientation for the expected turn. Test a coherent cancellation of the sum of the three one-arm waves against $(2+e^{it})$ times the input for a common random duration $t$. Also check two minus signs when two distinct arms are controlled in random order with **independent** random durations. Each duration is uniform from zero to $2\pi$ in units of a calibrated reference period divided by $2\pi$. Predict the sequential response at settings chosen separately, including the three half-turn marks. Try to dispense with the generator bound, use of an inverse and commutation. Explicitly charge the extra reference assumption and the law of repeated time increments.

## Prior work

* [Boixo, Knill and Somma, Theorem 1](https://arxiv.org/pdf/0903.1652#page=3) (QIC 9, 833–855, 2009) bound a randomized dephasing operation by a characteristic function on energy gaps. [Choi et al., Eq. 3](https://arxiv.org/pdf/2009.04092#page=2) ([PRL](https://doi.org/10.1103/PhysRevLett.127.040505)) filter energies by repeated ancilla comparisons. These are precedents for filtering phases by random times. They do not assume our three independent unknown arm dynamics or seek their common decomposition on one preparation.
* [Ding et al., Theorem 3.1](https://arxiv.org/pdf/2402.01013#page=10) ([Quantum](https://doi.org/10.22331/q-2024-10-02-1487)) estimate dominant frequencies under weight conditions using a Gaussian filter. [Natarajan and Vidick, informal Theorem 4](https://arxiv.org/pdf/1610.03574#page=5) ([STOC](https://doi.org/10.1145/3055399.3055468)) test operator relations on a shared state using a nonlocal game. We trust coherent control and a phase reference and ask only for a calibrated preparation. Neither parameter estimation nor device-independent certification is claimed.
* The on-state caveat and gate literature in [55P](steporder-protocol.md) still apply. Searched earlier phase randomization, later filtering and representation testing, plus multipath witnesses. Indexed texts and public versions only. No priority claim.

## Before fitting or sampling

Compare ordinary controlled unitary evolution and a classical wave on the full network. Count a trial with zero or multiple marks as error. Include known good examples under basis changes, fractional rates, interacting axes, a faster device passing a finite dial, and a smooth time-dependent control that breaks the constant-generator law. Compare a direct control-branch calculation to sequential projections and an independent integral or analytic check. Test all six arm orders and settings outside the integration nodes. Target absolute agreement $10^{-8}$ on converged calculations. Separate integration error from finite trial uncertainty and clock calibration. Retain a failed bound or a large constant. A null comparison would concern phase response only.

## Queries

~~~text
1 random continuous time evolution phase aliasing Hamiltonian learning randomized times spectral measure quantum eigenvalue estimation Fourier transform
2 site:arxiv.org rigidity testing continuous unitary representations random quadratures certification state dependent Weyl relations
3 site:arxiv.org quantum property testing continuous functions homomorphism stability random pairs one parameter group Fourier quantum
4 site:arxiv.org verifying Hamiltonian evolution controlled unitaries random times spectral gap filter average
5 site:arxiv.org testing which path single excitation noncommuting projectors interferometry null reference continuous phase discrimination
6 site:arxiv.org certifying single photon time-bin interferometer coherences witness multipath phase random controls
7 site:arxiv.org quantum phase randomization evolution projection Boixo Knill Somma eigenpath
8 site:arxiv.org quantum eigenvalue estimation random samples Gaussian filter time aliasing Ding Lin QCELS unbounded
9 site:arxiv.org randomized time quantum spectroscopy rodeo algorithm eigenstate preparation original
10 site:arxiv.org quantum linearity test self-testing Pauli observables state dependent approximate group representation finite
11 site:arxiv.org path identity phase randomization projection photon number certification optical interference photon statistics
12 "Quantum state preparation by phase randomization" Boixo 2009 doi theorem randomized time dephasing eigenstates
13 "Rodeo algorithm" quantum energy filtering generalization later controlled time evolution measurements
14 "Pauli braiding test" robust representation self testing stability operators Gowers Hatami Natarajan Vidick
~~~
