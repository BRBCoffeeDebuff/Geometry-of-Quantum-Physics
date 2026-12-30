# 46B · Can two identical copies expose a false return?

30 December 2026 UTC · [Source 36768d4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/36768d46f2763298fd0c20a68add84a2dd6aaf98) · [Plan](../RESEARCH_PLAN.md)

## Scope and nearest work

[46A](keepwave-proof.md) used a positive operator to describe the surviving branch. Remove that premise. Keep one normalized branch vector of norm at most one in the real return geometry, nonnegative coherent tests, zero vacuum match and the putative saturated return. Seek a concrete counterexample at one input and a sufficient family of optical consistency requirements. A counterexample at one input need not define a reciprocal device on all inputs.

* [Van Herstraeten and Chabaud, preprint, Eq. (7), Theorems 3 and 4](https://arxiv.org/pdf/2609.29388#page=3) use displaced Fock minors to characterize physical single-mode scans. [36L](screen-protocol.md) and [36M](silent-protocol.md) already treat reconstruction from optical tests, with stronger circuit and marginal requirements. [37P §2](quarter-proof.md) uses the Hilbert geometry of wave probabilities. [46A](keepwave-protocol.md) covers projection and verification.
* [Sun et al., Phys. Rev. A 73, 023808, §II Eqs. (4)–(7)](https://arxiv.org/pdf/quant-ph/0511189#page=2) ([DOI](https://doi.org/10.1103/PhysRevA.73.023808)) factor the difference of two powers to project onto the NOON state. See also [four-photon implementation](https://doi.org/10.1103/PhysRevA.74.033812). The optical factorization is established. [Pregnell, thesis](https://arxiv.org/abs/quant-ph/0508088) covers general retrodictive projection synthesis. [Hendrych et al., Eq. (1)](https://doi.org/10.1016/S0375-9601%2803%2900262-7) give a two-copy overlap measurement using the antisymmetric outcome. [Moura Alves and Jaksch](https://doi.org/10.1103/PhysRevLett.93.110501) use copies and beam splitters for purity. [36K](parity-protocol.md) covers difference parity in detail.
* Searched physicality of Husimi data, purity, two-copy and optical determinant tests, later work and citations. Some articles available only through abstracts or indexed excerpts. No priority claim for the antisymmetric determinant, the optical projection, or the fact that a positive function is insufficient. Ask if **only the vacuum row** is needed here without any positivity assumption on the remaining infinite matrix.

## Tests fixed before simulation

1. Try a three-level Hermitian table with diagonals $0,2/3,1/3$ and real vacuum-to-two entry $\sqrt{2}/3$. Compare every coherent reading analytically, its norm and the saturated self return at a nonzero strength. Include the opposite phase, a true occupied wave and an incoherent control. Require two-copy probabilities for the antisymmetric superpositions of zero and $n$. Measure and derive the event rate including the optical success factor. Check impact of partial tests, finite order, residual blank or correlated copies.
2. Compare the root identity with explicit propagation of number inputs, distinguish threshold from exact one-per-port detection. Integrate the false scan independently. Require $10^{-9}$ accuracy on resolved identities. Include odd and even orders, held-out strengths and phase mismatch. Do not use a negative chance in any statistical power calculation.
3. Give an experimental contrast using physical inputs only. Preserve both flags, all misses and the unconditional rates. Compare one coherent superposition of zero and two against an incoherent control, using two independent copies, with dynamic range, losses and a single prospectively chosen decision. The hypothetical false table is a consistency check only.

## Queries

~~~text
1 site:arxiv.org "Husimi" non-positive density operator positive Q function photon addition differential tests Van Herstraeten Chabaud physical Husimi function
2 site:arxiv.org optical tomograms positive normalized function not quantum state purity unit nonpositive Hermitian Fock states positive coherent expectation
3 site:arxiv.org positive Q function Hermitian nonpositive witnesses unit purity physicality oscillator example Hilbert-Schmidt norm
4 site:arxiv.org Husimi Q function projections coherent state positivity generalized probabilistic theory Schroedinger equation mixture non quantum Hermitian operators
5 site:arxiv.org coherent state positivity nonpositive operator density witness photon detector test positivity optical finite Fock truncation pure
6 site:arxiv.org optical superposition Fock states vacuum two photons projection using coherent states beam splitter photon counting projection synthesis projection measurement displaced coincidences Pegg Barnett
7 site:arxiv.org nonclassical states phase space optical tomography Q function dark at origin positive derivative conditions physicality photon number nonnegative
8 site:arxiv.org Husimi Q zeros lower bound multiplicity vacuum coherence displaced detector positivity measurements conditional phase
9 site:arxiv.org unknown measurement state tomography positive trace Hermitian unit purity quadratic sufficient cubic moments counterexample negative eigenvalues pure states
10 site:arxiv.org quantum generalized probabilistic theory Hilbert Schmidt hermitian projection fake positive pure state projectors impossibility approximate quantum
11 site:arxiv.org projection synthesis reference states measuring phase vacuum two photon projection overlap using multiple optical couplers retrodictive state engineering coherent states Pegg Pregnell
12 site:arxiv.org coherent state auxiliary reference beam joint probabilities two output click coincidence projection displaced vacuum two photons balanced beam splitter quantum overlap measurement
13 site:arxiv.org quantum states distribution positivity trace purity Man ko necessary not sufficient Hermitian state operators normalized phase space functions counterexample pure
14 site:arxiv.org positive probability representation optical nonphysical Wigner distributions trace square one negative eigenvalues physicality quantum Bochner theorem examples
15 site:arxiv.org phase-space representations nonlinear quantum mechanics unit trace purity negative operators positive Q distribution quantum state positivity conditions explicit example
16 site:arxiv.org differential hierarchy Husimi representation citations pure states tests physicality Van Herstraeten 2026
17 site:arxiv.org interference between one photon and coherent states displaced detector coincidence projection two photon state vacuum cancellation weak homodyne detection
18 site:arxiv.org rank one density operator Husimi function log Laplacian holomorphic pure states Husimi curvature discriminant Van Herstraeten Chabaud log harmonic
19 site:arxiv.org pure states zeros analytic Bargmann Husimi function mixed state subharmonic logarithm Laplace operator pure iff log conditional purity Wehrl
20 site:arxiv.org characterization positive operator Fock space via single noiseless attenuation purity tests one-mode differential determinant Husimi function pure
21 site:arxiv.org pure state phase space Husimi function Laplacian logarithm constant Hudson theorem zeros analytic entire phase reconstruction
22 site:arxiv.org quantum state purity condition differential hierarchy Husimi determinant top left second order mixed pure state characterization
23 site:arxiv.org non-Gaussianity pure states Fock Bargmann stellar hierarchy exactly matching Q function pure functions amplitude entire holomorphic
24 site:arxiv.org purity characterization pure states via coherent projection no photon detection attenuation conditional purity twin copies interferometry overlap
25 site:arxiv.org NOON state projection root of unity optical projection Sun Ou Guo interferometer multiport n-fold coincidence visibility de Broglie wavelength
26 site:arxiv.org two copies density operator NOON projection probability minors off diagonal Fock vacuum test positivity optical antisymmetric state measurement quantum density matrix determinant
27 site:arxiv.org quantum state purity measurement two copies beam splitter negativity Fock basis determinant many body observables coherent optical moments minors
28 site:arxiv.org two copies Fock basis NOON test antisymmetric projection overlap nonclassicality vacuum density matrix off diagonal matrix element purity witness photon number phase
29 site:arxiv.org two copies determinant positivity density matrices nonphysical states negative expectation values Fock swap test identical two copies bosons optics purity overlap measurement
30 site:arxiv.org NOON projection roots unity discrete optical interference number-resolved matrix element extraction single mode tomography vacuum reference density matrix
31 site:arxiv.org two copies quantum states vacuum coherences optical NOON state projection probability Cauchy Schwarz offdiagonal element
32 site:arxiv.org NOON state projection measurement efficiency multiport linear optics coincidence optimal retrodictive N photon projection 2025
33 site:arxiv.org optical measurement principal minors density operator two identical states beam splitter projection antisymmetric determinant partial transpose moment hierarchy 2025
34 site:arxiv.org displaced two-copy beam splitter one photon vacuum Husimi minor determinant pure state criterion overlap antisymmetric projection measured optical quantum states 2026 Van Herstraeten
35 site:arxiv.org purity certification two copies balanced beam splitter probability odd displaced parity test determinant Husimi second derivative optical phase space nonpositive states
36 site:arxiv.org quantum state purity two copies balanced beamsplitter odd parity general states identity Wigner Husimi 2025 mixedness determination SWAP
37 site:arxiv.org operational measurement determinant two by two minors density operator two copies displacement beam splitter Fock subspace purity Husimi
38 site:arxiv.org "Husimi" purity photon beam splitter antisymmetric component output two independent copies pure state quantum optics displaced vacuum rank determinants
39 site:arxiv.org 2609.29388 "beam splitter" purity test determinant rank displaced Fock minors optical interpretation two copies probability
40 site:arxiv.org universal observable detecting purity from two identical copies bosonic state antisymmetry coherent state pairs 2026 balanced beam splitter optical purity witness
~~~
