# 54G · If light alone takes the history, does a single step follow?

30 December 2026 UTC · [Source 207a797](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/207a797d4578a41a7b1562935ca0d5f271ee55f7) · [Plan](../RESEARCH_PLAN.md)

## Question

Remove [54F's spare blank](blankprice.md). Take a degenerate $d$-dimensional record, radiation initially in the vacuum of $m$ equal-frequency modes, and a nondegenerate battery initially in a sharp energy level. Require the record to end blank, the joint evolution to conserve the bare energy, and the light alone to permit recovery of an arbitrary superposition, including entanglement with a reference. Determine the allowed photon sectors, the minimum mean action and what additionally gives an exact one-step law. Contrast with copying only a classical sign. For imperfect recovery seek a sharp upper bound on Bell overlap at fixed observed vacuum frequency for the maximally mixed input. Compare to reading one port after a coherent rotation. Expose exactly which part assumes a quantized field.

## Established overlap

* [Bartlett, Rudolph and Spekkens, §III, Eq. (3.1) and adjacent discussion](https://arxiv.org/pdf/quant-ph/0610030#page=10), [published review](https://doi.org/10.1103/RevModPhys.79.555). Sending a sign as vacuum or one photon, the absence of coherent single-mode transmission under phase averaging, and the dual-rail code are known. [Earlier invariant encoding](https://arxiv.org/abs/quant-ph/0302111). Here dephasing comes from tracing the energy source, even with a phase reference at the receiver.
* [Knill and Laflamme, Theorem 3.2](https://arxiv.org/pdf/quant-ph/9604034#page=13), [published](https://doi.org/10.1103/PhysRevLett.84.2525), already supply the correction criterion. [Gregoratti and Werner, Proposition 4, Eqs. (18)–(19)](https://arxiv.org/pdf/quant-ph/0403092#page=8), [published](https://doi.org/10.1063/1.1758320), give the exact optimum at a known Kraus label for square maps. Here the light itself labels orthogonal output sectors, which may have different dimensions. [Buscemi, Eq. (6)](https://arxiv.org/pdf/quant-ph/0611111#page=4), [published](https://doi.org/10.1103/PhysRevLett.99.180501), relates environment information and correction.
* [Marvian and Spekkens, pure-state asymmetry](https://arxiv.org/abs/1104.0018), [published](https://doi.org/10.1088/1367-2630/15/3/033001), and [coherence costs, Theorems 1–2](https://arxiv.org/pdf/1906.04076#page=4), [published](https://doi.org/10.1103/PhysRevResearch.2.043374), motivate checking phase resources separately. The small target is the curve at observed vacuum frequency and its interpretation as a reset constraint. Indexed manuscripts and citations were searched selectively. These identities may already be known.

## Tests fixed beforehand

Primary case two modes and a qubit, with levels through two. Sweep vacuum frequency and try to beat the proposed optimum via random isometries and arbitrary recovery channels. Cross-check polar decoding by direct entanglement recovery and a different optimization or exhaustive low-dimensional check. Require equality to $10^{-9}$ and inequalities to $10^{-9}$. Hold out $d=3,4$, higher photon numbers, one mode and a classical-only input. Include a failed postselected measurement and a mean-one comparison. Verify the battery energy loss. Use one prospective unconditional comparison with a calibrated detector and a predeclared joint confidence budget.

## Queries

~~~text
1 quantum erasure information into radiation minimal energy quantum communication bosonic channel transfer qubit vacuum dual rail superselection energy conservation energy constrained coding
2 energy conserving quantum compression degenerate subspace battery ancilla unknown qubit fixed energy shell bosonic quantum codes superselection no reference frame
3 site:arxiv.org decoherence free subspaces U(1) superselection rule dual rail code single photon collective dephasing quantum reference frames Bartlett Rudolph Spekkens
4 site:arxiv.org unitary quantum operations exact battery coherence fixed energy no broadcasting coherence resource theory coherence energy conservation decoupled quantum output
5 site:arxiv.org energy constrained qubit transduction bosonic modes minimum energy Ky Fan compression average photon number passive codes bosonic noiseless channel one shot
6 site:arxiv.org energy preserving quantum information transfer irreversibility degenerate Hamiltonian qubit battery conservation law WAY measurement degenerate state pure energy sector
7 site:arxiv.org quantum error correction correctable erasures symmetry superselection projectors charge sectors Knill Laflamme reference frame bosonic number coherences dual rail information disturbance
8 site:arxiv.org portable quantum information unitarily invariant encodings collective U(1) fixed total photon numbers superselection Bartlett nonabelian decoherence free quantum communication
9 site:arxiv.org exact state transformations pure U(1) asymmetry characteristic function stochastic convolution pure output Marvian Spekkens reversible group entanglement
10 site:arxiv.org minimum number of photons for quantum communication absence shared phase reference energy per qubit restricted dimension subspace noiseless identity fixed photon sector
11 site:arxiv.org energy conserving optical transducer minimum required photons qubit zero photon component unknown photons entanglement fidelity partially quantum encoding energy constrained distinguishability
12 site:arxiv.org classical capacity phase randomized photon number single shot optimal low energy Holevo telecom cost per qubit bosonic phase noise common clock
13 site:arxiv.org channel fidelity optimal correction environment measurement Gregoratti Werner trace norm absolute value Kraus operators entanglement fidelity feedback sum tr square recovery environment assisted
14 site:arxiv.org erasure quantum channel known syndrome polar decomposition optimal recovery entanglement fidelity trace norm Kraus operators environment assisted correction singular values
15 site:arxiv.org quantum channel erasure entanglement fidelity vacuum probability transfer unknown qubit bosonic total photon number dephasing dual rail quantum code average energy
~~~
