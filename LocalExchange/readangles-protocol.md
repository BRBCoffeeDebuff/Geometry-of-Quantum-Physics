# 87W · Do relative phases alone give a globally stable inverse of all shares?

2 January 2027 UTC · [Source 53445d8b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/53445d8b67465663ac7d7a44a4121841212b9b61) · [Plan](../RESEARCH_PLAN.md)

## Prior and specific question

[87V](phaseorder.md) compares two inputs to the **same** Fourier curve within a run. Two distinct preparations change the center and therefore the curve. For the same fixed positive gains and known offsets, ask whether the $m-1$ corrected relative phases at one turn determine the entire normalized share vector globally, including boundary points. Work in $0<T\le4$. Seek stability in frequencies and state the dependence on small gains. No absolute phase, powers, rank oracle or second illumination.

* [Chen and Ng, Theorem 1](https://arxiv.org/pdf/2209.12824#page=6), preprint v3, recover directions in a phase-only problem with random linear measurements. [Haah, Kothari and Tang, Theorem 1.3](https://arxiv.org/pdf/2108.04842#page=5), [related publication](https://doi.org/10.1038/s41567-023-02376-x), use short-time unitary queries for learning a low-intersection Hamiltonian. Neither uses these deterministic nonlinear relative phases on a normalized simplex.
* [Bal and Terzioglu, p. 6](https://arxiv.org/pdf/2001.06095#page=6), [Inverse Problems](https://doi.org/10.1088/1361-6420/ab844b), review global injectivity on boxes via the Gale–Nikaido criterion. Our frequency domain has a normalization constraint and phases lose a common offset. [87S](resolveall-protocol.md) covers local recovery and alternative controls. The remaining step is to bound the change of the actual central wave and remove the common additive ambiguity using normalization.
* Searches include later Hamiltonian learning, phase-only recovery, stability and inverse graph problems. Selected accessible texts. No priority inference.

## Design

Compare two distinct feasible preparations using the same pulse. Primary pair is [87T](sameall.md) at $T=4$. Include a simplex vertex, equal inputs, weak gain, nearby perturbations, the second numerical solution of [87S](resolveall.md), and a deliberately uncalibrated relative phase. Test 256 pairs for each of 2, 3, 8 and 16 branches at $T=1,4,8$, seed 8723. Use independent propagators, refinement target $10^{-7}$ for complex amplitudes. Report both phase and frequency differences. Attempt to break the bounds at longer duration. No claim about optimal constants. Use .001 radian budget per measured reference phase and simultaneous coverage. A single conventional coherent measurement of the same amplitudes has the same angles.

## Search log

~~~text
site:arxiv.org global identifiability relative phases alone diagonal Hamiltonian star quantum dynamics single time inverse problem graph site energies recovering one pulse
site:arxiv.org “Hamiltonian learning” single time short dynamics injectivity inverse function bi-Lipschitz unknown interactions local observables
site:arxiv.org efficient hamiltonian learning short time injectivity phase derivatives experiment single Hamiltonian evolution local observables inverse function Haah Kothari Tang
site:arxiv.org "phase-only" measurements stable recovery unknown real signal complex phases embeddings relative angles uniform inverse Lipschitz
site:arxiv.org phase-only reconstruction exact sparse real signal phases nonlinear signals global phase ambiguity positive normalization
site:arxiv.org global univalence diagonally dominant mapping perturbation identity Gale Nikaido P-matrix quantitative inverse Lipschitz simplex
site:arxiv.org quantum Hamiltonian identification star graph return angles phase differences reconstruction probabilities single site energies time trace
site:arxiv.org inverse quantum spin network field strengths graph star frequency recovery complete dynamics relative phase Hamiltonian tomography
site:arxiv.org 2026 short time hamiltonian learning single state measurement optimal bi Lipschitz stability injectivity state tomography
"single" "Hamiltonian" "relative phases" diagonal entries determination tomography one evolution unknown frequencies single time global inverse
site:arxiv.org phase retrieval unknown frequency spacings single snapshot coherent signal common pulse spectral phase differences identification blind inverse
site:arxiv.org graph inverse Schrödinger unknown potential uniqueness final time one measurement coefficient solution parabolic discrete
site:arxiv.org 2025 2026 "phase-only" reconstruction embedding stable global recovery phase-only measurements
"Uniform Exact Reconstruction of Sparse Signals" phase only measurements DOI Chen Ng IEEE
site:arxiv.org "short-time" learning Hamiltonian inverse Lipschitz Pauli expectation time Haah Kothari Tang Theorem real time evolution
site:arxiv.org "phase-only" RIP Gaussian recovery noisy stability 2026 phase relative normalization
~~~
