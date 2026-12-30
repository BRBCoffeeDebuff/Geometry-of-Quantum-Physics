# 47G · Can arbitrarily many readers keep fixed interference?

30 December 2026 UTC · [Source 4e7d799](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4e7d799d99f509f4934c882ba4d07505afc713cb) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Relax [47F](softnoise.md) to any joint Gaussian preparation having the same exactly thermal one-mode marginals. Keep $N$ equally displaced modes, relative local variance $x>1$, fixed local score $r>0$, and now require $D=-2\log V\le D_*$ **independent of array size**. Read local position quadratures with phase calibration. Test whether joint evidence grows without limit, and charge for creating correlations as well as signal energy.

* [Adesso and Illuminati, p. 2 after Eq. (3)](https://arxiv.org/pdf/quant-ph/0703277#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.99.150501), discuss fully symmetric pure Gaussian states and reduced determinants. [Eisert et al., Theorem 1](https://arxiv.org/pdf/quant-ph/0703225#page=4), [CMP](https://doi.org/10.1007/s00220-008-0442-4), characterize compatible marginal and global symplectic spectra. The state family and covariance constraints are prior work.
* [Distributed sensing, Eqs. (1)–(3)](https://arxiv.org/pdf/1711.10459#page=2), [PRA](https://doi.org/10.1103/PhysRevA.97.032329), uses a split squeezed input and a collective estimator. [Superbroadcasting](https://doi.org/10.1088/1367-2630/8/6/099) treats copying noisy continuous-variable signals. Here a known control displaces prepared oscillators, with no unknown input state to clone. [Amplified information](https://doi.org/10.1103/PhysRevLett.129.010401), [apparatus records](https://arxiv.org/abs/2610.07568) (preprint) and [47F](softnoise-protocol.md) address related issues of inference and redundancy.
* Screened papers, citation leads and abstracts. The remaining comparison combines fixed thermal single-mode states, controlled fringe visibility, evidence from all observed readings, and the cost per reader. No priority claim for this combination.

## Fixed tests

Derive a sharp visibility bound, seek an explicit realization with $x=2,r=1,D_*=4$ for growing $N$, check zero temperature, and vary one condition by mixing each mode with independent thermal noise before encoding. Compare the angle of the collective direction to uncertainty constraints. Derive the leading reversible preparation cost if possible. Test by independent covariance eigenvalues and constrained minimization or density matrices to $10^{-6}$ with cutoff errors separate. Predict collective error from local quadrature data with a held-out larger array. For 16 readers compare the interference with passive preparation at absolute probability bias .002 and .01 decision errors. No postselection.

## Queries

~~~text
1 symmetric pure continuous variable Gaussian GHZ states optimal collective quadrature squeezing at fixed local energy correlations variance optical multi mode entanglement
2 site:arxiv.org fixed marginals symmetric Gaussian states pure maximal entanglement quadrature variance total momentum covariance GHZ Adesso Serafini
3 site:arxiv.org quantum marginal problem pure Gaussian states local symplectic eigenvalues Eisert symmetric covariance
4 site:arxiv.org quantum Darwinism correlated environmental fragments Gaussian squeezed redundancy decoherence records quantum Brownian motion many observers
5 site:arxiv.org simultaneous broadcasting thermal Gaussian states many modes signal-to-noise information cloning displacement coherent states superbroadcasting
6 site:arxiv.org squeezing collective quadrature entanglement enhanced distributed sensing Gaussian displacement optimal homodyne identical noisy marginals
7 site:arxiv.org Gaussian bath correlated initial state path visibility squeezed ancillas quantum Darwinism many observers redundant information
8 site:arxiv.org Adesso 'fully symmetric' 'pure' covariance matrix N-mode continuous variable GHZ entanglement correlations n-mode elements
9 site:arxiv.org 'fully symmetric' symmetric GHZ pure standard form N-mode entanglement squeezing n mode covariance matrix Wolf Gaussian collective
10 site:arxiv.org quantum Darwinism records 'correlations' fragments records without decoherence entangled environment redundancy branching structure 2026
11 site:arxiv.org Gaussian states decoherence Darwinism correlated environments multilayer environment quantum information squeezing environmental entanglement records squeezed bath
12 site:arxiv.org exact optimal trade-off redundant information multiple observers environment fidelity visibility interference shared correlation photon entanglement joint information
~~~
