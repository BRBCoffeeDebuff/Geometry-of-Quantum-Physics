# 77B · Can fresh pairs of waves rule out fast rotation even when phase readings wrap?

1 January 2027 UTC · [Source ced8a888](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ced8a888fe1047d72396bd82865c5490440ea6a0) · [Plan](../RESEARCH_PLAN.md)

## Claim to check

Assume a smooth canonical, action preserving two-mode device, with a rigid rotation of the relative sphere at each total. At a single chosen total ask whether the local angular speed with respect to total action can be bounded by recombining waves a finite distance apart. Test a fixed device chosen before sampling. Try fixed axes, fresh isotropic pairs, digital support, a map missing the canonical phase and a narrow change between tested totals.

## Closest ingredients

* [77A screen](twoderivatives-protocol.md) and [generalized Wigner–Smith matrix, Eqs. (1)–(3)](https://arxiv.org/pdf/1703.07250#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.119.033903). The conjugate generator and geometric lift are prior work. Here the parameter is total action of the same canonical coordinates. We seek a finite comparison with no independent matrix derivative measurement.
* The isotropic pair factor is old. See Debye, Ann. Phys. 46, 809 (1915), cited at [ref. 2](https://arxiv.org/pdf/1011.2080#page=6), [Eqs. (1), (16)](https://arxiv.org/pdf/1011.2080#page=3) in [JCP](https://doi.org/10.1063/1.3502683). Compare [Schellekens and Jacques, §2 immediately before Prop. 1 and §3](https://arxiv.org/pdf/2004.06560#page=6), [Information and Inference](https://doi.org/10.1093/imaiai/iaab008) for random Fourier features and periodic comparisons. The uniform approximation result there uses a compact set. Here ask for a pointwise risk bound for a fixed but unbounded speed.
* [Nielsen, Eqs. (1)–(2)](https://arxiv.org/pdf/quant-ph/0205035), [Phys. Lett. A](https://doi.org/10.1016/S0375-9601%2802%2901272-0) averages state fidelity over pure states. Any common phase on a given output drops out there. We need a phase comparison of **two** launches. Indexed and open material only. No claim of priority.

## Decision fixed before the calculation

Separate Bloch vectors by a right angle. Draw independent uniform orientations. Measure the principal phase of the output overlap relative to the input overlap. Reserve $N=1.5$, 32 pairs, require at least 29 absolute readings at most .02 radian to exclude a local Bloch speed at least $.06\sqrt2/N$ per unit action. Allow .01 radian absolute phase bias/error on good pairs, .02 independent bad-pair probability, .01 total variation departure from the ideal orientation law and .001 joint calibration failure. Keep losses as failures to qualify. Seek at most .001 sampling risk and .95 power at zero. All other settings diagnostic. Check finite precision limitations honestly.

Compute a noncommuting example by integrating the full complex Hamiltonian equations, compare the phase to a separately differenced rotation and the wrapped-angle distribution to the isotropic integral. Refine time stepping and direction sampling separately. Target phase error below $10^{-6}$ radian in the smooth example and kernel agreement within .01 at the largest random sample. Seed 77002.

## Search log

~~~text
canonical symplectic maps U(1) equivariant nonlinear unitary power dependent common phase lift moment map rigid projective Hamiltonian optical coupler
generalized Wigner Smith operator nonlinear intensity scattering sensitivity optical phase derivative wavefront input power
two random spinors overlap visibility sinc isotropic directions Haar random interferometry SU(2) rotation estimation expectation qubit
projected uniform sphere characteristic function sinc phase alias random projection norm distance modulo universal quantized embedding
randomized benchmarking qubit coherent error gate fidelity random input pair overlap fixed angle measurement average phase
Debye scattering equation orientational average sinc random reciprocal vector pair powder average interference original formula
Debye scattering equation isotropic angular average sinc qr powder equation 1915 pdf site:arxiv.org
Jacques Schellekens quantized random projections periodic distance mapping universal embedding Boufounos arxiv kernel
randomized benchmarking average gate fidelity single qubit average gate fidelity formula Nielsen 2002 arxiv
scattering matrix derivative generalized wigner smith unitary parameter nonlinear light transmission multimode fibre nonlinear arxiv
site:arxiv.org Debye scattering powder average spherical distribution Debye 1915 sinc exact formula pairwise
phase unwrapping optical heterodyne modulo random frequency projection ambiguous number theory finite set Diophantine approximation
~~~
