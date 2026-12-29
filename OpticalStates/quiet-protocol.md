# 40Z · Does a perfectly distinguishable signal need a specified transfer?

29 December 2026 UTC · [Source 3bd7426](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3bd742609bdd6f42d53e6e658aeb7e5e47ea44b9) · [Plan](../RESEARCH_PLAN.md)

## Prior screen

[40Y](chargecost.md) imposed a mean of one unit of charge and one source direction. Remove both. On the same finite-spacing filled ring, require a pure output of a smooth $SU(m)$ multiplication loop to be distinguishable from the undriven reference. Minimize its integrated squared speed. Classify all equality states, including imperfect discrimination. Is the transferred particle in a definite channel pair up to a change of basis fixed before the measurement? Does this hold approximately, and does an observer with only the named receiver ports see the signal?

* [40Y screen](chargecost-protocol.md) includes the loop moment map, earlier optimal pumps, fermion realization and the relation to charged states of a compact boson. [Abanov and Ivanov, §III B, factorization after Eq. (10)](https://arxiv.org/pdf/0902.4151#page=5) treat independent events in non-interacting transport. [Minimal excitations, Appendix C](https://arxiv.org/pdf/1606.01122#page=7) and [32O](../Receivers/leviton-proof.md) separate particles from holes. A sharp energy gap bounding the nonvacuum weight is elementary prior work. It does not on its own determine the direction or the coherence of the first excited wave.
* [Barnett and Croke, Eq. (12)](https://arxiv.org/pdf/0810.1970#page=6) give the Helstrom formula for two pure states. The squared vacuum overlap and an optimal binary error differ. [Fidelity witnesses for fermionic quantum simulations, discussion of mismatch, Eqs. (85)–(88)](https://arxiv.org/pdf/1703.03152#page=11) and [the one-body witness in Appendix D](https://arxiv.org/pdf/2004.04174#page=17) concern verifying prepared states against targets. The target direction here must itself emerge from the drive.
* [Baur and Draisma, discussion immediately before the proof of Theorem 1.1 for the special linear algebra](https://arxiv.org/pdf/math/0312370#page=4) identify the rank-one traceless orbit. Plücker relations for Slater minors, unitary channel rotations and projecting to a fixed excitation energy are standard. Check directly what their combination implies on the filled ring. In particular do not assume a general first excited state is a single charged direction.
* Also screened quantitative pump stability, coherent loop states, independent electron pairs, optical discrimination against vacuum and the more general question of optimizing the near-minimal 40Y error. We prioritize removing the prescribed mean over refining a constant. Public manuscripts and selected abstracts, incomplete forward and backward coverage. No priority inference.

## Fixed comparison

1. Fix $m\ge2$, total relative number zero and half-step ladders. Compare ordinary Slater evolution, general states with the same gap, a classical wave and a single bosonic mode. Use $p=1-|\langle F|\Psi\rangle|^2$ for the probability of departing from the entire reference. For pure outputs it fixes unrestricted binary distinguishability. Ask for a cost bound at each $p$, exact equality directions and an approximate bound uniform in the pulse at fixed $m$. Check $m=3$, $p\ge.99$ and $E\le1.02$ for a squared overlap of at least .90 with **one** transfer between orthogonal directions. Try a non-Slater first excitation, classical mixtures and repeated uses as counterexamples.
2. Local observation. Use $m=3$, receiver span $e_1,e_2$, and perfect global discrimination at minimum cost. Compare transfer from $e_3$ to $e_1$ with orthogonal directions $(e_1-e_3)/\sqrt2$ and $(e_1+e_3)/\sqrt2$ for hole and particle. Primary score is the undisturbed filled configuration of the two receivers, irrespective of the source. Count holes too. No selection on the global reference result. Predeclare a midpoint contrast, .02 combined bias, Hoeffding one-sided size and miss below .01. Report any distinction between net charge, resolved occupations and full discrimination. Hold out an intermediate angle and a fourth mode.
3. Implement the actual Fourier evolution of occupied states with no input from the claimed equality form in the measurement. Compare finite determinants and exterior minors with independent frequency moments and a one-body projector calculation. Vary Fourier resolution and number of retained levels, with absolute error below $10^{-9}$ for well-resolved finite examples. Include perturbed loops of different bandwidths and monitor trace, purity, minor identities, near-optimal distance and at least one broken assumption. Sampling cannot establish the theorem.

## Queries

~~~text
1 site:arxiv.org stability optimal pumps strong bounds noise versus excess dissipation electron hole charge transport variance lower bound chiral deterministic single electron sources
2 site:arxiv.org Slater determinant energy overlap fidelity bound fixed expectation one body energy gap fermionic Gaussian state certification covariance matrix determinant occupations Fermi sea
3 site:arxiv.org stability convexity positive energy loop group sharp estimate moment map distance closest homogeneous extremal vector coherent states charge eigenvalue Plucker relation Hardy subspace
4 site:arxiv.org multi channel voltage pulses full counting statistics elementary events electron hole pairs fermionic Gaussian generalized binomial non interacting charge transport quantum pumps
5 site:arxiv.org fermionic Gaussian witness Slater energy excitation fidelity lower bound probabilities joint occupations mode fidelity overlaps fermionic linear optics theorem
6 site:arxiv.org Birkhoff factorization affine Grassmannian loop group vacuum matrix coefficient tau function Toeplitz determinant root subgroup coordinates Pickrell energy root triangular formulas compact
7 site:arxiv.org vacuum persistence amplitude energy minimum orthogonality fermion scattering loops Hardy group charge winding orthogonal Slater coherent states loop groups deterministic excitation
8 site:arxiv.org channel discrimination vacuum optical communication on off mean energy minimum photons vacuum overlap Helstrom Fock superposition quantum reading
9 site:arxiv.org single electron hole pair orthogonality Fermi sea quantum pumps optimal pulse single electron generation minimal heat minimum energy vacuum persistence non abelian scatterer
10 site:arxiv.org slater determinant Thouless theorem particle hole expansion canonical angles fermion gaussian excitation accurate rank one single excitation bound
11 site:arxiv.org coherent states energy minimizer loop group basic representation one particle coherent state fidelity vacuum weight one CFT SU(n) affine Grassmannian minimal rational curves root
12 site:arxiv.org bosonic vacuum discrimination minimum energy state constraint quantum Fisher energy witness 0 and 1 photon number vacuum population trace distance bound low photon
13 site:arxiv.org canonical angles entanglement fermion slater determinant decomposition occupied empty electron hole excitations full counting probability Klich two sets modes
14 site:arxiv.org minimal energy quantum pulse perfectly distinguishable from vacuum optical state photon counting single photon phase coherent zero error communication vacuum
15 site:arxiv.org bosonization trace current SU(N) 1 affine grassmannian first conformal weight minimal nilpotent orbit rank one traceless matrix representation
16 site:arxiv.org minimal nilpotent orbit sln traceless rank one matrix nilpotent Lie algebra highest root minimal adjoint
~~~
