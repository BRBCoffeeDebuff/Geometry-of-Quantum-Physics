# 50X · How far is a wave geometry from one consistent set of sign answers?

30 December 2026 UTC · [Source 3aecfc8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3aecfc8ab5d8f9dcb11fc3f149fe1e1200324998) · [Plan](../RESEARCH_PLAN.md)

## Freeze the claim

Take the one-photon receiver of [50W](fourlamps.md) with one common reference mode $R$ and a finite list of unit signal vectors $u_i$ orthogonal to $R$, possibly complex, dependent and unequally likely. Use $(R\pm u_i)/\sqrt2$ with fair sign. Commit a classical record before learning $i$. Compare the exact best error to the nearest joint distribution of signs reproducing the direction overlaps, using a weighted Gram matrix and the Bures distance. Seek both a constructive passive measurement and a quantitative upper bound. Check whether the equality case is already known, and whether complex phase area is lost by taking only real parts.

## Screen

* [Reimpell and Werner, Theorem 1 and §II.B](https://arxiv.org/pdf/quant-ph/0612035#page=2), [PRA 75, 062334](https://doi.org/10.1103/PhysRevA.75.062334), relate perfect retrodiction to a joint classical model under nondegeneracy for sufficiency and tomographic completeness for necessity. For a qubit and a maximally entangled probe, vectorizing the returned rank-one projector gives precisely this real signal form in the normalized Pauli basis. Their binary correlations and three-variable inequalities are prior. Our ensemble is fixed, including for dependent directions. The numerical error when no classical model exists is the principal question.
* [PRA 99, 020102(R)](https://doi.org/10.1103/PhysRevA.99.020102) studies perfect discrimination with posterior partial information. [50W](fourlamps-protocol.md) covers other postmeasurement queries. [39H](pairs-protocol.md) tests existence of joint response tables in another apparatus.
* [Bhatia, Jain and Lim, Theorem 1](https://arxiv.org/pdf/1712.01504#page=2) gives the factor minimization form of Bures distance. [Spehner and Orszag, NJP 15, 103001](https://doi.org/10.1088/1367-2630/15/10/103001) already relate discrimination and Bures geometric discord, with classicality defined by a basis on one subsystem. Our comparison set is the convex hull of weighted binary sign outer products. ArXiv links use preprint numbering. Searches by classical correlation, approximate retrodiction, Gram and fidelity terminology do not settle priority.

## Checks

Compare the geometric value, explicit measurement on the actual input vectors and a dual probability bound from all guessing records to $10^{-7}$. Test orthogonal axes, a redundant pair, an equatorial trine, two incompatible quadratures, unequal weights, complex vectors and seeded held-out four- to six-axis sets. Check exact classical feasibility by a separate linear program. Break the comparison by deleting imaginary parts. Separate numerical bounds from proof. No new fitted parameters.

## Queries

~~~text
1 perfect prediction postmeasurement information antipodal pairs Gram matrix classical model mean king problem correlation polytope classical signs Reimpell Werner
2 site:arxiv.org mean king problem classical model unbiased bases Werner tight frame qubits Gram matrix pairwise probability mean king problem
3 site:arxiv.org postmeasurement information perfect discrimination pairs of orthogonal states ensemble Gram correlation cut polytope antipodal sign variables 2026
4 site:arxiv.org mean king problem qubits multiple spin directions perfect retrodiction Bell inequalities three directions polytope
5 site:arxiv.org cut polytope Gram matrix necessary sufficient hidden variables binary correlations Bell inequalities angular directions quantum correlations classically realizable signs
6 site:arxiv.org postmeasurement information perfect discrimination compatibility real vectors superposition general standard reference pure states axis observable qubit mean king problem
7 site:arxiv.org "A Meaner King" approximate success optimal retrodiction probabilities qubit directions classical models three non orthogonal retrodiction
8 site:arxiv.org "mean king" mean king problem retrodiction arbitrary bases success probability non unbiased measurements post information discrimination classical model necessary sufficient dependent
9 site:arxiv.org perfect retrodiction mean king problem Gram matrix projections qubit plane non mutually unbiased bases Werner necessity sufficiency classical model king strategy POVM
10 site:arxiv.org quantum measurement optimal sign guess post measurement spin axes equatorial real cone tight frame classical correlation elliptope delayed side information
11 site:arxiv.org postmeasurement information discrimination Uhlmann fidelity optimization weighted Gram matrix cut polytope classical signs Bures distance quantum guessing probability
12 site:arxiv.org approximate mean king qubit problem retrodiction optimal success probability arbitrary bases nonorthogonal Bloch vectors fidelity sign correlation distance classical model Werner
13 site:arxiv.org quantum state discrimination fidelity maximum Gram matrix correlation signs postmeasurement information orthogonal bases discrimination minimum error pretty good measurement variational Uhlmann
14 site:arxiv.org fidelity cut polytope Gram sign vectors nearest correlation matrix nonlinear little Grothendieck optimize trace square root POVM quantum state discrimination hidden variables
15 site:arxiv.org fidelity Gram matrix maximum trace square root classical mixtures cut polytope optimal design quantum measurement Bures Uhlmann finite ensembles phase discrimination inverse square root dual
16 site:arxiv.org positive definite gram matrix Bures Wasserstein distance Procrustes formula theorem Bhatia Jain Lim
17 site:arxiv.org state discrimination fidelity coherence geometric quantum Gram matrix ensemble closest incoherent state pure minimum error Spehner
18 site:arxiv.org state discrimination post measurement information side information Carmeli optimal quantum auxiliary ensemble upper bound
~~~
