# 33E · Before discarding an interacting exterior

28 December 2026 UTC · [Source a5e707a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a5e707a3b0844e91040332ec276c5dd54fbbfb9a) · [Independent copies](swap-proof.md)

**Claim to challenge.** A finite Gibbs state on a tensor product has a transition operator $T$ supported on a small set. Can the reduced state on that set and the sites directly coupled to it decide whether $[H,T]=dT$ on the **whole** system, even with arbitrary noncommuting interactions outside? Test the same squared-distance criterion after taking the marginal. No approximation of the marginal by a Gibbs state of a truncated Hamiltonian is allowed. Seek a quantitative bound on the fraction of transitions whose mechanical gaps are far from $d$.

## Screen and prior results

* Bairey, Arad and Lindner, [PRL 122, 020504 (2019)](https://doi.org/10.1103/PhysRevLett.122.020504), [Eqs. (3)–(7)](https://arxiv.org/pdf/1807.04564), already exploit the support of a local commutator for constraints from stationarity. Their unknown is the Hamiltonian. Stationarity of an arbitrary state is weaker than the global finite-temperature assumption here.
* [Certified algorithms for equilibrium states of local quantum Hamiltonians, Theorem 3.1, Eq. (33b)](https://arxiv.org/pdf/2311.18706), [Nature Communications (2024)](https://doi.org/10.1038/s41467-024-51592-3), gives the energy–entropy balance inequalities for all local observables. In particular the one-mean inequality of 33C is already contained in (33b). [Hamiltonian learning via energy-entropy inequalities, §4.2, Eqs. (64)–(71) and Lemma 9](https://arxiv.org/pdf/2410.23284), uses restricted spaces of perturbations and projected modular operators. Those works consider equilibrium certification or recovering many Hamiltonian terms. Here global equilibrium is assumed and the target is a single candidate transition and gap.
* [Dynamical symmetries, Eq. (9)](https://arxiv.org/pdf/2003.01035) and [strictly local examples and consequences, p. 3](https://arxiv.org/pdf/2108.13411) already study $[H,T]=dT$ itself. The question is its diagnosis from one marginal without estimating coupling coefficients.
* Followed the local learning, equilibrium and dynamical symmetry lines, including [a recent preprint on local certification](https://arxiv.org/abs/2603.29809). Indexed search and indicated paper sections. No claim of novelty. Check first whether a one-line consequence of the thermal monotonicity or energy–entropy inequalities suffices.

## Predeclared comparison

Let $T=|1\rangle\langle0|$ on site zero, $d=1$, $\beta=\log4$, $H=n_0+\lambda Z_0 Z_1+H_{\rm rest}$ with open spin chains of two through six spins. Use $\lambda=0,.05,.35$, an exterior with transverse field .27 and nearest-neighbor $ZZ$ couplings .40, and a held-out nonuniform exterior including complex couplings. Compare the one-site and two-site marginals with the full thermal state. Vary temperature. Include degenerate spectators, lack of global Gibbs equilibrium, omitted direct couplings and a separately changed basis. The simple spin-flip symmetric exterior is a candidate for hiding a mismatch on one site. With $\lambda=0$ every active gap should equal one.

Check full spectral transition sums against reduced matrix identities and swap outcomes to $10^{-10}$. Calculate an explicit stability inequality for wrong gaps of magnitude error at least .25, if possible. Fail any local claim if an exact local zero passes despite a wrong globally active gap under its hypotheses. Keep the same primary three-batch design, signs and threshold as 33D on the first two sites of the six-site uniform chain, $\lambda=.35$ versus zero. Use $2^{22}$ independent pairs in each batch, combined bias .0005, rejection above .004. Seed 3305001. Include all failures. State when a result is too small to resolve. Compare with ordinary Gibbs calculations using the full Hamiltonian.

## Search ledger

~~~text
n7107  local Gibbs state condition modular eigenoperator local transition RDM [H,A]=omega A reduced density local KMS identity Gibbs state spectrum generating algebra
n7108  local Hamiltonian learning Gibbs state stationarity constraints local commutator completeness thermal local observables local reduced density matrix kernel includes exact symmetries
n7109  equilibrium bootstrap KMS local thermal constraints energy entropy balance convex Hamiltonian learning spectral density local detailed balance inequality quantum Gibbs states local measurements
n7110  strong zero modes finite temperature local symmetry commutator reduced density matrix implies conserved operator support commutator Gibbs correlations Wigner Yanase Kubo Mori
n7111  finite temperature dynamical symmetries local Hamiltonian ladder operators Gibbs states marginal local modular eigenoperators certification from local reduced density matrices conditions
n7112  quantum Gibbs local Hamiltonian learning exact commutator gradient positivity local kernel Kubo Mori variance nested commutator detailed balance thermal state symmetry stability bound
n7113  Gibbs state relative entropy local observables covariance reduced marginal unitary evolution global symmetry commuting local generators thermal reduced state modular Hamiltonian cutoff
n7114  site:arxiv.org local Gibbs marginal commutes conserved symmetry "Hamiltonian" local observable Gibbs state symmetry commutes reduced density symmetry finite temperature
n7115  site:arxiv.org "local Hamiltonian" learning quantum Gibbs states commutator identifiability covariance constraints local observables 2026 Hamiltonian reconstruction symmetry commutator
n7116  site:arxiv.org local "energy-entropy" inequalities exact Gibbs states finite volume modular eigenvectors spectrum thermal learning Hamiltonian constraints
n7117  site:arxiv.org "local dynamical symmetries" spectrum generating algebras local operators [H,A] eigenoperator thermal correlations finite temperatures
n7118  site:arxiv.org "modular" "local" approximate KMS condition Hamiltonian learning commuting Gibbs states modular local Lindbladian eigenoperator commutator
n7119  site:arxiv.org commutator lower bound thermal double commutator Bogoliubov inequality local Hamiltonian Gibbs local observables response f-sum rule
n7120  "Certified algorithms" equilibrium states local quantum Hamiltonians 2311.18706 DOI authors
n7121  "Certified algorithms for quantum Hamiltonian learning via energy-entropy inequalities" DOI 2410.23284
n7122  "Learning a Local Hamiltonian from Local Measurements" 1807.04564 DOI
n7123  "Rigorous bounds on dynamical response functions" 2003.01035 DOI
n7124  local observable A modular local density matrix eigenoperator [H,A]= Gibbs commutator thermal Bogoliubov operator inequality quantitative inverse local Gibbs KMS exact support
n7125  site:arxiv.org quantum Hamiltonian learning Gibbs "commutator" local null space matrices commuting reconstruction 2026 conserved quantities local marginals detailed balance test
~~~
