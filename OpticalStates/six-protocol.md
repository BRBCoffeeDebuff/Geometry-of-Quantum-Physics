# 41M · Can six orbitals test the source without checking the rest?

29 December 2026 UTC · [Source 3e32b75](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3e32b75f792d86cb5ccff063437b7fb181c84fb8) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Use the third wave of [41K](whichwave-proof.md) as the target. Measure six chosen orthogonal fermion orbitals, three initially occupied and three initially empty, with every other orbital unobserved. The source is a number-preserving free preparation, possibly a classical mixture with auxiliary orbitals traced out. Seek a discrimination test with one-body rotations and occupation readout only. Retain every trial.

* [Peschel, Eqs. (8)–(12)](https://arxiv.org/pdf/cond-mat/0212631#page=2) gives the correlation matrix description of a free subsystem. Its occupation basis resolves a mixture of determinants. [Zhang and Mauser, Eqs. (55)–(63)](https://arxiv.org/pdf/1510.05634#page=7) give the global three-term overlap limit of $4/9$. Together these already imply the same upper bound on the **local** target projection. The reduction removes the need to inspect every spectator when testing free preparation.
* [Spengler et al., PRA 86, 022311, Eq. (7)](https://arxiv.org/pdf/1202.5058#page=3) bound summed coincidences in $m$ mutually unbiased bases by $1+(m-1)/d$ for separable qudits. [Zhu and Hayashi, Propositions 1 and 2](https://arxiv.org/pdf/1901.09772#page=5) give orthogonal complements of the common target and the optimal verification strategy for a fixed two-qudit register. Their verification operator and the dimension-three bases are prior work. They do not bound a general Slater determinant projected onto just one particle and one vacancy. Such a projection can produce a nonseparable state.
* [Projection in mesoscopic entanglement](https://arxiv.org/abs/cond-mat/0311649) and [entanglement from particle detection, §§II–III](https://arxiv.org/pdf/1608.03456#page=2) make that danger explicit. Compare [pairing witnesses, Definition III.6](https://arxiv.org/pdf/0810.4772#page=6) and [fidelity witnesses for fermionic quantum simulations, Appendix B](https://arxiv.org/pdf/1703.03152#page=8). The present target need not be Gaussian.
* Alternative three-qubit tests include [Dicke verification, nonadaptive protocol on p. 3](https://arxiv.org/pdf/1904.01979#page=3) and [homogeneous verification of the three-qubit W state](https://arxiv.org/pdf/2004.06873#page=9). An embedding that discards zero or two particles in a pair changes the denominator. [Learning the closest Slater determinant, preprint Theorem 5](https://arxiv.org/pdf/2607.20623#page=9) concerns an optimized fidelity in a high-overlap regime. Compare [electric-current tomography](https://doi.org/10.1038/s41467-019-11369-5) for realistic measurement demands.
* Search included local reduced states, Slater witnesses, electron-hole projection, verification with unbiased bases, later work on qudit and fermion tomography, and product measurements on single-excitation codes. Public manuscripts, published articles and excerpts were accessible. No assertion of novelty. The remaining comparison is the unconditional envelope for the larger fermionic source class.

## Fixed comparison

1. Mix the particle and occupied orbital frames identically and register all six occupations. Test a uniform random choice of one through four mutually unbiased frames, with four the primary case. Count a success only on exactly one promotion and a matching vacancy index. Ask whether the usual separable two-qutrit bound survives free preparations with arbitrary extra orbitals. Contrast an incoherent mixture of three promotions, the ideal target, an independently rotated three-pair Slater input, and an incorrect conditional denominator.
2. Compare amplitudes from explicit exterior products with an independent calculation using reduced occupation correlations or direct diagonal-basis projectors. Check complex phases, a wrongly conjugated frame, imperfect occupations, nonzero spectators, arbitrary mixing with hidden orbitals, and displaced frames. Use $10^{-9}$ probability tolerance. Refine sampling separately from the bound. Include seeds. Check the target projection inferred from valid and matched rates.
3. One primary test with four uniformly randomized frames, all triggers. If the sharp free score exists, compare its ceiling against a guaranteed rate of .95 using .02 absolute calibration allowances, one-sided size and miss at most .01, midpoint fraction. State whether the test certifies a global wave, whether frame calibration can be relaxed under the null and what kind of non-free state also passes. Other frame counts and imperfections are sensitivity checks.

## Queries

~~~text
1 reduced density matrix free fermions Slater subsystem Gaussian state natural orbitals mixture Slater determinants Peschel correlation operator entanglement Hamiltonian theorem
2 fermionic entanglement witness generating maximum slater fidelity convex Gaussian state witnesses quantum simulation fermionic linear optics particle conserving state reduction
3 three fermion six orbital measurable witness W state Slater determinant fidelity non-Gaussian witness occupations reduced density matrix witness
4 certifying fidelity fermionic states partial measurement natural orbital tomography Gaussian optimal witnesses Slater non-Gaussian two-body correlator W states
5 finite spectral window normalized postselection charge density chiral single boson mode wave function electron tomography fermion coherence measurements electron hole quantum Hall wavepacket
6 fermionic linear optics witness Slater rank electron tomography product states overlap W state Gaussian extent fermion loss local modes entanglement
7 decomposable witness fermionic Slater determinant maximum overlap pure state fidelity Slater number Schliemann witness mixed three mode entanglement
8 collective measurements fermionic configuration interaction states one excitation Dicke projector Pauli strings postselection finite local basis electron noise W-state fidelity witness measurement settings
9 Gaussian free states projected density matrix witness maximum interaction distance reduced density matrix fermions many-body entanglement purity subregion Slater fidelity
10 verification W states adaptive strategy quantum state verification local measurements pair Pauli X Y Z symmetry Dicke W state projector fidelity
11 fidelity estimation W state local measurements two settings n qubits Dicke verification phase sum pair correlations Pauli W entanglement witness
12 certification noninteracting fermion resource Slater determinant entanglement witness single excitation fermionic W state quantum linear optics conditional measurements product Pauli rotations
13 mutually unbiased bases entanglement witness maximally entangled state qudits coincidences bound 1+(m-1)/d two measurementsSpengler Holevo verification two designs
14 verification maximally entangled states mutually unbiased bases coincident outcomes optimal 2-designs Zhu Hayashi adaptive nonadaptive local
15 fermion Slater entanglement detection mutually unbiased bases exchange correlations coincidence fermions electron-hole pairs witness two bases postselection number sectors quantum Hall
16 electron hole entanglement witness fermionic Slater space certification local transfer vacuum two measurement settings fermionic linear optics occupation number tomography electrons indistinguishable particles
17 Slater determinant maximum fidelity fermions entanglement of particles postselection mode entanglement one per lab reference projected coincidence Bell single particle electron hole entanglement loophole
18 "Entanglement detection via mutually unbiased bases" Spengler 2012 eq upper separable bound arxiv
~~~
