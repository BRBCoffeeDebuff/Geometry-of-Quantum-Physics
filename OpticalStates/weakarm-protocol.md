# 54Y · How robust is the three-site constraint on unwanted receipts?

30 December 2026 UTC · [Source 2682a21](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2682a210f0fc4d0890adfbaa448fede7788fb0b2) · [Plan](../RESEARCH_PLAN.md)

### Aim

Assume a calibrated input state $\psi$ on at least three occupied paths, a fixed independent shared preparation and local isometries. Observe a joint test for that same **signal wave** after the device with failure probability $\epsilon$. Seek a finite bound for the total probability of an output outside the one-excitation sector on a different input. Keep any dependence on the weights explicit, with no hidden apparatus dimension factor. Resolve zero versus two or more, with arbitrary local leakage if possible. Test which conclusions need purity of the output, and whether an arbitrarily weak third path works at fixed precision. Do not equate a test of the reserve with a test of the signal.

### Comparison before derivation

* [Efficient verification of Dicke states, Theorem 1 and Eq. (7)](https://arxiv.org/pdf/1904.01979#page=2), [published](https://doi.org/10.1103/PhysRevApplied.12.044020), verifies a particular W state. [Fadel, §IV](https://arxiv.org/pdf/1707.01215#page=6), arXiv version, and [self-testing through projections, discussion of W states pp. 10–11](https://arxiv.org/pdf/1707.06534#page=10), [published](https://doi.org/10.1088/1367-2630/aad89b), address other certification assumptions. The new target concerns **different inputs** to the same isolated sites.
* [Kretschmann, Schlingemann and Werner, Theorem 1](https://arxiv.org/pdf/quant-ph/0605009#page=6), arXiv version, relates whole channels and dilations. We have just one calibrated setting. [Borba and Schwerdtfeger, introduction p. 2](https://arxiv.org/pdf/1610.01357#page=2), arXiv version, review the signless Laplacian zero eigenvalue criterion. This is relevant to the [54X triangle argument](thirdport-proof.md). Selected citation search, no priority inference.

### Check before extrapolating

Compare direct quantum circuits and ordinary correlated routing. Try small angular errors, an incorrect phase, ideal and deliberately weak third arms, independent random gates, a control with the wrong premise and an input coupled to an external register. Seek the worst possible signal for each tested device by a separate linear calculation. Reject a bound exceeded by more than $10^{-9}$. Separate exact inequalities and sampling sensitivity. Give an upper confidence calculation for all-trial rates and account for detector calibration.

## Queries

~~~text
1 robust local channel preserving pure multipartite W state approximate single excitation stability dimension independent calibrate unwanted double excitation leakage
2 site:arxiv.org W state robust self testing fidelity device independent robust W state W N extraction map isometry approximate errors Luo 2026
3 site:arxiv.org graph signless Laplacian triangle incidence full rank bounds bipartite smallest eigenvalue complete graph weighted stability
4 site:arxiv.org robust certification quantum channel pure state preservation approximate local unitaries shared entanglement isometry gentle measurement extraction W single excitation no communication
5 site:arxiv.org local verification W states optimal second eigenvalue excitation leakage probability estimation quantum certification self testing
6 site:arxiv.org quantum channel fidelity and trace distance bounds approximate Stinespring continuity energy preserving isometry nearly pure reference output measurement
7 site:arxiv.org Efficient verification Dicke states W states Liu Yu Shang Zhu Li local measurements spectral gap
8 site:arxiv.org device independent robustness self-testing Dicke states W state family analytic bound W state isometry generalized qubits 2025 2026
9 site:arxiv.org robust self testing multipartite states projections W three general Dicke state 1707.06534 robustness errors
10 site:arxiv.org signless Laplacian eigenvalue bipartiteness weighted graph incidence matrix smallest eigenvalue triangle theorem nonbipartite
11 site:arxiv.org Stinespring continuity theorem Kretschmann Werner information disturbance diamond norm fidelity dilation isometry
12 site:arxiv.org approximate nondisturbing channel excitation pure state one test state infidelity local quantum channel robust stability fixed points entanglement preservation
~~~
