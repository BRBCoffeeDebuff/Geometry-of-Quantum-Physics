# 89X · How much can small errors on every smaller sample hide, even with the correct total parity?

2 January 2027 UTC · [Source 815021b6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/815021b6a48f1f9141005752d9506020be990822) · [Plan](../RESEARCH_PLAN.md)

## Prior screen

Specialize the [89W classification](randompair.md) to two lines. Look for quantitative stability for the full time-averaged state and a matching obstruction. No need to extend a binary conclusion to more lines without proof. Check a tilted alternating density against the fair binomial distribution. Measure the distribution of the total after dropping a uniformly selected arm, parity of the whole total and average rejection by the fully symmetric subspace on the retained arms. Compare with keeping the whole sum.

* [Walck and Lyons](https://doi.org/10.1103/PhysRevA.79.032326) and [Aloy, Fadel and Tura, Theorem 1](https://arxiv.org/pdf/2001.04440#page=3) are exact marginal precedents in the [89W search](randompair-protocol.md). [O'Donnell and Zhao, open manuscript Theorem 1.1 and §3](https://arxiv.org/pdf/1806.03569) bound distance to $k$-wise uniformity through low-degree Fourier bias. This asks about fair parity **and** total variation after a random erasure on the symmetric count coordinates.
* [Steinerberger, Theorem 6](https://arxiv.org/pdf/1309.6211#page=6) gives the sharp weighted mean-zero absolute-deviation bound in the continuous one-dimensional case. This suggests reducing to cuts. Here erasing a bit acts on the binomial law, and normalization imposes a second signed constraint on the gradients. Ask for the sharp finite factor in this specific inverse problem.
* [Hangleiter et al., Lemma 2](https://arxiv.org/pdf/1602.00703#page=5), [published work](https://doi.org/10.1088/2058-9565/2/1/015004), illustrate ground-state certification by a spectral gap. [Buhrman et al., public v2, especially § on the iterated swap test, Thm. 6](https://arxiv.org/pdf/2405.09626#page=17) treat state identity with promises. We need an average symmetry projection on a large subset with *no* product promise. Use a direct matrix comparison on each fixed weight.
* Search also considered overlapping projections, discrete inequalities, approximate marginal reconstruction, conditioning and later citation paths. Public literature and indexed excerpts only. No priority claim.

## Registered analysis and checks

Seek the best linear multiplier for the erased-total variation when parity is fixed fair and the state already lies in the symmetric subspace. Compare two-edge changes, a direct constrained linear program for $N=3,\ldots,8$ and a closed-form finite maximization. Test a global difference of order one with all proper reductions approaching ideal and no parity difference. Without exact symmetry, use a separate leakage bound and test whether it is dimension-stable. Compare time-averaged random states and an explicit symmetry-breaking case with independently built projection matrices. Use fresh even sizes 40, 100 and 256. Tolerance $10^{-9}$ for probability and matrix identities and $10^{-7}$ for linear programming optima. Seed 89024.

Design comparison at $N=40$ with separate independent groups of 100,000 blocks for full and erased totals, and another 100,000 for subset symmetry. Parity is read from the same full totals. Allocate 0.0025 each to both histograms, parity and symmetry failure. Measurement bias at most 0.0002 per observable in probability or total variation as applicable. Compare simultaneous bounds given zero observed symmetry failures and ideal frequencies rounded to counts. Preserve every erasure choice and measurement failure. The illustrative outcome has no experimental status.

## Search log

~~~text
site:arxiv.org stability quantum marginal problem GHZ nearly equal (n-1) body marginals approximate uniqueness trace distance irreducible correlations qudits
site:arxiv.org "robust" quantum marginal problem "almost" uniqueness ground state gap marginals pure reconstruction trace distance UDA
site:arxiv.org symmetric diagonal Dicke states binomial thinning partial trace inverse stability quantum marginal trace distance condition number GHZ
site:arxiv.org approximate k wise independent parity exchangeable distributions binomial stability n-1 independent biased parity nearly uniform marginals total variation
site:arxiv.org binomial measure sharp L1 Poincare inequality isoperimetric constant absolute deviation gradient Cheeger binomial symmetric product cube mean
site:arxiv.org weighted one-dimensional L1 Poincare inequalities sharp constants Muckenhoupt median mean variation edge formula F(1-F) Hardy discrete
site:arxiv.org "Poincaré" one dimensional discrete weighted absolute deviation optimal constants distribution function mean L1 covariance inequality discrete gradient Stein
site:arxiv.org "binomial" "parity" quantum marginals local distinguishability approximate k-wise independence finite exchangeability hypergeometric noise reconstruction
site:arxiv.org quantum marginal estimation symmetric state tomography robust recovery overlapping records parent Hamiltonians spectral gap ground space fidelity bounds dual
site:arxiv.org exchangeable qudits uniform total charge ground space projector gap conditional expectation fixed sum bounded integer Kac conditional independence log-concave Efron
site:arxiv.org correlation maximal correlation two coordinates conditional on their total independent bounded uniform sum log concavity spectral gap Kac model negative association
site:arxiv.org Efron's monotonicity discrete log concave conditioned on sum stochastic dominance homogeneous monotone coupling exchangeable
site:arxiv.org correlation conditional sum of exchangeable components discrete log concave spectral gap canonical ensemble Caputo two site Kac gap heat bath conditioned Gibbs optimal correlations
site:arxiv.org "Kac" one particle correlation operator conditional sum fixed Gibbs log concave lattice conservative spins pair gap spectral theorem
site:arxiv.org "sharp" "L1" "Poincare" Steinerberger weighted one dimension median mean 2(1-F)F
site:arxiv.org "Sharp" "Poincare" weighted one-dimensional isoperimetric constant L1 error mean Steinerberger Hardy derivative absolute
"discrete" "Efron" monotonicity lemma log-concave sequences conditioned on sums theorem stochastic order references Saumard Wellner
site:arxiv.org conditioned sum maximal correlation exchangeable Caputo spectral gap correlation operator convex conservative system local central limit theorem canonical ensemble
site:arxiv.org "quantum marginals" "robust" "approximate" undetermined almost all k local GHZ multipartite reconstruction approximate UDA fidelity
site:arxiv.org "quantum marginal" robustness trace distance approximate spectral gap parent Hamiltonian ground states certification local reductions UDA
site:arxiv.org detection lemma angles between ground spaces overlap martingale method spectral gap projections frustration free Hamiltonians expectation value anticommutator
site:arxiv.org "two projections" spectral gap projection onto intersection angle Halmos Friedrichs quantum energy
site:arxiv.org k-wise independent close to almost k-wise Alon sharp total variation bounds k=n-1 Fourier small bias parity
site:arxiv.org "almost k-wise" "total variation" "k-wise" statistical distance Fourier parity stability k=n n-1 uniformity
site:arxiv.org stability of quantum marginal reconstruction from symmetric GHZ W Dicke states noise local measurements gap fidelity N-1 qubits correlations
site:arxiv.org "approximate" "quantum state" "(n−1)" marginals GHZ quantum error correction nonlocality 2026
"closeness" to k-wise uniform distributions Fourier O'Donnell Zhao almost k-wise distributions arxiv bounds statistical distance
site:arxiv.org k-wise uniformity "distance" small bias "Zhao" lower bound random variables Boolean cube
site:arxiv.org Efron discrete theorem log-concavity conditioned on sum monotonically convergence variance entropic Clausen
site:arxiv.org "log-concavity" "Efron" integer valued discrete conditioned on sum log-concave independent discrete random variables
site:arxiv.org near quantum marginal states robust parent Hamiltonian gap certification without unique ground state intersection projectors Cramer quantum state tomography
site:arxiv.org alternating projections "Friedrichs" sum norms projections intersection Hilbert spaces convergence exact formula
site:arxiv.org conditional independence logconcave exchangeable sums "maximal correlation" conditional two sites Kac gap spectral convex functions Efron
site:arxiv.org symmetric subspace verification random subset projection symmetry of n-1 states swap test second eigenvalue copy identity quantum test permutation symmetry
site:arxiv.org testing quantum symmetry symmetric subspace projectors subsets n-1 second largest eigenvalue state comparison swap test spectral gap
site:arxiv.org state identity comparison general permutation test subset size projection symmetric Hilbert space qubit orthogonal symmetric tensor n-1 gap averaged
site:arxiv.org "almost k-wise" "closeness" O'Donnell Zhao symmetric marginal total variation k=n-1 parity binomial linear programming
site:arxiv.org "L1" Poincare inequality Steinerberger weighted discrete derivative optimal cuts one dimension density weighted L1
site:arxiv.org optimal testing quantum marginals robust W Dicke symmetric verification qubit subspace n-k partition spectral gap
site:arxiv.org qubit symmetric projection distance symmetric subspace a random qubit discarded marginal test comparison collective spin averaged projectors
"On closeness to k-wise uniformity" Zhao DOI Fourier coefficient total variation distributions dictionary
"Sharp L1 Poincare inequalities correspond to optimal hypersurface cuts" journal DOI weighted L1 Steinerberger
site:arxiv.org "sharp" "Poincaré" "binomial distribution" L1 one dimensional discrete Cheeger product measure total mass edge
~~~
