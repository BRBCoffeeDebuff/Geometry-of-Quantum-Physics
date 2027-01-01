# 80B · Does an analytic boundary change what a detector can distinguish?

1 January 2027 UTC · [Source fffdeca6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fffdeca61c4af298428b83d2263858e9dd710ceb) · [Plan](../RESEARCH_PLAN.md)

## Screen and scope

Keep [80A](latitude.md), require a real analytic sphere diffeomorphism and exactly two transverse crossings on an open band of terminal latitudes. Can one unequal first split give independent labels on that whole interval? If exact agreement fails, is there a positive gap at fixed resolution? Use only the two recorded labels, no internal state as observed data.

* Analytic rigidity itself is standard. See [Mityagin, Proposition 0](https://arxiv.org/pdf/1512.07276), the zero set of a nonzero real analytic function on a connected domain. Here only the one-variable identity principle along an analytic boundary is needed. For flows see [Kriegl and Michor, p. 52](https://www.mat.univie.ac.at/~michor/analytic.pdf#page=52) on the finite dimensional analytic flow input. These facts do not determine which side of an invariant curve a rotation takes to which.
* [Fellhauer, arXiv:1609.01940, Theorem 6.7](https://arxiv.org/pdf/1609.01940#page=14) gives uniform derivative approximation by multivariate Bernstein polynomials. Use it on an ambient extension of the Hamiltonian. Compare [arXiv:2610.13718 v2, Theorem 3](https://arxiv.org/pdf/2610.13718#page=4) on holomorphic approximation on cotangent bundles with special complexifications. Our aim is weaker and on the compact sphere. [ETDS, Proposition 2.20 in the preprint](https://arxiv.org/pdf/1611.06621#page=10) instead approximates block slides on tori off small exceptional sets.
* [80A](latitude-protocol.md) covers equal-area disc motion and exact interval overlaps. Searches included analytic arcs, constant angle chord problems, tomography, partial marginals and finite precision. No equivalent detector result found in the sampled material. Some sources and citations are preprints or excerpts only. No priority claim.

## Before computing

Test the distinction between continuum equality and finite accuracy. Conventional independent single-excitation launches and fresh classical thresholds both give AA rate qp. Require exact equality on an open interval in the rigidity question. A physical floor requires a strictly positive lower bound on the supremum of absolute joint rate errors over a fixed compact range. Either a violation of the exact exclusion or failure to keep the approximate analytic motion Hamiltonian would change the conclusion. Do not assume a uniform degree, derivative or response-time bound. No inference about more than two crossings.

As shape checks compare analytic elongated discs with rounded ends, q=.25 and held-out .37, range [.02,.98]. Increase end sharpness with parameters 8,16,32,64,128. Compute full window overlaps independently by adaptive integration and cumulative meshes, conserving total area. Require .0001 absolute agreement. Check a balanced hemisphere, a deliberately unequal rotated circular cap and the smooth compensated shape of 80A as controls. Include at least 150,000 sampled final sphere points per shape family, seed 80002, absolute joint tolerance .006. No optimization against draws. Keep the analytic approximation of actual Hamiltonian maps separate from the numerical shape illustration. Assess distinguishability by total variation with no data selection.

## Search log

~~~text
site:arxiv.org real analytic curve sphere rotation invariant latitude bands constant angular length cap sections equal area circle identity theorem symmetry analytic continuation Jordan curve
site:arxiv.org "analytic" curves "constant" angular chord equiangular flotation curves bicycle Gutkin floating body rotation symmetry chord fixed invariant torus
site:arxiv.org analytic curves rigid motions arc congruent segments constant angle at center same shape rotation invariant boundaries analytic Jordan curve analytic continuation circle sphere
site:arxiv.org "intersection" analytic curves infinitely many common points coincide regular embedded closed real analytic curve image surface identity principle
site:arxiv.org "analytic" real Jordan curves "coincide" infinitely many intersection analytic implicit function theorem identity uniqueness
site:arxiv.org "Hamiltonian diffeomorphisms" sphere real analytic approximation smooth Hamiltonian approximation polynomials spherical harmonics C-infinity symplectomorphisms
site:arxiv.org analytic Hamiltonian diffusion classical phase space sphere variable angle controller projector measurement finite resolution smooth density approximation protocol
site:arxiv.org area preserving sphere symplectic diffeomorphisms approximate polynomial Hamiltonians rotations shears density S2 analytic twist maps uniform approximants
site:arxiv.org normalized spherical polynomial kernel approximation C1 simultaneous derivatives approximation identity approximate smooth functions on sphere Jackson Bernstein kernel
site:arxiv.org equirepartition spherical measure caps conditional independence real analytic boundary latitude circular sections constant measure isotropic distribution zone sections tomographic reconstruction
site:arxiv.org finite precision impossibility quantum measurement analytic hidden variable sequential qubit projective measurement sphere deterministic response smooth analytic approximation memory
site:arxiv.org "analytic continuation" regular analytic curves image analytic parametrization uniqueness locally analytic arcs length Nestoridis
site:arxiv.org "identity principle" analytic real function vanishes open interval unique real analytic functions manifold identity theorem
site:arxiv.org "real analytic" Hamiltonian flow dependence on initial conditions analytic vector field theorem analytic continuation ODE
site:arxiv.org "analytic approximation" symplectic diffeomorphism analytic maps real analytic Moser compact symplectic manifolds sphere
site:arxiv.org "holomorphic approximation for Hamiltonian diffeomorphism groups" theorem compact symplectic manifold approximation
site:arxiv.org smooth approximation real analytic Hamiltonian flows Whitney approximation real-analytic functions polynomial Hamiltonian C^r theorem symplectic manifold approximation sphere
site:arxiv.org spherical convolution approximate identity positive zonal polynomial kernel probability (1+x)^n uniform convergence continuous sphere polynomials
site:arxiv.org finite jets polynomial approximation derivatives Bernstein convergence several variables smooth higher derivatives polynomial tensor product C2 approximation
site:arxiv.org analytic simple curve exactly twice lines through circular latitude rotation symmetry paired opposite sides constant chord angular separation floating domain
"A lemma on analytic curves" Osserman 1959 arcs equality continuation Theorem proof analytic image curve submanifolds pdf
site:arxiv.org real analytic zero set measure zero Mityagin identity theorem connected domain real analytic function proposition proof
"real analytic" "flow" "analytic" vector field analytic dependence initial data theorem ordinary differential equations lecture notes
site:arxiv.org smooth versus analytic curve at fixed latitude spherical strip symmetry circular projection tomography halfspace smooth exact section function sphere horizontal chords rigid analytical
~~~
