# 53N · Can a near-minimum predict a detector reading?

30 December 2026 UTC · [Source b57af74](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b57af749a6f76aed476a959fa9db1fb934057767) · [Plan](../RESEARCH_PLAN.md)

## Question frozen before the new estimates

Use the unit, pinned column of [53M](onehump-proof.md), $p=B=1/2$. A detector accepts the second path with arbitrary fixed time efficiency $0\le g\le1$. It reports the **unconditional** fraction $S=\int gq\,dm$ of the whole incident pulse. Bound the difference from the 53M trial for an unknown minimizing control and for excess cost $\epsilon$. Target a rigorous error below .015 in $S$ for the exact minimizer. Try a gate requiring no sharp edges, $g=(1-\cos\theta)/2$, with an enclosed numerical prediction. Retain a looser bound if this fails.

## Closest results

* The convexity sources in [53M](onehump-protocol.md) and [Frank and Seiringer, Prop. 2.3, Eq. 2.5](https://arxiv.org/pdf/0803.0503#page=6), [published](https://www.sciencedirect.com/science/article/pii/S0022123608002140), suggest remainders controlled by a comparison function. Here the actual minimizer is unknown.
* [Hangleiter et al., Lemma 2, Eq. 12](https://arxiv.org/pdf/1602.00703#page=5), [published](https://doi.org/10.1088/2058-9565/2/1/015004) and their reference 18. The energy witness for a gapped ground state is standard. See also the [2026 preprint on effective witnesses](https://arxiv.org/abs/2603.04499). Here the two auxiliary operators are unbounded, the two path norms share one budget, and even the lowest eigenvalues are unknown. The operators describe histories, with no claim of being physical Hamiltonians.
* [Fuchs and van de Graaf, Prop. 5, Eq. 43 and Eqs. 53 onward](https://arxiv.org/pdf/quant-ph/9712042#page=18), [published](https://doi.org/10.1109/18.761271), bound total variation by overlap for normalized distributions. Use a direct integral version. See [53M's spectral reference](https://arxiv.org/pdf/2607.04247#page=12), Theorem 4.9, for a different error model. Search was selective and does not establish priority. The narrow task here is propagating the particular certified brackets to detector gates.

## Comparisons and failures

Use the same ideal instantaneous, lossless switch with continuous uniform intensity or a single photon with uniform arrival density. Both standard calculations give $S$. No measured deviation is expected from a programmed switch. Test a stationary constant splitter and a slower nonoptimal profile with the same total against the shape prediction. Compare gate integrals by Fourier sums and direct propagation after grid refinement, tolerance $10^{-9}$ for smooth cases. Use signed slack checks for the speed, pin and total. Check a second gate near an endpoint. Require a proof covering **all** efficiencies in the stated range. Exclude postselection. Include a prospective noise and sample-size calculation. No fitted data.

## Queries

~~~text
1 quantitative hidden convexity strong convexity Fisher information densities Hellinger interpolation Poincare deficit Bhattacharyya eigenvalue stability fractional Sobolev Dirichlet form
2 site:arxiv.org quantitative convexity Fisher information along linear interpolation stability deficit square roots total variation spectral gap geometry
3 site:arxiv.org quantitative Picone inequality fractional laplacian stability nonlocal first eigenvalue hidden convexity Bianchi Egnell
4 site:arxiv.org uniform convexity Fisher information density quantum kinetic functional Levy Lieb Hoffmann Ostenhof inequality lower bound quantitative
5 site:arxiv.org Donsker Varadhan rates empirical measure strong convexity Hellinger minimum kernel Doeblin reversible Markov chains Bhattacharyya
6 site:arxiv.org quantitative magnetic domain wall stability Neel wall fractional laplacian hidden convexity L2 monotonicity
7 site:arxiv.org bound errors optimal control trajectory convexity probabilities fractional derivative pure state rotation Fisher information pointwise sensor near optimality
8 site:arxiv.org Dirichlet form square root Hellinger quantum spectral gap ground state representation Chernoff Markov chain variance convexity 2026
9 site:arxiv.org 'hidden convexity' nonlocal Picone inequality quantitative remainder spectral gap Brasco Franzina stability interpolation 2026
10 site:arxiv.org quantitative Cauchy Schwarz deficit determinant Gram Lagrange identity Jensen convexity Hellinger distance joint
11 site:arxiv.org nonlocal ground state representation remainder Hardy Frank Lieb Seiringer sharp p=2 quadratic form
12 site:arxiv.org gap spectral eigenvalue operator projector Temple eigenfunction a posteriori bounds eigenvector generalized Kato Davis Kahan positive definite
13 site:arxiv.org 2026 certification lower bounds Fourier Galerkin guaranteed eigenvectors periodic Schrödinger planewaves L2 gap a posteriori estimators
14 site:arxiv.org quantum gap fidelity certify ground energy orthogonal projection state energy excess certification Cramer witnesses
15 site:arxiv.org fidelity distinguishability Fuchs van de Graaf trace distance classical variation statistical distance pure states Nielsen theorem inequality
16 Frank Seiringer non-linear ground state representations sharp Hardy inequalities DOI JFA 2008
17 site:arxiv.org self testing certification ground state Hamiltonian Hangleiter fidelity bound 2026 spectral gap fidelity distance
18 site:arxiv.org time resolved gates beam splitter surface optimal control H1/2 energy intensity rigidity transfer switching optical path cost
19 "Cryptographic distinguishability measures" Fuchs van de graaf inequality Eq 44 theorem 1 DOI Bhattacharyya coefficient
20 site:arxiv.org sharp bounds total variation distance Hellinger distance Fuchs van de Graaf classical theorem 1 Sason
21 site:arxiv.org quantum tomography Cramer Plenio spectral gap fidelity lower bound equation 2010
~~~
