# 50Y · Can one measurement cover every direction?

30 December 2026 UTC · [Source 8f87207](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8f87207d23a891892e1e324bf019bee994e95fe8) · [Plan](../RESEARCH_PLAN.md)

## Test

Keep the single photon and reference of [50X](signspace.md). A direction is any real unit vector in $d$ calibrated signal modes, then any complex unit vector in the same modes. The sign is fair. Permit a classical record of a continuous measurement and ask for worst-direction success, the uniform-prior optimum and the infimum over finite priors. For a plane also compute the exact optimum for $m$ equally spaced lines. Count information in the record and hardware modes. Compare with reading both components of a single phase mode. Test whether a Haar-random choice of passive network with a finite output record **given that choice** suffices.

## Prior results

[Uola et al., Prop. 1 and Eq. 15](https://arxiv.org/pdf/1604.08724#page=7), [PRA 94, 022109](https://doi.org/10.1103/PhysRevA.94.022109) already have the planar signed-sum constant for joint measurability and steering. [Andrejic and Kunjwal](https://doi.org/10.1103/PhysRevResearch.2.043147) examine planar qubit compatibility. [Matthews, Wehner and Winter](https://doi.org/10.1007/s00220-009-0890-5) study distinguishability via restricted measurement families including isotropic measurements. [Ha, Kim and Kwon, Theorem 1](https://arxiv.org/pdf/2109.03581#page=8) ([published](https://doi.org/10.1007/s11128-022-03414-y)) consider two binary qubit subensembles and delayed information. [50X](signspace-protocol.md) covers perfect retrodiction. The comparison here involves a common reference plus a whole signal sphere, and distinguishes a real mode plane from one complex mode. The search is partial, with no priority claim for the spherical average or planar factor.

## Numerical agreement

Integrate independently to $10^{-9}$ using the projected coordinate law, finite sign enumeration for $m=2$ through 12, and compare with the general optimization on small sets to $10^{-7}$. Propagate actual states through randomized orthonormal bases and both interference ports. Fix seed 5032, 20,000 draws per case, use the conditional success per draw, report sampling standard errors and flag errors above six standard errors plus $10^{-9}$. Include the large-dimension limit, one-dimensional exceptions and a deliberately forgotten reference phase. No hardware observation.

## Queries

~~~text
1 mean king problem probabilistic strategies optimal continuous qubit bases retrodiction Bloch sphere axes postmeasurement information probability qubits encoding directions prior measurement
2 site:arxiv.org postmeasurement information random spin directions uniform Haar sphere guessing bit optimal mean king problem average probability retrodiction mean king
3 site:arxiv.org zonoids real Grothendieck optimal sign rounding quantum state discrimination spherical directions Gaussian constant sphere trace norm signs fidelity cut polytope
4 site:arxiv.org optimal joint measurement all spins circle qubit visibility finite coplanar observables sin pi 2N joint measurability threshold post measurement information
5 site:arxiv.org average absolute inner product sphere real complex vectors uniform gamma state estimation random hyperplane POVM quantum measurement one photon phase guessing
6 site:arxiv.org optimal approximate retrodiction continuous mean king problem post-measurement information finite axes antipodal qubit random basis Haar 2026
7 site:arxiv.org equally spaced qubit equatorial measurements joint measurability 1 N sin planar symmetric observables Yu Liang Spekkens Andrejic
8 site:arxiv.org spherical mean width sign constant real complex Haar sphere absolute gaussian vector one-design distinguishability norm Matthews Wehner Winter measurements
9 site:arxiv.org postmeasurement information discrimination prior guessing Poincare sphere qubit fixed pure states random directions universal state measurement estimation
10 site:arxiv.org absolute component of random unit vector real sphere Gamma length mean cosine spherical random projection constant Grothendieck semidefinite rounding Briët
~~~
