# 76N · Can a middle reading reveal coherence between the two outer energies?

1 January 2027 UTC · [Source 717f07b0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/717f07b046c1dae22542aff98bf1acd8e58d7b77) · [Plan](../RESEARCH_PLAN.md)

## Smallest useful comparison

In [76M](latemirror.md) make the last label a preset middle reference. Use the calibrated three-level first memory with energies $0,\Delta,2\Delta$, then the local reflection of [76K](reflectedbins.md). Test how much coherence across the entire energy gap the middle-output probability forces, with no assumptions on the two shorter coherences or populations. Seek the exact envelope, including mixed states. Identify the implications for closed energy-conserving preparation and break the conclusion by involving the supply in the final operation.

* [Ringbauer et al., Eq. (9)](https://arxiv.org/pdf/1707.05282#page=6), [PRX](https://doi.org/10.1103/PhysRevX.8.041007), give the sharp sum of the largest k squared coefficients for overlap with a state having coherence number at most k. That counts levels regardless of separation. [Quantitative coherence witnesses](https://arxiv.org/abs/1705.09027), [Ann. Phys.](https://doi.org/10.1016/j.aop.2017.10.015), study witness bounds. One specific distant matrix element is the target here.
* [Marvian and Spekkens, Prop. 4 Eq. (2.16)](https://arxiv.org/pdf/1312.0680#page=7), [PRA](https://doi.org/10.1103/PhysRevA.90.062110), bound the trace norm of each symmetry mode. [Translational asymmetry, modes on p. 12](https://arxiv.org/pdf/1602.08049#page=12), [PRA](https://doi.org/10.1103/PhysRevA.94.052324), distinguishes physical energy gaps from arbitrary basis labels. [Coherence cost of a gate, Thms. 1 and 2](https://arxiv.org/pdf/1906.04076#page=4), [PR Research](https://doi.org/10.1103/PhysRevResearch.2.043374), concerns accuracy for implementing a full unitary. A single output on an unknown preparation is a different question.
* [Agler et al., sparse positive matrix decomposition](https://doi.org/10.1016/0024-3795(88)90240-6), Linear Algebra Appl., is relevant to zero coherence beyond a given gap. [65E](tworeceipts.md), [65G](clockreuse.md) and [69E](supplyphase.md) already show how a reference changes what a register can reveal. Public articles and indexed excerpts including later work. No priority claim.

## Checks set in advance

Use a fixed middle reference on every launch, with no conditioning on a successful record. Independently calibrate energy spacings and the three-mode reflection. Compare ordinary quantum and classical coherent waves. Extremize the score at fixed outer coherence and compare with an independent eigenvalue bound and random states to $10^{-9}$. Include a coherent superposition of the outer levels alone, a mixture of adjacent packets, narrow total energy, broad diagonal energy, hidden correlations and a joint reading at fixed total energy. Verify conservation of a joint gate to $10^{-10}$.

Use a primary null of no input coherence across two energy steps with closed preparation, local readout and no imported coherence during preparation. Simulate 20,000 campaigns with seed 76014, 300 attempts, .01 absolute bias allowance and one-sided .001 sampling risk plus .001 calibration risk. Target 95% power at ideal middle probability .8. Validate the predicted coherence on fresh preparations with a direct outer-pair analyzer. The analyzer and the final reflection are driven operations. Never count their power as free.

## Search log

~~~text
site:arxiv.org coherence number witness fidelity maximal overlap k coherence pure state largest k components multilevel coherence robustness
site:arxiv.org energy coherence width effective energy bandwidth superposition energy levels mode asymmetry time translations resource theory lower bound fidelity
site:arxiv.org energy spread coherence length number consecutive energy levels Hamiltonian fidelity coherence witness macroscopicity diameter
site:arxiv.org bounded energy support pure packets mixture resource theory asymmetry coherence rank modes superposition gap measure size
site:arxiv.org work cost implementing quantum gate conserved energy resource theory Wigner Araki Yanase finite battery errors coherent reference
site:arxiv.org quantum reference frames relative coherence stationary global system Page Wootters total energy joint measurement internal relational clock coherences
maximum fidelity pure state bounded support bandwidth mixture banded density matrix chordal local coherence number
site:arxiv.org quantum coherence number genuine multilevel coherence fidelity projector overlap unbalanced pure state witness
site:arxiv.org measuring energy coherence quantum spectral witness size coherent superposition fidelity cutoff energy width accelerated phase
chordal positive semidefinite matrix sum clique matrices Agler Helton theorem Vandenberghe banded decomposition chordal
site:arxiv.org chordal graphs summation clique PSD decomposition theorem Agler sparse semidefinite optimization
site:arxiv.org quantum density matrix chordal sparsity coherence number energy constrained bandwidth convex roof decomposition
site:arxiv.org "modes of asymmetry" quantum state coherence energy levels Marvian Spekkens measurement
site:arxiv.org macroscopic coherence "modes" maximum energy gap quantum Fisher mode weights energy coherence bandwidth size witness
site:arxiv.org measuring macroscopic coherence energy superposition number maximum size off diagonal density matrix conservation reference frame measurement
lower bound single density matrix element fidelity to pure state measured observable witnesses off diagonal semidefinite convex conjugate multilevel coherence nonzero single off-diagonal 3
site:arxiv.org "off-diagonal" coherence given fidelity lower bounds single matrix element experimental witness superpositions 3 qubits
site:arxiv.org coherence from witness expectation values Legendre transform trace norm modes Marvian Spekkens quantitative witness
site:arxiv.org energy coherence certified gap witness coherence order quantum metrology multiple quantum coherence Fourier measurement highest order normalized
site:arxiv.org "Agler" "Theorem 2" chordal PSD matrix decomposition clique sparse zero entries semidefinite
Agler Helton McCullough Rodman positive semidefinite matrices given sparsity pattern chordal theorem 1988 doi decomposition
site:arxiv.org "Agler's Theorem" clique sum decomposable chordal semidefinite
"energy coherence" "covariant" quantum channel trace norm modes symmetry contraction Marvian decomposition operations
~~~
