# 41K · Can exact preparation choose the shape of a traveling wave?

29 December 2026 UTC · [Source 428aa28](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/428aa280a2dfb2439d0c0d6ece0d19afbcdb9b01) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Allow any implementable number-preserving one-body transformation of the filled reference, dropping all time locality and all restrictions on how many orbitals can change. Require the **entire** output to be one neutral diagonal density wave. On the line which normalized waveforms are possible? Is the largest one-pair projection also the best unrestricted Slater fidelity? This comparison concerns free fermions, with no claim that an arbitrary boson source must be a Slater state.

* [Pocovnicu, Kronecker theorem 2.1](https://arxiv.org/pdf/1001.4037#page=6) relates finite rank on the line to rational Hardy symbols. [Yafaev, §2 and the Laguerre transform](https://arxiv.org/pdf/1607.04988#page=4) connects continuous and discrete Hankel forms. Exponential kernels at rank one and the transformation by Laguerre functions are established. [41B §2](wavecount-proof.md) gives the current kernel and [41J](linewait-proof.md) the matched shape. Test the converse without assuming the Lorentzian form.
* [Zhang and Mauser, Physical Review A 94, 032513 (2016), Eqs. (55), (59)–(63)](https://arxiv.org/pdf/1510.05634#page=7) already give the three-term optimal Slater fidelity $4/9$ for an equal single-excitation configuration. See [three fermions in six orbitals, §V](https://arxiv.org/abs/1602.00578) for related configuration-interaction results. [Wei and Goldbart, symmetric states in §II](https://arxiv.org/pdf/quant-ph/0307219#page=3) and [the weighted W state problem, Theorems 1–3](https://arxiv.org/pdf/1002.3049) treat optimization over product vectors. Establish the reduction to these known problems before applying them. The three-term value and product optimization are controls.
* [40Z](quiet-proof.md) covers occupied-empty rotations. Searches included exact boson–fermion correspondence, decomposable wedges, linear tau functions, electron-hole and single-plasmon states, Hankel rank, optimized Slater determinants, geometric entanglement and follow-up work. Access to public manuscripts, abstracts, indexed excerpts and some publications. No priority claim.

## Fixed comparison

1. Start from a general normalized one-wave amplitude and require exact, unconditional preparation. Compare an arbitrary orbital swap, general Slater preparations, the finite-span network and direct preparation of a boson. Clarify which premises select the exponential, whether its width is predicted, and the consequences of several physical streams. Give the shortest conventional proof.
2. Use single-stream Laguerre modes of orders 1 through 6 with width one. Test equal singular weights by quadrature and an independent polynomial identity. Include a time translation, an unequal two-component superposition, a two-channel target and one larger order. Compare single-pair fidelity with general Slater fidelity by explicit antisymmetric minors and numerical optimization. Refine quadrature and optimization independently. Tolerance $10^{-8}$ or retain and explain the failure.
3. Primary illustrative comparison for the third shape. Use the exact global projection as in 41J. Compare one replacement and the known best multi-rotation preparation at independent bias .01 per rate, midpoint cut, independent trials and one-sided size and miss at most .01. Do not infer preparation fidelity from a marginal click. Other settings are checks.

## Queries

~~~text
1 optimal Slater approximation fermions CI singles CIS wavefunction maximum overlap Slater determinant W states Zhang Mauser rank geometric entanglement
2 single boson Fock state decomposable wedge boson fermion correspondence KP tau functions linear in times Schur function rank one Hankel coherent states infinite wedge
3 chiral fermion bosonization single plasmon state Slater determinant leviton electron hole single boson spectrum exponential pulse exact single Fock quantum Hall edge overlap
4 rank one integral Hankel operator on half line exponential finite rank theorem Kronecker kernel L2 positive half line rank
5 linear tau function KP hierarchy polynomial degree one linear times soliton boson fermion correspondence decomposable semi-infinite wedge p_k power sums
6 fermionic Gaussian states maximal fidelity first excited wave function single excitation configuration interaction CIS optimal determinant doubles geometric measure generalized W states overlap unrestricted Slater orbitals
7 best Slater determinant approximation configuration interaction singles W state quantum chemistry optimal product overlap fermion exterior power comass Borland Dennis wavefunctions
8 "optimal Slater" Zhang Mauser W state geometric measure fermions wavefunction arxiv single occupancy
8 single excitation best Slater overlap fermions qubits W Zhang Kollar arxiv
9 geometric entanglement W state g product maximal squared overlap n qubit Dicke Wei Goldbart theorem 2003 displaced weighted W maximum squared overlap asymmetric
10 Laguerre functions basis integral Hankel operator half line Laguerre polynomials unitary equivalent matrix Fourier addition convolution kernel Hankel
11 single Slater determinant approximation optimal arxiv 1510.05634 wavefunction fermionic correlation W state Slater fidelity
12 "optimal Slater" "W" n qubit maximal overlap fermion W state (1-1/n) fermionic overlap theorem
12 weighted W states maximal overlap product nearest product states entanglement geometric measure formula Tamaryan
13 "Dicke" "Wei" entanglement geometric measure W state n qubits n-1/n Eq maximal overlap symmetric state
14 Laguerre bases unitary equivalence integral Hankel operator Yafaev generalized Laguerre polynomial Hankel matrices integral Hankel operators
~~~
