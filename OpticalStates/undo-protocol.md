# 39X · How often can the two components leave an almost empty line?

29 December 2026 UTC · [Source c079238](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c079238f2b60811048b65f82a65ef4ae1d955ff5) · [Exact obstruction](twoaxis-proof.md)

## Originality screen

The target is a **single** photon $X_e\Omega$ with access limited to the pair $X_e,Y_h$ of 39W. Maximize the probability of a signal subject to a minimum conditional probability of vacuum in the whole field. Look for the leading rate as the tolerated error tends to zero, with no energy or false alarm cap initially.

* [Ueda, after Eq. (10) and Eq. (13)](https://arxiv.org/pdf/quant-ph/9709045#page=7) gives the bounded left inverse criterion for undoing a measurement on arbitrary inputs and a truncated approximate inverse for a number-diagonal example. [Jordan and Korotkov, Eqs. (8), (13)](https://arxiv.org/pdf/0906.3468#page=4) give the minimum-probability bound on a successful reversal. These are close operational precedents. Our input is one known entangled vector. Multiplication by a field coordinate is unbounded, and is used to describe the input. It would be invalid to take it as a Kraus operator.
* [Botero and Reznik, Theorem 1](https://arxiv.org/pdf/quant-ph/0209026#page=2) give the decomposition of a pure Gaussian state into entangled mode pairs. [Later partner-mode work](https://arxiv.org/abs/2512.18410) studies overlap and correlations. [Single-mode filtration, Theorem 2](https://arxiv.org/pdf/2312.02066#page=5) treats Fock-orthogonal amplifying filters and majorization. Here we allow any contraction on the accessible pair and no operation on its partner. [Fiurášek, Eq. (14)](https://arxiv.org/pdf/quant-ph/0403165#page=2) optimizes probabilistic mean fidelity by a generalized eigenvalue, without imposing our finite success rate.
* [Jain and Nayak, Theorem 2](https://arxiv.org/pdf/1103.6067#page=3) relates approximate operator domination to information divergence. [Tight exponential analysis, Theorem 1](https://arxiv.org/pdf/2111.01075#page=5) concerns growing tensor powers. [Blanco-Romero and Almenares Mendoza, Prop. 1](https://arxiv.org/pdf/2605.18640#page=2) bound local preparation **from vacuum** by modular data. Our direction goes from an excitation to vacuum, at fixed oscillator covariance and a variable success rate on one copy.
* [DLMF 18.11.6](https://dlmf.nist.gov/18.11.E6) and its reference to Szegő, Theorem 8.22.4, give the Laguerre limit near the first zeros. Check the full position second moment on a finite number subspace, including the transition across the cutoff. [Work on truncated photon operators](https://doi.org/10.1103/PhysRevA.47.5151) motivates the distinction. Do not identify a variance of a truncated observable with the full variance.
* Followed reversibility back to the bounded inverse and forward to finite probability limits, Gaussian decomposition to partner modes and domination to later smoothing exponents. The search used the linked arXiv manuscript versions and the published DLMF. Some journal results were visible only in abstracts or search snippets. No claim of priority. The remaining comparison concerns the exact dependence on this pair's geometry and the small-error probability for one copy.

## Frozen comparison

1. Retain the same free line, cubic photon, blank, whole-field output and compact weights. Enlarge the 39W readout to all instruments on the canonical pair it samples. Count this as an extra resource. Compare the fixed probes at $k=0.2,0.5$ and an ideal complete mode. The standard quantum prediction is the contraction optimization on a pure state with an inaccessible partner. The classical endpoint dynamics gives neither the photon preparation nor a vacuum test without a record law.
2. Try to match a uniform upper bound with an explicit family of filters. Retain multiple Kraus outcomes in the upper bound. Test a logarithmic error dependence against faster and slower alternatives. Check the zero and complete overlap endpoints separately. If an approximate inverse looks useful, measure its false alarm rate on the blank before calling it a detector.
3. Compare direct finite matrix inversion with independent quadrature or polynomial calculations. Include cutoffs 1, 2, 4, 8, 16, 32 and held-out odd dimensions 3, 7, 15. Test overlap 0.5 and hold out 0.98. Target $10^{-9}$ absolute agreement for ordinary probabilities and $10^{-8}$ relative agreement for tiny errors via a stable expression. Retain a deliberately broken cutoff. Separate the mathematical limit from resource costs, state a downstream test of a finite case and a bound on precision. Report effects from specific tunings as descriptive only.

## Searches

~~~text
1 site:arxiv.org probabilistic local filtering one-sided pure state approximate conversion success probability smoothed max-relative entropy entangled states photon subtracted fidelity
1 site:arxiv.org bipartite pure state conversion one sided local operation probabilistic state transformation fidelity steering infinite dimensional approximate Reeh Schlieder cost
2 site:arxiv.org local heralded invert photon addition two-mode squeezed state restore vacuum probabilistic optical filter undo excitation entanglement photon-subtracted TMSV qubit fidelity
2 site:arxiv.org squeezed state two mode photon catalysis approximate photon addition reversal quadrature conditional non gaussian position operator
3 site:arxiv.org maximum probability reverse quantum measurement probabilistic uncollapsing approximate unbounded inverse Kraus operator fidelity weak measurement nonideal oscillator photon
3 site:arxiv.org continuous variable quantum reversing operators approximate measurement uncollapse photon subtraction annihilation fidelity probability reversing unbounded
4 site:arxiv.org asymptotic smallest singular value of position operator truncated oscillator Hermite basis Laguerre zeros minimal variance squeezed states orthogonal polynomials
4 site:arxiv.org minimum variance quadrature superposition number states cutoff subspace truncated oscillator position second moment Laguerre relation eigenvalues
5 site:arxiv.org steering purification local filtering maximum success probability fidelity max relative entropy substate theorem Jain Radhakrishnan Sen remote state preparation shared entanglement
5 site:arxiv.org smooth max relative entropy substate theorem purification remote preparation filter fidelity infinite dimensional quantum information
6 "minimum variance" "truncated" number states maximum squeezing quadrature finite Hilbert space eigenvalues Hermite zeros
6 "optimal squeezing" finite Fock representation Buzek position eigenstates Laguerre zeros finite number photon states
7 site:dlmf.nist.gov Mehler Heine Laguerre zeros 18.11.6 18.16.9 smallest zero
7 site:arxiv.org quantitative Reeh Schlieder local preparation remote energy operator norm success probability 2026 free scalar vacuum approximation filter
8 "two-mode squeezed" "local filtering" photon removal heralded reverse annihilation filtering approximate pure joint state probability cost quadratic Weyl entangled state
8 "smooth max-relative entropy" harmonic oscillator thermal state single excitation non Gaussian photon added squeezed state infinite bosonic fidelity success probability postselection
9 site:arxiv.org smooth max-relative entropy fidelity postselected approximate transformation single copy one sided filtering quantum substate theorem 2025 2026
9 site:arxiv.org continuous variable two mode squeezed state local operation quadrature operator single photon excitation reversal fidelity success Reeh Schlieder
10 site:arxiv.org "substate" theorem Jain Nayak purification remote state preparation one shot smooth relative max entropy exact
10 site:arxiv.org Reeh-Schlieder approximation max relative entropy smooth probability modular lower bounds commuting operators
11 site:arxiv.org "maximum squeezing" Fock space truncated quadrature "Hermite" finite quadrature fluctuations least eigenvalue finite superpositions
11 site:arxiv.org "squeezing" "Laguerre" maximal quadrature squeezing finite Fock state superpositions Hermite zeros position variance polynomial
12 site:arxiv.org Gaussian modes symplectic partner purification two-mode squeezed vacuum mode in quantum field detector formula covariance single mode entanglement partner Tomitsuka
12 site:arxiv.org two-mode squeezed Schmidt decomposition covariance vacuum detector mode field partner Hawking partner modes
13 site:arxiv.org photon subtracted state quantum measurement tradeoff dark count probability conditional output vacuum photon subtraction fidelity mode squeezed inverse thermal state heralded filter
13 site:arxiv.org Unambiguous discrimination thermal state photon added optimal measurement false alarm local filter one photon finite mode fidelity success conditional vacuum inverse weighted norm
14 site:arxiv.org probabilistic quantum operation optimal fidelity success probability trace ratio inverse input transformation Fiurasek probabilistic quantum operations filter measurement
14 site:arxiv.org "uncollapsing" photon number measurement reversal finite dimensional approximation Ueda weak measurements recent bound measurement reversibility
15 site:arxiv.org 2026 quantum substate theorem smooth max relative entropy tail asymptotics inverse square root single copy non gaussian state infinite dimensional thermal max relative entropy error exponent fidelity smoothing
~~~
