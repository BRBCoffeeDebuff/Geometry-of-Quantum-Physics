# 61U · At what success rate would a finite receiver have to pay one amount?

31 December 2026 UTC · [Source 4afda508](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4afda5087b9e2f253052ae3ce01b38cb7f117125) · [Plan](../RESEARCH_PLAN.md)

## Target

For $N$ incident modes let the complete accepted projection have dimension at most $k\ge2$, with an arbitrary finite independent mixed ready state, an isometry, a positive lower acceptance probability $p$ on every input, and a sharp energy readout commuting with the projection. Determine a universal ceiling on $N^2p$ if the conditional mean is constant but the meter can pay more than one amount. Can it be attained for some $N$ at every $k$? Also bound the spectral span when the means vary a little. Retain the actual residual energy in any construction. Ask separately whether assuming the smallest possible dimension can force one payment.

## Prior work and equivalences

* [61T](range.md) uses the same ready weights to constrain two different accepting directions. [61Q](mixed-ready.md) bounds acceptance by $N^2p\le k^2$. [Choi, Kribs and Życzkowski, LAA 418 (2006), Theorem 2.4](https://arxiv.org/pdf/math/0511278#page=4) characterize scalar compressions. The accepted amplitudes can be regarded as such a compression after normalizing the success effect. That theorem does not charge for preparing these amplitudes via a mixed receiver.
* [Rastegin, J. Stat. Phys. 148 (2012), Propositions 1 and 3](https://arxiv.org/pdf/1202.3853#page=6), [DOI](https://doi.org/10.1007/s10955-012-0569-8), bounds norms and anti-norms under partial trace. [Cadney et al., LAA 452 (2014), Theorems 1–2](https://arxiv.org/pdf/1308.0539#page=3), [DOI](https://doi.org/10.1016/j.laa.2014.03.035), constrain marginal ranks. Here the success can change while all ranks stay fixed. Use only ordinary projection bounds, the [fractional knapsack rule](https://en.wikipedia.org/wiki/Continuous_knapsack_problem) and Cauchy–Schwarz, all prior.
* Searches covered compression, hidden dimensions, spectral allocation, channels and marginals, including selected recent papers. The comparison of interest is the extra room used when two extreme readouts share the same ready weights. Literature access is incomplete. No priority claim.

## Tests before computation

Derive an upper bound before constructing any contact. Seek tight examples using a meter with gains 1, 2, 3, total bare energy 4 and the residual carrying the balance. Test $k=2,3,4,5$, hold out 6, unequal ready weights, arbitrary input rotations, a vanishing outcome, unequal extreme energies and noninteger allocations. Verify a proposed allocation independently by linear programming and the full model by an isometry or a Hamiltonian, algebra tolerance $10^{-8}$. A fixed-energy control must achieve a strictly higher success ceiling for at least one compatible dimension. Check which conclusions survive adding a silent degree of freedom or relaxing the common-mean premise.

Compare at least two devices at the **same minimal dimension** and the same rate for all inputs. For $k=3$ use uniform random input labels, 5,000 fresh trials, any acceptance with gain outside $(1.5,2.5)$ counts one. Use a midpoint test at the two computed nominal joint probabilities, with a 0.01 bound on absolute frequency bias. Withdraw if the powers cannot be separated. Conventional quantum evolution is the benchmark. A fixed local energy step is not hypothesized.

## Search log

~~~text
site:arxiv.org upper bound partial trace projection quantum error correcting subspace scalar compression isotropic subspace dimension max expectation orthogonal directions
site:arxiv.org higher rank numerical range scalar compression Hermitian operator maximally isotropic subspace eigenvalue multiplicity Choi Kribs Życzkowski quantum error correction
site:arxiv.org convex set partial traces projections k numerical range N-representability finite dimension quantum marginal polytope pure states projectors
site:arxiv.org overlap of subspace with extreme eigenspaces projection scalar compression expectation energy shape numerical range bounds probability upper bound minimum mean
site:arxiv.org quantum geometry measurement operator fixed mean overlap projections rank of conditional output sharp support purification probability maximal channel success ancilla dimension
site:arxiv.org optimal projections quantum marginal constraints matrices sum spectra rank maximally mixed Ky Fan partial traces bounds 2025 2026
site:arxiv.org dimension constraints quantum memories conditional entropy Schatten norms conditional min max entropy overlap probability projection quantum error correction erasure
site:arxiv.org resource theory quantum measurement extremal measurement efficiency bounds purity physical Hilbert space dimension postselection 2025 2026
site:arxiv.org classical quantum probability majorization completely positive trace inverse weighted allocation sharp dimension bound anti-norm projection Ky Fan partial trace Gibbs energy
continuous knapsack filling least weights capacities Cauchy Schwarz optimal probability quantile reciprocal density integral latest majorization quantum rank
site:arxiv.org quantum measurement bound 'mixed ancilla' 'postselection' projection rank optimization quantum operation simulation sharp measurement dimensions teleportation eigenvalues 2026
site:arxiv.org extremal sums bounded density spectrum ranks quantum marginal trace inverse two projectors incompatibility postselected purification
site:arxiv.org Linden Winter projection spectral marginals sums rank quantum state inequality mixing degrees freedom conditional probabilities upper bound energy
site:arxiv.org rank bound observables spectral width compression energy upper bound conditional expectation mean joint energy transfer quantum measurement 2026
~~~
