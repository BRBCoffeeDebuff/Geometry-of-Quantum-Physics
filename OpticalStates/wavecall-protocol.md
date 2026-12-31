# 47P · Can continuous readings replace the excitation counter?

30 December 2026 UTC · [Source c0588a4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c0588a4c3acfbecc6334608e9a40b87a12083afd) · [Plan](../RESEARCH_PLAN.md)

## Prior work and question

In [47O](raretag.md) a classical preparation label and a count gave occasional certain signs. Keep the label, remove number measurements, and allow finite adaptive linear optics, Gaussian ancillary modes, finite squeezing, displacement and quadrature measurements. A non-Gaussian conditional state may be present in the thermal ensemble. Check whether a conclusive event of positive probability remains possible. Compare with a quantum partner and then remove exact thermal preparation.

* [Takeoka and Sasaki](https://doi.org/10.1103/PhysRevA.78.022320), [Gaussian discrimination limit](https://doi.org/10.1103/PhysRevA.103.022423) and [Turner et al., Theorem 3](https://arxiv.org/pdf/2603.12182#page=4) (preprint) treat Gaussian measurements and related input restrictions. [Continuously labeled non-Gaussian measurements](https://doi.org/10.22331/q-2026-03-09-2016) caution against identifying continuous outcomes with a Gaussian operation.
* [Tumulka and Zanghì, p. 10, (36)](https://arxiv.org/pdf/math-ph/0509028#page=10), [JMP](https://doi.org/10.1063/1.2109767), examine analyticity of wavefunctions drawn in thermal equilibrium. [Pure-state unambiguous discrimination experiment](https://doi.org/10.1103/PhysRevA.63.040305) and [47O](raretag-protocol.md) cover the established support argument.
* [Amore and Fernández](https://arxiv.org/abs/0908.0006) analyze the harmonic oscillator in a box. [Galapon, Eqs. (16)–(17)](https://arxiv.org/pdf/1505.06908#page=4) treats orthogonal pointers. See [38Q](spacing-protocol.md) and [finite-energy grids](https://arxiv.org/abs/2612.18141), preprints consulted. Bounded supports, analytic continuation, symmetric rearrangement and the confined oscillator are prior techniques.
* The comparison sought is a proof covering arbitrary thermal ensemble decompositions and adaptive wave readings, paired with a sharp energy requirement after removing that premise. Indexed papers and excerpts, no priority claim.

## Checks set in advance

Test a single oscillator under opposite translations along position. Compare an ideal number tag with a retained partner, continuous adaptive readings and an unrestricted final test. Test whether finite mean preparation energy alone rules out exact decisions. If deterministic perfect translation readout is possible, optimize seed excitation at separation $d$, then include the displacement energy and vary $d$. Use independent differential-equation and basis or grid calculations. Target agreement $10^{-6}$, retain convergence. Test an exact compact packet at $d=2$ with independent detector noise of standard deviation .2 in vacuum conventions, .002 absolute readout bias, .01 errors, and compare to the cheapest Gaussian seed at the same excitation budget and separation. The primary comparison uses one fixed position readout. Separate zero error on some trials from error-free answers on all trials.

## Queries

~~~text
1 unambiguous discrimination Gaussian operations continuous variable homodyne thermal state classical label pure state wavefunctions real analytic support quadratures Gaussian measurement no-go
2 site:arxiv.org homodyne detection Gaussian measurement unambiguous state discrimination arbitrary coherent states Gaussian no-go adaptive Gaussian receivers optical
3 site:arxiv.org Gaussian operations measurement limit discriminating arbitrary non-Gaussian states homodyne Wigner distinguishability unambiguous coherent states postselection
4 site:arxiv.org analytic vector oscillator Hermite expansion exponential coefficients real analytic phase space Gelfand Shilov Hermite functions analytic entire heat kernel position distribution
5 site:arxiv.org pure Gaussian thermal decomposition ensemble wave functions support compact Gaussian tails Paley Wiener joint quadrature uncertainty theorem Bargmann function zeros probability density
6 site:arxiv.org unambiguous discrimination bipartite pure states LOCC sequential homodyne steering optimal probability assisted coherent thermal states environment measured qubit nulling
7 site:arxiv.org smoothness wave functions thermal equilibrium Tumulka analytic density matrix measurement quadrature almost surely exponential tails
8 site:arxiv.org Gaussian protocols preserve analyticity homodyne measurement nonGaussian states stellar representation time evolution analytic generalized Bargmann zeros quadrature
9 site:arxiv.org optimal unambiguous discrimination two pure states bipartite sequential LOCC projective Alice Bob Jaeger Shimony Ivanovic peres dieks
10 site:arxiv.org homodyne discrimination displaced thermal state entangled probe two mode squeezed local heterodyne idler discrimination entangling receivers LOCC
11 site:arxiv.org adaptive Gaussian operations no go non Gaussian ancilla homodyne receiver unambiguous discrimination squeezed coherent postselection inconclusive
12 site:arxiv.org perfect discrimination homodyne displacement bosonic finite energy compact support quadrature signal orthogonal squeezed state minimum energy zero error Dirichlet bounds
13 site:arxiv.org optimal finite energy zero error optical communication homodyne BPSK arbitrary non-Gaussian signals compact position support half oscillator minimum energy bit
14 site:arxiv.org displacement sensing perfect distinguishability orthogonal displacement energy non Gaussian states homodyne position disjoint support minimum energy
15 site:arxiv.org harmonic oscillator confined box variational ground state interval Dirichlet symmetric rearrangement first eigenvalue translating domain
16 site:arxiv.org unambiguous coherent state discrimination homodyne zero error position wavefunction compact support momentum tail analytic Paley Wiener no go
17 site:arxiv.org zero-error communication homodyne quantum channel capacity cost energy position measurement non gaussian states half harmonic oscillator
~~~
