# 43M · Can integrated physical energies replace a pointwise gate bound?

30 December 2026 UTC · [Source 9152ae5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9152ae5dea5385e0cc901355be27a3b927b03702) · [Plan](../RESEARCH_PLAN.md)

## Screen

Continue [43L](foldbound-proof.md) with the same count distribution, degree $d$, cost excess $\Delta$ and smooth matrix controls. Replace the maximum sensitivity with integrated squared speeds of the template and the actual folded gate. Keep the energy units and the number of species fixed. Try to remove each energy measurement separately, even for smooth orientation-preserving phase changes. Do not replace a finite-energy condition by an implicit bound on the highest occupied harmonic.

* [Aleksandrov, Peller, Potapov and Sukochev, Theorem 9.1](https://arxiv.org/pdf/1008.1638#page=24), manuscript, prove a Schatten $p/\alpha$ estimate for Hölder functions of normal operators under Schatten $p$ perturbations. At $p=2,\alpha=1/2$ the mechanism for the quarter power of cost is already present. [Peller, Theorem 4.1](https://arxiv.org/pdf/2402.09853#page=10) relates Hankel Schatten classes to symbol regularity. Seek a direct estimate with an explicit constant for **count probabilities**, including ordered templates.
* [Abanov and Ivanov, §III B after Eq. (10)](https://arxiv.org/pdf/0902.4151#page=5), [published 2009](https://doi.org/10.1103/PhysRevB.79.205315), give the independent-event structure in charge transfer. We count crossings from an entirely occupied sector and compare Bernoulli parameters after sorting. [43L](foldbound-protocol.md) reviews spectral perturbation methods and nonuniform degree stability.
* [Florincescu and Martin, Theorems 1–3](https://arxiv.org/pdf/2305.12438#page=5), manuscript, discuss conformal energy and distortion of boundary homeomorphisms. Check definitions before transferring claims. A mere bounded integrated cost is different from a common bound on local distortion. Look for pulse concentration and changes of Möbius frame. Public sources and indexed results, incomplete citation coverage. No originality inference.

## Comparison

1. Seek uniform continuity in $\Delta$ with explicit dependence on both energies. Check that the dimensions of occupied sectors are unbounded and that a change of orbital basis can invalidate frequency-specific bounds. Try a step with a shrinking transition, an analytic map concentrating a small region, and fixed action. If an example needs diverging energy on one side, exhibit the actual scaling. Separate failure of a proof from a proved failure of continuity.
2. Independent computations for one fixed axis by current variances and the Slater formula, plus a noncommuting example with full count distributions. Vary Fourier grid and occupation cutoffs separately. Target $10^{-7}$ for resolved finite comparisons. For a scale outside direct resolution, use an explicit integral bound or exact Fourier sums and mark any purely analytic limit. Check a held-out negative distortion or a third winding and retain the failed method.
3. Calibrate at fixed dimensionless energies in units of the ring spacing. For a finite alternative with one bounded energy and determinable nonzero contrast use a single blank test, one-sided size and miss each .01, systematic error under a tenth of contrast. Explain which measured energies and clock bandwidth would be needed to apply any uniform guarantee.

## Queries

~~~text
1 site:arxiv.org Aleksandrov Peller perturbations normal operators Holder continuous unitary weak Schatten ideal singular values functions of operators inequality
2 site:arxiv.org Mirsky inequality compact Hilbert Schmidt weak Schatten ideals singular values unitarily invariant norm perturbation Ky Fan
3 site:arxiv.org Hankel operator weighted Fourier energy Schatten Besov singular values smoothness 1 Sobolev weighted sums Adamyan Arov Krein Peller
4 site:arxiv.org quasisymmetric iff composition homogeneous H1/2 bounded circle homeomorphisms Nag Sullivan conformal invariance universal Teichmuller space
5 site:arxiv.org critical fractional Sobolev energy quasisymmetric homeomorphisms H1/2 trace near conformal distortion composition energy blow up circle
6 site:arxiv.org Blaschke product bubble stability circle degree half harmonic maps conformal invariance composition concentration defect
7 site:arxiv.org energy constrained continuity bounds fermion full counting statistics projection determinants Slater number Gaussian channel Schatten estimates
8 site:arxiv.org 'Hoffman-Wielandt' Mirsky singular values inequality Frobenius norms singular values sorted
9 site:arxiv.org Nag Sullivan H1/2 circle quasisymmetric bounded pullback operator Weil Petersson
10 site:arxiv.org fermion full counting statistics product independent Bernoulli probabilities noninteracting fermions Abanov Ivanov
~~~
## Numerical settings selected before propagation

For the primary comparison choose one winding with $B=M_a(e^{-i\psi(t)})$, $M_a(z)=(z-a)/(1-az)$, $a=.90$, $\psi(t)=t+.25(\sin 2t-2\sin t)$. Use a spin rotation of angle $2\Re M_a^{-1}(z)$ and compare the full blank frequency to an undeformed copy. Check a held-out coefficient $-.10$ and a perpendicular second rotation at identical amplitude. The complementary thin-step limit uses an analytic estimate. Test the energy bound on both the primary profiles and a low-strength family at fixed bandwidth.
