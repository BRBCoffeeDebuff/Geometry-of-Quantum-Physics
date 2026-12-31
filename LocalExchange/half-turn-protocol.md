# 61Z · What can a single phase setting tell us about the spread of the energy?

31 December 2026 UTC · [Source 65eadb2c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/65eadb2c3e5f3f3d8c2a930827871df0d23411cf) · [Plan](../RESEARCH_PLAN.md)

## Screen and question

Take a meter initially at sharp zero, a joint acceptance projection preserving the final meter energy, and any accepted state. Contrast a local phase rotation followed by the optical return of [61Y](unread.md) with a controlled relative rotation on a fresh two-state reference followed by two quadrature readings. Allow arbitrary correlations with the residual system. Ask for the smallest and largest conditional energy variance consistent with the **modulus** of a measured characteristic function at a single delay and a known energy interval. Verify whether an ordinary echo can miss both. Keep all frequencies per original launch.

* [46J §1](../OpticalStates/oneclock-proof.md#1-the-controlled-quantity) gives the same Ramsey test and [46K](../OpticalStates/twoecho-protocol.md) screens return geometry with exact energy support. They test endpoints and orientations on a plane. [Somma, New J. Phys. 21, 123025 (2019), Eq. 1](https://arxiv.org/pdf/1907.11748#page=2), [Mazzola et al., PRL 110 (2013), Fig. 1 and Eq. 6](https://arxiv.org/pdf/1301.7030), [DOI](https://doi.org/10.1103/PhysRevLett.110.230602), give standard characteristic function methods. Use these as prior.
* [Fröwis, Sekatski and Dür, PRL 116 (2016), Eq. 3](https://arxiv.org/pdf/1509.03334#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.116.090801), give the finite-setting statistical angle lower bound on quantum Fisher information. [Macrì, Pezzè and Smerzi, PRA 94 (2016), Eqs. 1–2](https://arxiv.org/pdf/1604.04246#page=2), [DOI](https://doi.org/10.1103/PhysRevA.94.010102), use the sensitivity of an echo to a phase. [Ness et al., PRL 129 (2022), Eqs. 1–4](https://arxiv.org/pdf/2206.14803), [DOI](https://doi.org/10.1103/PhysRevLett.129.140403), cover speed limits on bounded spectra. The angle lower bound on spread is the usual Mandelstam–Tamm result applied to a purification.
* Searches in probability theory, spectroscopy and quantum speed limits, including the phase queries in [61Y](unread-protocol.md), covered selected sources only. Treat elementary chord and variance inequalities as known. The remaining task is to check the **whole interval of ambiguity**, its attainability for visibility alone, and the distinct behavior of the hidden-label control from 61Y. No priority claim.

## Prospective test

Use meter interval $[0,4]$ in units of $\Delta$ and a controlled phase advance of $\pi/4$ per unit relative to a reference. Center the phase at 2. Use $p=1$, with $p=1/8$ as a sensitivity control. Compare a fixed 2, a balanced pair at 1 and 3 with and without ready-label information, an unequal endpoint pair, and a control that also phases the residual. Check both sides of the proposed variance interval with random discrete laws and a continuous one, at phases below, at and above a half turn across the full interval. Include a full-cycle alias. Compare direct reference propagation, an independent characteristic function calculation and exact saturating distributions. Tolerance $10^{-9}$.

For a new experiment allow 10,000 independently randomized launches per quadrature, absolute systematic errors 0.01 on the signed joint means and 0.005 on acceptance frequencies. Use sampling tolerances 0.05 and 0.025 respectively. Exclude a fixed payment only when the entire simultaneous region has normalized visibility below one. Simulate 20,000 experiments per control, with the same phases and a changed ready preparation. Do not treat any of these simulations as evidence of a physical detector.

## Search log

~~~text
variance bounded random variable characteristic function modulus sharp bounds cos variance support Mandelstam Tamm upper lower inequality variance probability theory finite support sine
site:arxiv.org upper bound variance characteristic function finite support sharp sine inequality random variables quantum speed limits reverse Mandelstam Tamm
site:arxiv.org characteristic function of quantum observable interferometric measurement single ancilla Ramsey Hadamard test phase estimation variance detector energy distribution
site:arxiv.org spectral width upper bound fidelity reverse quantum speed limit Popoviciu energy variance bounded spectrum cosine probability 2025 2026
site:arxiv.org measuring energy variance via Loschmidt echo quantum computation classical states finite time upper bound variance eigenstate verification cos
site:arxiv.org verification of eigenstates with single ancilla controlled time evolution phase randomization spectral gap unknown fidelity eigenvalue test cosine 2025 2026
site:arxiv.org lower upper bounds purity spectral dispersion quantum return probability given energy variance bounded spectrum Mandelstam Tamm saturation condition 2026
site:arxiv.org Froewis Loschmidt quantum Fisher information echo mixed state variance versus classical fluctuations phase shift controlled measurement
~~~

## Extension before numerical work

The first candidate upper bound uses the difference of two independent energy draws, as in [Andrews, PRA 75 (2007), Eqs. 5–7](https://arxiv.org/pdf/0705.1823#page=1), [DOI](https://doi.org/10.1103/PhysRevA.75.062112). For a phase span beyond a half turn the two-endpoint construction can fail. Check a second bound by measuring from the interval midpoint. Attempt to fill the whole variance interval up to one full turn, and retain any failure of a single upper formula. Check separate analytic constructions and direct distributions before interpreting the first setting. Additional queries below.

~~~text
site:arxiv.org "characteristic function" "variance" sharp bounds cosine inequalities finite bounded support nonvanishing modulus Luo Zhang moments random variables symmetric
bounded random variable variance characteristic function cosine upper bound moments support equal two points sharp variance sin x convex inverse cosine probability Luo Zhang characteristic function inequality support length
site:arxiv.org maximum energy variance fixed survival probability bounded spectrum closest states inverse quantum speed limit arbitrary fidelity two points endpoint three points 2026
site:arxiv.org cosine squared inverse concavity inequality expected cos variance chord extremal distribution support interval moment problem orthogonalizing
site:arxiv.org discrete spectrum width survival probability energy variance exact achievable region quantum states time limit inverse inequality moments cosine Chebyshev
~~~
