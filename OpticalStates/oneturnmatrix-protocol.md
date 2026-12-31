# 57R · What does one turn of a mixing surface actually quantize?

31 December 2026 UTC · [Source 0ce83e0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0ce83e0afb8006c4be087b118bb0d189854b836b) · [Plan](../RESEARCH_PLAN.md)

## Claim and scope before calculation

Consider a smooth time history of unitary matrices $U:S^1\to U(m)$ with determinant winding one. For its unconstrained harmonic filling set $F=\sum_n |n|\|U_n\|_F^2$ and for named channels read the diagonal of $A=\sum_n n U_n U_n^\dagger$. Normalize the signed circulation and the minimum filling cost to one by this choice of units. Ask whether near minimality forces a single output direction, with a bound independent of channel count, bandwidth and time reparametrization by disk automorphisms. Does a classical reading of that same surface supply one whole payment in a named channel? Check the comparison with the free filled fermion edge and identify the first physical scale input.

## Prior work and what remains

* [Deng, Sun & Wei, Adv. Math. (2023)](https://www.sciencedirect.com/science/article/pii/S0001870823001226), [manuscript Theorems 1.3–1.4 and Eq. 1.8](https://arxiv.org/pdf/2107.08521#page=4) bound the error to a scalar Möbius map at degree one and exhibit failure at degree two. Check the role of a zero in the harmonic extension. Our target is a matrix and a channel-resolved bound. [Alpay, Jorgensen & Lewkowicz, Opuscula Math. (2016)](https://opuscula.agh.edu.pl/archives/vol-36-2016/vol-6/1/), [Theorem 3.1, Eq. 3.4](https://arxiv.org/pdf/1410.0283#page=10) give rational para-unitary factorizations. A single rank-one Blaschke factor is established mathematics.
* [Keeling, Klich & Levitov, PRL (2006), Eq. 8](https://arxiv.org/pdf/cond-mat/0604017#page=3) give the rank-one crossing of the filled edge. [Avron et al., PRL (2001), following Eq. 8](https://arxiv.org/pdf/math-ph/0105011#page=2) require diagonal energy shift at all times for their noiseless optimum. That is a different optimization. [Later tight-binding work](https://arxiv.org/abs/2609.07820) checked at abstract level.
* Internal [32O](../Receivers/leviton-proof.md) treats one channel, [40Y](chargecost-proof.md) a fixed clock, [41A](onepole-proof.md) and [41C](almost-proof.md) the determinant-one pair sector. [43L](foldbound-proof.md) repairs scalar multiplication for restricted counts. Here we try a direct matrix stability estimate at **nonzero net winding** without Slater statistics before comparing the filled edge. Trace convention here gives twice the cost in 41A.
* Literature and reference searches through 31 December 2026 UTC, public texts and selected abstracts only. Some searches returned no matches. Neither priority nor independent validation is implied.

## Predeclared checks

For a candidate estimate, test a 70/30 splitter first. Compare smooth distorted scalar clocks, one added opposite-frequency pair of channels and a time-dependent rotation of the active direction. Retain zero winding, two turns, reversing orientation and a real rescaling as controls. Hold out a complex displaced clock and a higher-dimensional mixer. Check Fourier sums against direct boundary derivatives and an independent finite filled-level projector. Refine the angular mesh or occupied depth until deviations below $10^{-8}$ for the stated smooth drives. Separate deterministic errors from counting uncertainty. If a named port can receive a fractional amount, state whether the mean and the single record can be distinguished, with conservative loss accounting and no substitution of a photocount for continuous action.

## Queries

~~~text
1 quantitative stability degree one half harmonic maps unitary group matrix valued circle Dirichlet energy Blaschke Potapov near minimizers U(n)
2 site:arxiv.org sharp stability degree one half harmonic maps S1 degree conformal harmonic extension energy Blaschke loss constant
3 site:arxiv.org rigidity H 1/2 loop U(n) unitary group degree one half harmonic map energy quantitative stability to Blaschke Potapov matrix
4 site:arxiv.org loop group minimal energy half-harmonic matrix circle unitary group Grassmannian finite rank Hankel rational functions
5 site:arxiv.org quantum pumps matrix scattering winding one minimal excitation state multichannel Fermi leviton spin degree one single electron probability
6 site:arxiv.org stability of optimal quantum pumps winding dissipation counting statistics minimal excitations fermionic channel probabilities matrix multiplication
7 site:arxiv.org Blaschke Potapov determinant degree 1 factorization rational unitary determinant winding number loop rank projection
8 site:arxiv.org quantitative stability degree one matrix valued half harmonic maps Blaschke Potapov unitary half wave maps stability 2026
9 Deng Sun Wei Non-degeneracy quantitative stability half harmonic maps from R to S published degree one estimate 2025 2026 constant improved stability
10 site:arxiv.org U(n) matrix-valued 'half-harmonic' maps unitary group energy minimal maps free boundary harmonic discs determinant circle Potapov stability
11 site:arxiv.org 'optimal pumps' 'counting' minimal noise energy dissipation theory time dependent scattering channels full counting statistics charge holes Lorentzian 2026
12 site:arxiv.org minimal excitations single electron fractionalization coherent unitary mixing entanglement particle hole optimal quantum pumps noiseless levitons upper bound excitation energy
13 Blaschke Potapov transfer function characterization para unitary rational functions rectangular case DOI Alpay Jorgensen Lewkowicz
14 'half-harmonic maps' 'quantitative stability' degree one sharp constant Deng Sun Wei harmonic zero 2025 2026 half Laplacian S1 H1/2 maps optimal constant
15 site:arxiv.org nondegeneracy stability quantitative half harmonic maps degree one sharper constant stability inequality Mobius degree 1 Blaschke product 2025 2026
16 site:arxiv.org non-Abelian scattering single electron Lorentzian minimal excitation states pulse electron pumping rank-one matrix scattering non-stationary currents 2025 2026
~~~
