# 50N · Can individually chosen output states recover a channel bound?

30 December 2026 UTC · [Source ea083d3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ea083d393dcc41992b6a3e00c02afbb6a58e7e47) · [Plan](../RESEARCH_PLAN.md)

## Frozen model

Use [50L's geometric probabilities](zeropair-proof.md), affine in the input and separately affine in each signed question, for three readers. Add one premise. At each known phase allow **some** density matrix for the three qubits with trusted real-plane measurements. Do not require the choices of matrix to satisfy the input mixture relations on unobserved axes. Compare the achievable scores of phase transmission and pair agreement with one physical quantum channel.

## Literature and remaining step

[Heinosaari et al., Theorem 4](https://arxiv.org/pdf/1205.0641#page=10) ([published](https://doi.org/10.1063/1.4755845)) cover extension of completely positive maps from subspaces, which requires checking complete positivity and does not directly give trace preservation here. [Calderón, Theorem 2 quoted here](https://arxiv.org/pdf/0903.3042#page=9) ([published](https://doi.org/10.1088/1751-8113/42/32/325302)) already supplies a sum of bilinear squares for a real two-dimensional factor. [Matrix Fejér–Riesz, Theorem 2.1](https://arxiv.org/pdf/0903.3639#page=4) is a related phase factorization. Earlier [scalar factors](fastring-proof.md) and [two-reader completions](statecut-proof.md) are prior steps. What needs proof here is the existence of an **affine real completion** of the measured orbit when each output matrix could have unrelated invisible components. Indexed citation coverage limited.

## Tests

First average over simultaneous rotations and keep track of which observables survive. Test whether five equally spaced valid output states suffice for the two scores and for a covariant table. Check the visible and invisible Fourier components separately. If feasible, reduce to a bilinear factorization. Challenge extension to an unaveraged table and to four readers. Test hidden coefficients, generic quantum matrices and an aliased smaller rotation grid with tolerance $10^{-9}$. Do not promote equality of averaged score sets to equality of all processes.

## Queries

~~~text
1 completion of planar equatorial spin correlations into three-qubit state permutation symmetric moment matrix mixed measurements witness missing Pauli operators trigonometric polynomials
2 site:arxiv.org trigonometric degree one full positive density operator phase covariant channel completion quantum information equatorial state broadcasting Fejer Riesz quantum channel extension
3 site:arxiv.org three real qubits symmetric PPT sum of squares nonnegative trilinear functionals ternary polynomials qubits extremal witnesses product tests planar coordinates
4 site:arxiv.org state tomography unmeasured observables positivity extension real Pauli strings quantum marginal completion three-qubit states permutational symmetry 2026
5 site:arxiv.org optimal phase covariant quantum cloning map images conditionally quantum steering positive assignments existence channel single qubit trigonometric matrices disk
6 site:arxiv.org channel compatibility positive map extension equatorial qubit statistical morphism real symmetric matrices two observables operator system disk complete positivity Alberti Uhlmann theorem
7 site:arxiv.org quantum channel extension real qubits equatorial disk rebit decomposable positive map trace preserving Størmer transposition projection matrix Fejer Riesz 2026
8 site:arxiv.org quantum channel interpolation planar qubit operator system trigonometric moment problem Fejer Riesz positivity qubit 2-dimensional inputs Arveson positive trace preserving busch
9 site:arxiv.org operator Fejer Riesz theorem matrix positive trigonometric polynomials simultaneous dilation disk spectrahedron numerical radius real symmetric matrices
~~~
