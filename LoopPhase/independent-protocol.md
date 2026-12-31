# 29O · Does uneven timing resolution help two independent observers?

28 December 2026 UTC · [Source ed005d0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ed005d02984c4621bd0b3948c875259e32f9c2c5) · [What 29N established](witness-proof.md)

**Narrow claim.** Under the [29N](witness.md) measurement law and uniform arrivals, assume the two reports are independent conditional on each named input. At fixed unconditional mean fringe error, can two nonuniform detectors beat the best common accuracy of two identical translated markers? Try to bound both their mean accuracy and their individual tradeoff. A uniform fit is an observed candidate from the preceding exploratory search, with no proof yet.

## Literature check

* [29N sources](witness-protocol.md) cover fidelity, redundancy and conditional independence. [Sun, Zhao and Li, Phys. Rev. A](https://doi.org/10.1103/ms72-2mzb), [Theorem III.1](https://arxiv.org/abs/2509.05571), bound minimum-error performance versus a multipath visibility with a quantum memory. We have two simultaneous classical reports, products of affinities **on each neighboring edge**, arbitrary input-dependent errors and one mean. This is different from a bound on a full visibility norm. The phase and discrimination inequality [used for one reader](arrival-protocol.md) applies directly to a mean affinity. Substitution of a root mean square needs proof.
* [Ilyin, Laptev and Zelik](https://doi.org/10.1007/s13373-014-0060-8), [Theorem 2.1](https://arxiv.org/abs/1407.0675), and [Jorgenson et al.](https://doi.org/10.1016/j.jmaa.2024.128454), [Prop. 7](https://arxiv.org/abs/2305.00202), provide the earlier interpolation and homogeneous cycle formulas. We need control of nonuniform couplings. [Johnson, Chernyak and Chertkov, ICML 2009](https://arxiv.org/abs/0904.3769), Theorem 4, discuss loop products. [Mori, IEEE Trans. IT 2015](https://doi.org/10.1109/TIT.2015.2403239), [Corollary 24 and Eq. (42)](https://arxiv.org/abs/1309.6550), already give the single-cycle Gaussian variance correction in terms of a product of correlations. Its role here would be a matrix identity without a hypothesis of Gaussian light.
* Searched coherence bounds, repeated measurements, duality with different detector states, squared affinities, lattice interpolation, biquadratic chains, Gaussian graphical models and single-loop corrections, including later work. Coverage limited to indexed excerpts and open papers. No priority claim. Check the missing step of an extremum at uniform weights and identify the conditions under which it fails.

## Precommitted tests

1. Attempt the same one-coordinate probability bound with the ordinary mean adjacent affinity replaced by its root mean square. Direct concavity in two independent probability distributions is suspect. Test sharpness, row normalization, zero edges, two slots, endpoint cases, arbitrary offsets, uniform and biased priors. Reproduce the earlier exploratory independent-marker optimization, add unequal observers and check for accidental mixing by a hidden common coin.
2. If using a precision matrix with a prescribed inverse diagonal, build and invert it explicitly. Compare against the homogeneous Fourier expression, an independent optimization over free amplitudes, and both concentrated and random edge weights. Separate a counterexample to a proof strategy from one to the claim. Test 2, 3, 4, 5, 6, 8, 16 and 32 slots and demand $10^{-8}$ in moderate numerical regimes.
3. Primary comparison uses eight slots, uniform prior, the shared optimal pointer at 1% neighboring error versus any conditionally independent reports. Explore the linear separation from average accuracy and the four-phase score **without** estimating each conditional table. Preassign one randomized bounded test with independent launches, size .01, power .95, total bias .0005 on the final score probability. Compare cost with the two-report experiment in 29N. Protect the inference against selective losses, slot leakage, shared drift and setting dependence. Preserve controls and do not reinterpret a rejection as a discovery of a fundamental event law.

## Search ledger

~~~text
m4760  independent path detectors guessing probability squared adjacent wave visibility conditional measurement identical product distinguishability quantum multiple paths upper bound
m4761  variational optimization sum squared nearest neighbor overlaps unit vector quadratic fields ferromagnetic nematic chain rotating field lattice ground states quadrupolar spins
m4762  tight inequality Hellinger distance squared fidelity arithmetic conditional path guessing probabilities cyclic translations inhomogeneous average neighboring differences coherence measure
m4763  sharp discrete interpolation inequalities vector valued nonlinear norm coherence biquadratic nearest neighbor periodic lattice quadratic fidelity embedding probabilities optimal peak path distinguishability
m4764  quantum Fisher information classical Hellinger affinity squared average neighboring probability optimal discrimination quantum state cyclic pure ensemble channel fidelity bound correlations
m4765  quantum information disturbance rate-distortion estimation fidelity translational covariance multiple output guesses conditional independence quantum cloning not symmetric
m4766  squared Bhattacharyya coefficient jointly concave or non concave classical distributions convexity Hellinger counterexample fidelity
m4767  optimal path information phase contrast multiple independent detectors distinguishability quantitative wave particle relations symmetric nonuniform Englert detectors product 2026
m4768  tight error disturbance for identical independent weak measurement devices error versus residual coherence maximum guessing probability repeated quantum measurements Banaszek optimal estimation
m4769  discrete nonlinear ferromagnetic lattice optimal vector row diagonal squared unit positive adjacent scalar product squared mean objective cycle symmetrization
m4770  sharp discrete Sobolev Ramanujan inequalities graph weighted Laplacian extremal zero diagonal Green functions constant diagonal cyclic Fourier convex duality Hellinger
m4771  maximal fidelity state family group covariance ensemble discriminate two copies cyclic symmetry nearest overlap optimize for product constraints
m4772  inverse covariance cycle Gaussian graphical model correlations product edges factor (1 + product) (1 - product) partial correlations unit variance weights Gaussian belief propagation loop correction exact single cycle
m4773  Gaussian belief propagation single loop variance correction formula edge product (1+rho)/(1-rho) Weiss covariance matrix cycle model inference Bethe factorization
m4774  cyclic tridiagonal matrix inverse normalized diagonal correlation non homogeneous autoregressive circle Markov chain covariance precision matrix periodic boundary varying weights loop products
m4775  inverse M matrix prescribed off diagonal inverse diagonal 1 Dempster matrix completion positive definite cyclic tridiagonal diagonal dominant Green functions conditional probability correlation matrix
m4776  cycle Ising model correlation matrix inverse Bethe Hessian 1+product tanh closed loop 1-product Ising finite inhomogeneous nearest neighbor ring formula
m4777  sum square root probabilities diagonal Gram bound adjacent affinities root mean square Hellinger average Markov chain vector states variational tridiagonal Green function sharp inequality
m4778  periodic lattice optimal inequality sum squared overlap Hellinger probabilities discrete interpolation finite graph cyclic estimates singular values diagonal eigenvector fidelity
m4779  quantum multipath interference distinguishability average squared visibility duality tight path guessing probability Bagan purity square visibility symmetric detector
m4780  mutually unbiased paths multipath distinguishability quadratic visibility tight symmetric detector duality product visibility Banaszek visibility periodic paths
m4781  Ryuhei Mori "Loop Calculus for Non-Binary Alphabets" DOI variance Gaussian
~~~
