# 66F · Can a fixed thermal contact write the same mark as a programmed swap?

31 December 2026 UTC · [Source e40ea4f4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e40ea4f492cf516511ce17a1a46a5d22ed24eb9e) · [Plan](../RESEARCH_PLAN.md)

## Screen

Use the receiver of [66D](pricedport.md). Replace its controlled swap with one constant dissipative generator per command. It must be self-adjoint in the Gibbs inner product, also called KMS symmetry. Include any fixed internal couplings compatible with that condition. No Hamiltonian rotation of measured populations. Preserve protected alternatives. Ask for the exact finite-time threshold for the six-order score to exceed one third. Seek a simpler same-button test of the switch from a programmed exchange to thermal relaxation.

* [Fagnola and Umanità, Theorem 18](https://arxiv.org/pdf/0908.0967#page=19), [published](https://doi.org/10.1007/s00220-010-1011-1), characterize the symmetric generator. [Lostaglio and Korzekwa, Eq. (39), Theorem 3](https://arxiv.org/pdf/2111.12130#page=9), [published](https://doi.org/10.1103/PhysRevA.106.012426), study elementary relaxation and sequences of thermalizations. Sequences of different generators need not share the spectral bound used here. [Gelbwaser-Klimovsky et al., Eqs. (2) and bright and dark decomposition on p. 3](https://arxiv.org/pdf/1411.1388#page=3), [published](https://doi.org/10.1038/srep14413), exhibit the importance of a coupled direction inside a degenerate manifold.
* [Thermal Operations in general are not memoryless, Theorem II.3](https://arxiv.org/pdf/2009.03110#page=3), preprint v3, and [Thermal recall, Theorem 4](https://arxiv.org/pdf/2303.12840), preprint version, distinguish processes with memory from elementary Markovian controls. [Embedding of reversible Markov matrices, Definition 3.8](https://arxiv.org/pdf/2511.22800#page=8), preprint, distinguishes reversible embedding from ordinary embedding. [Aldous and Fill, §3.5 Eqs. (3.50)–(3.52)](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html) and [65Z](insidebit-protocol.md) give the equilibrium autocorrelation method used again here. Monotonicity and the difference between a thermal swap and relaxation are established results.
* The remaining comparison combines the operator bound for a whole charged subspace under a fixed generator with [66D's triangle](pricedport-protocol.md). Searches including references on memory, speed limits and dissipative coherence are incomplete. No priority claim.

## Comparison

Use $z=1/3$ and a uniform two-dimensional ready input. Compare three states per mark with 27 per mark. Test the dimensionless time $\Lambda t=5$, where $\Lambda$ bounds **all** decay rates of the generator. Use fresh contacts, a calibrated set of three trine directions and another control with phase erased. Solve the density evolution directly using jump operators. Compare an independent exponential of the population generator. Check equilibrium, normalization and predicted final frequencies to $10^{-9}$. Scan other times, angles and capacities as controls. Use [66D's matched swap](pricedport.md) at three states per mark as a deliberately different process.

1. For the matched swap compare a single pulse with two identical pulses, reading only at the end. With 600 independent launches per arm reject homogeneous symmetric relaxation if the mark probability drops by more than .18, allowing .03 total bias on the contrast.
2. Test whether the 27-state trine exceeds the protected equilibrium stochastic ceiling at time five. Reject above $1/3+.007$ on 300,000 independent uniformly randomized distinct pairs with combined adverse bias .003. Keep all failed records in the denominator. Use seed 66006. Report joint error budgets. The [preparation failure](tiltedblank.md) applies to both inferences.

## Search log

~~~text
site:arxiv.org quantum detailed balance quantum Markov semigroup bound transition probabilities population transfer thermalization maximal population orthogonal levels continuous thermomajorization
site:arxiv.org Markovian thermal operations qubit maximum excitation heating partial level thermalization continuous thermomajorization Lostaglio Korzekwa
site:arxiv.org reversible Markov chain "transition probability" upper bound stationary two states positive semidefinite heat kernel
site:arxiv.org detailed balance semigroup "Leggett" classical bound arbitrary initial state thermal dynamics effects qubit stationary population
site:arxiv.org "Leggett-Garg" "Lindblad" dissipative control thermal trajectories no Hamiltonian jump operators trine measurements phase interference
site:arxiv.org "detailed balance" KMS symmetric Lindblad self-adjoint weighted inner product semigroup nonnegative spectrum Fagnola
site:arxiv.org continuous time reversible Markov "overshoot" probability transition two states cross population Gibbs reversible sharp bound
site:arxiv.org thermal operations Markovian population inversion Markovian cooling qubit bound optimal thermalizations degeneracy thermal ladder
site:arxiv.org Leggett Garg inequality violation purely dissipative Markovian evolution "detailed balance" temporal correlation total charges energy time-symmetric
site:arxiv.org "thermal" operations optimal state transfer population "degenerate" autonomous thermal relaxation Markovian thermal process control cooling 2025 2026
site:arxiv.org spectral gap "fastest" relaxation reversible Markov chains bounds transition probability short time maximum occupation Markov speed limits heat transfer
site:arxiv.org orthogonal projectors quantum speed limits detailed balance relaxation second eigenvalue damping time semigroup transfer bound
site:arxiv.org thermalization at finite time activation cap detailed balance single excitation dark bright manifolds degenerate V thermal system noise induced coherence
site:arxiv.org generalized three level atoms degenerate states dark states coupling superradiance heat engines thermal operations Lindblad V system coherent equilibration
site:arxiv.org "embeddability" reversible Markov chains negative eigenvalues diagonal transition probability return autocorrelation monotone equilibrium two times
site:arxiv.org Markovianity witness qubit thermal operations relaxation populations overshoot beta swap semigroup embeddability Gibbs preserving
site:arxiv.org quantum detailed balance return probability equilibrium autocorrelation completely monotone relaxation spectrum KMS Markov semigroup overshoot
site:arxiv.org repeated unital thermal operations excitation decay oscillatory swap heat qubit Gibbs reversibility monotonicity 2026
~~~
