# 43C · Can two currents share a sharp energy budget and still interact?

30 December 2026 UTC · [Source 79386f1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/79386f1e4a846550045e9bd3c941d6f6a871fb18) · [Plan](../RESEARCH_PLAN.md)

## Screen

[43B](meanpower-proof.md) concerned one field. Now assume disjoint-support locality for every pair and the summed energy bound on all components, allowing a time-dependent analysis axis. Fix the vacuum two-point matrix to be a multiple of the identity and require Gaussian vacuum correlations for each constant direction separately. Test independence with two overlapping drives, allowing both signs and rotations of the measured axes. Do not assume the observed components exhaust the algebra.

* [Kukhtina and Rehren, §2](https://arxiv.org/pdf/1105.2963#page=3), [published article](https://doi.org/10.1142/S0217751X11053985), give the conformal commutator rules including the dimension-one Lie algebra. [40Y](chargecost-protocol.md) gives references for free-fermion currents, loop energy and optimal pumps, including [Avron et al., Eq. (4)](https://arxiv.org/pdf/math-ph/0105011#page=2). Use the standard level-one spin currents as an alternative to two independent free fields. Gaussian restrictions to individual abelian directions and the Lie bracket are prior structure.
* [Panebianco, Theorems 14 and 16, Eq. (32)](https://arxiv.org/pdf/2011.10491#page=9), [published article](https://doi.org/10.1007/s00220-021-04170-3), gives the transformation of currents and stress energy by a loop, and the vacuum excitation integral. [Janssens and Neeb, Lemma 5.12, Eq. (45)](https://arxiv.org/pdf/2108.03501#page=39) in the manuscript gives the energy estimate for a derivative commuting with its primitive. Check the **full vector** bound on a line, including noncommuting test directions, global holonomy, and its optimal constant. Do not infer it by summing individual inequalities.
* The four-drive return is a group commutator, a standard echo idea. Compare [the kicked-top study](https://arxiv.org/abs/2011.04641) for the broader use of echoes and out-of-time-order correlations. Use the [filled reference and crossing calculation](chargecost-proof.md) for a physically specified two-ladder example. Indexed material and public versions, including prior sources in 40Y and 42Z. Incomplete citation coverage. The narrow comparison is a joint power limit, all fixed axes and a two-axis echo. No priority inference.

## Comparison frozen before calculation

1. Use Hermitian generators $\sigma_a/2$ of $SU(2)$ with two complex chiral fermions, full line for the theorem, ring for Fourier checks. Match one-axis normalization exactly to independent Gaussian currents. Try to violate the **sum** energy budget on arbitrary states, including superpositions, via compact drives with nontrivial holonomy. Check whether coherent drives saturate. If only a looser bound works, report that.
2. Apply the group commutator of a cosine-axis drive $X$ and a $\pi$ rotation $Y$ constant over its support. The two drives are exponentials of the currents themselves. Use the unrestricted reference probability with the entire filled sea as blank. The commuting pair and classical additive waves return exactly. Derive the alternative before running the simulation. On the ring take $f=\cos t$ with peak angle 1 for $X$, and $Y$ uniform. Check fixed axes, the same axis, inverse cancellation and sign reversal. Hold out $\cos 2t+.3\sin 3t$ and a rotated orthonormal frame. Check a half angle separately. Test the penalty for counting both edges in a finite determinant.
3. Propagate occupied modes with actual two-by-two drives, compare a one-edge determinant to the analytic Gaussian limit where applicable and check energy both from level crossings and the time derivative. Refine retained levels and Fourier points separately. Require differences under $10^{-9}$ when resolved. Deliberately omit one inverse or change a gain. The experimental score is the unconditional blank count for one fixed primary sequence. Report a midpoint decision, .02 total probability bias per model, one-sided size and miss .01, independently verified transfer and dark records. Distinguish testing field independence from testing quantum mechanics.

## Queries

~~~text
1 SU(2) Kac Moody current expectation square energy inequality gauge transformation positive energy loop group stress tensor relative entropy coherent states
2 site:arxiv.org Kac Moody loop groups conjugation stress tensor energy Panebianco relative entropy gauge transformation cocycle currents diffeomorphisms
3 positive energy representation Banach Lie groups gauge algebra Janssens Neeb Kac Moody bound energy momentum set currents Lie algebra L2
4 chiral current Kac Moody su(2) Gaussian each component non-Gaussian joint three point vacuum moments current algebra fermions
5 site:arxiv.org affine Kac Moody currents three point fourth correlation vacuum non-abelian free fermion Ward identity
6 site:arxiv.org energy bounds gauge Lie algebra positive energy estimates Cauchy Schwarz Janssens Neeb L2 loop algebra positive representations
7 abelian projections one current gaussian non-abelian higher correlation function Gaussian currents Kukhtina Rehren current model quantum field theory chiral
8 nonabelian group commutator echo gauge pulses current algebra SU(2) vacuum loop Loschmidt echo noncommuting quadrature probe kick commutator OTOC
9 site:arxiv.org 'Positive energy representations of gauge groups' localization Janssens Neeb memoirs AMS sequel ground state line
9 site:arxiv.org loop group QNEC Panebianco energy cocycle local currents
10 site:arxiv.org fermion determinant full counting statistics 1D non abelian scattering energy dissipation Avron optimal quantum pumps charge
11 site:arxiv.org chiral multi channel fermions time dependent scattering dissipated energy matrix adiabatic charge currents optimal pump
~~~
