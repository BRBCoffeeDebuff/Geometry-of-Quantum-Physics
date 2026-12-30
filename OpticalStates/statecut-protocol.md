# 50M · Does one input already reveal missing geometry?

30 December 2026 UTC · [Source 6580794](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6580794982d973851029d4261c31f7bf39287909) · [Plan](../RESEARCH_PLAN.md)

## Compare completions without asking for a channel

Take the [50L right-angle table and optimizer](zeropair-proof.md). For one known input ask whether the output signs fit **any** density matrix of three qubits with trusted Pauli axes. Contrast the analogous two-reader problem at fixed phase, including conditioned two-reader distributions. An arbitrary completion may be selected independently for each input. A failed single-state completion is stronger than failure of one common channel. If the table passes, test affine completions instead.

## Prior work

[Calderón, stated as Theorem 2 in Skowronek and Życzkowski](https://arxiv.org/pdf/0903.3042#page=9) ([published](https://doi.org/10.1088/1751-8113/42/32/325302)) gives sum of squares for a nonnegative real biquadratic form with a two-dimensional factor. This already solves the planar two-reader completion problem after using real half-angle vectors. [Acín et al., Theorem 2 and Eqs. 9–10](https://arxiv.org/pdf/0911.3606#page=3) ([published](https://doi.org/10.1103/PhysRevLett.104.140404)) give a tripartite obstruction by an unextendible product basis. [Dritschel and Rovnyak, Theorem 2.1](https://arxiv.org/pdf/0903.3639#page=4) ([accepted manuscript](https://arxiv.org/abs/0903.3639)) factor positive matrix-valued trigonometric polynomials. This is relevant to the stronger question of one affine family. The specific binary phase table, few-setting witnesses and calibration remain to check. Search coverage is limited.

## Freeze

Use the known horizontal input. Map its measured axes to real $Z$ and $X$. Test the three-reader diagonal and the mixed coherences with two $X$ questions. Permit unobserved matrix entries consistent with positivity. Seek a linear witness evaluable without trusting the output symmetry. Verify by an independent full matrix spectrum and by direct probabilities, tolerance $10^{-9}$. Include a quantum control and remove one condition at a time. If separation is found, give a predeclared single-score trial and report its precision requirement separately from the mathematical result.

## Queries

~~~text
1 quantum correlations multipartite gleason local positivity closed under grouping parties all bipartitions positive product tests entanglement witness generalized probabilistic theory beyond quantum
2 site:arxiv.org multipartite Gleason correlations positive on all bipartitions POPT locally quantum stronger grouped parties post-quantum block positive operator non-signalling 2026
3 site:arxiv.org beyond quantum state block positive network composability grouping parties quantum GPT k positivity quantum tests Pauli witnesses no-signalling 2026
4 site:arxiv.org biseparable witness implementation multipartite genuine entanglement effect bipartition entangled measurements spin 1/2 transfer swap test trusted observables partial transpose block positive
5 site:arxiv.org real multipartite qubit states tomographic completion x y planar Pauli positive semidefinite marginal separability semidefinite programming
6 site:arxiv.org matrix Fejer Riesz positive operator trigonometric polynomial degree one Ando numerical radius quantum channel pure equatorial inputs
7 site:arxiv.org real two qubit states projections polynomial nonnegative biquadratic forms sum squares Terpstra Calderon two positive maps 2 by 2 Størmer quantum information
8 site:arxiv.org locally quantum states extension nonsignaling real quantum theory three qubit block positive product states completion feasibility three party qubit marginals witnesses projection
9 site:arxiv.org Fejer-Riesz theorem operator valued Dritschel Rovnyak operator trigonometric polynomial Theorem 2.1
10 site:arxiv.org three qubit X Y real nonnegative tensor biquadratic separable three qubits sum of squares locally symmetric PPT completions Calderon positive map
11 site:arxiv.org three qubit unextendible product basis real product vectors bound entanglement positive partial transpose rank 4 three two dimensional locally real observables Shifts
~~~
