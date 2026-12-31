# 65S · Can the measured energy histogram replace a hidden width assumption?

31 December 2026 UTC · [Source aa8f88c9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa8f88c9a271fe111affbd46753fde0ed0af62ed) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior results

[65R](paidcopies.md) measures one sum $g$ of adjacent, oppositely shifted coherences by an interference recovery. Replace its supply width by a calibrated probability table with an overflow bin. First use the supply histogram alone, then the joint ladder and reference histogram. Try to separate a state with positive partial transpose using only this table and the **same unweighted sum**, including its phase. Sharpen the result only if these limited data suffice.

* [Quesada and Sanpera, Eq. (9), Eqs. (12),(19) and (38)–(47)](https://arxiv.org/pdf/1305.2604#page=5), [J. Phys. B](https://doi.org/10.1088/0953-4075/46/22/224002), give exactly this stationary qubit and ladder family after reindexing the levels. They already prove the existence of positive-partial-transpose entanglement at four levels by the range criterion. They provide the two and three level cases in Appendix B. Take that obstruction and these state shapes as prior work. Ask for a quantitative witness without resolving the individual coherences, with a bound for unobserved levels.
* [Hillery and Zubairy, Eq. (3)](https://arxiv.org/pdf/quant-ph/0507168#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.96.050503), use separability to bound two-mode correlations. Here the ladder shift is unweighted and read indirectly by the two-bit interaction. The single contiguous support bound is [prior](paidcopies-protocol.md). Searched later work on the excitation constraint, linear witnesses for bound entanglement, matrix polynomials, separability and restricted data. Texts and indexes available here are incomplete. No priority claim.

## Test plan before solving

Begin with a joint energy table with four rows and two columns proportional to $(1,4),(1,4),(4,1),(4,1)$. Maximize each real positive adjacent shift subject to positivity and positivity after transposing the reference. Compare three levels and an uncorrelated preparation. Try a witness with diagonal entries and one common coefficient on the off-diagonals. If the first example is too weak, explore symmetric profiles and retain the first one. Check product positivity over a continuum with exact arithmetic, against a separate numerical search and explicit separable mixtures. Verify the prepared mixed state, partial transpose, measured response and sensitivity to missing probability. No fitting to experimental outcomes.

Use the zero-phase writer, with the conserving middle block rotation of 65R changed to a quarter turn to read the real part of $g$. Calibrate the diagonal by independent joint energy measurements. For a first test retain the two-level paired input, allow arbitrary upper levels, and compare to a separable model using the **measured** joint histogram. Take 200,000 independent triggers per family and seed 65019. Use a conservative lower confidence bound for the observed shift and upper bound from the diagonal, .01 sampling and .003 adverse bias per binary score or energy category, including misses and overflow. For any four-level witness give the required precision separately, even if impractical.

## Search log

~~~text
site:arxiv.org Jaynes Cummings states PPT bound entanglement photon number qubit qudit adjacent coherence separability positive partial transpose Kraus Cirac
site:arxiv.org PPT entangled "Jaynes-Cummings" states qubit qudit invariant excitation number entanglement witness population 2x4
site:arxiv.org separability qubit harmonic oscillator total excitation invariant PPT necessary sufficient same diagonal adjacent off-diagonal coherence quantum optics
site:arxiv.org stationary quantum states "Jaynes-Cummings" separable necessary condition spin boson Jaynes Cummings negative partial transpose bound entanglement matrix Correlations
site:arxiv.org mean phase reference coherence witness energy level populations ladder entanglement 2xn partial transpose geometric mean spin one half local superselection
site:arxiv.org nondecomposable entanglement witness diagonal entries sum coherences chessboard circulant atomic maps 2x4 qubit qudit
"Bound entanglement in the Jaynes-Cummings model" "witness" 2025 2026 detectable PPT separable diagonal symmetry extension
site:arxiv.org "Jaynes-Cummings" "bound entanglement" Kraus separable convex cone entanglement verification 2 x N years 2015 2026
site:arxiv.org "Jaynes-Cummings" PPT entangled 2xN invariant class shifted diagonals QIT Qubit oscillator partial transposition
site:arxiv.org PPT entangled "diagonal" circulant 2x4 witness nondecomposable partial Hermitian Toeplitz separable moment problem quantum
site:arxiv.org tridiagonal biquadratic positive semidefinite matrix polynomial one variable separability witness 2 x N nearest neighbor energy invariant block positive
site:arxiv.org Gaussian phase average qubit oscillator entanglement moment problem photon-number invariant states PPT entanglement certificate
site:arxiv.org "Quesada" "Sanpera" "Jaynes" entangled "witness" 2x4 total excitation number symmetry PPT separable ladder
"Bound entanglement in the Jaynes-Cummings model" citations numerical bound entangled state analytic entanglement witness
site:arxiv.org PPT entangled rank 5 2x4 diagonal orthogonal product-state witness nearest neighbor indecomposable tridiagonal symmetric
site:arxiv.org witnesses detect bound entangled Jaynes Cummings qubit qudit linear inequality qubit polynomial positivity entanglement structure nondecomposable 2025 2026
site:arxiv.org detecting bound entanglement "2 ⊗ 4" diagonal off diagonal limited measurement witnesses positivity tridiagonal qubit-qudit
site:arxiv.org Krawtchouk two mode quantum optics entanglement detection local superselection positive partial transpose Hillery Zubairy separable coherence witness
~~~
