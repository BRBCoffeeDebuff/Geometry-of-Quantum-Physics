# 43H · Can separate current bounds control words of every length?

30 December 2026 UTC · [Source 9eceb44](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9eceb441c409219baaaba931ff93d9b960c0d35e) · [Plan](../RESEARCH_PLAN.md)

## Question and comparison with prior work

Start in a joint local chiral theory with the unique positive-energy vacuum, translations and common tempered polynomial domain of [42Z](shortcomm-proof.md). Suppose only that **each measured component separately** has the central current self commutator. Do not assume the mixed law. This includes the conclusion for each individual component from 43B with the energy budget on its own through length two. Can all simultaneous dilations of any fixed vacuum word be bounded in norm? If yes, remove the stronger assumption of [43G](maxpair-proof.md). Check the zero-frequency problem explicitly.

* [Carpi and Tomassini](https://doi.org/10.1007/s11005-023-01682-y), published 2023, [Proposition 3.6](https://arxiv.org/pdf/2303.14097#page=8), bound weight-one modes in a simple unitary vertex operator algebra. [Carpi, Tanimoto and Weiner, Prop. 3.1](meanpower-protocol.md) and its references treat circle energy bounds. These start with a conformal grading. Here only translations on a line are given. No zero Fourier mode on a circle is assumed to annihilate arbitrary states.
* [Dybalski](https://doi.org/10.1007/s00220-010-1091-y), published 2010, [Thm. 6.1](https://arxiv.org/pdf/0912.2013#page=20) quotes Buchholz's estimate for bounded, almost local, energy-decreasing operators. [Alazzawi and Dybalski, Eq. (3.4)](https://arxiv.org/pdf/1509.03997#page=10) use Arveson spectral transfer. Compare the direct word argument in [43B](meanpower-proof.md). Energy lowering and fixed-oscillator estimates are prior ideas. The issue is the uniform line bound for **mixed words**, without a common Fock representation or energy projections on an unbounded domain.
* Searched harmonic-oscillator, infrared, positive-energy representation and current literature. Public versions and indexed results, partial citation chains. No priority inference.

## Fixed failure tests

1. Split a real pulse into frequency shells. Treat a positive-frequency annihilator using only the self commutator and the finite lowering range. Check arbitrarily soft shells, a pulse with nonzero integral and possible zero-frequency contacts on excited states. A proof using a frequency hole, exact dilation invariance or a joint free field as input fails. Locate the step requiring mutual locality.
2. In a finite oscillator example compress the quadrature to all occupation states below an energy limit on the input only. Compare its operator norm to the proposed shell estimate and to direct singular values. Hold out two incommensurate frequencies. Refine shell energy and occupation separately. Test a broken lower cutoff and a component with invisible zero-frequency weight. Check the predicted soft-band tail for a nonzero-area Gaussian and a derivative by independent integration to $10^{-8}$ or better.
3. State what remains of [43G's apparatus](maxpair-check.md) if the strengthening can be removed. No new statistical endpoint test unless a distinct record is predicted. Check whether the new control also classifies higher brackets. Leave any infinite-dimensional or uniqueness inference without proof explicitly open.

## Queries

~~~text
1 site:arxiv.org annihilation operator energy bound low frequencies massless boson Hamiltonian dGamma Cauchy Schwarz square root infrared cutoff field estimates
2 site:arxiv.org Heisenberg current U(1) positive energy representations translation line ground state infrared zero mode energy bounds spectrum
3 site:arxiv.org spectral transfer Buchholz energy decreasing operator particle weights annihilation operators bound vacuum energy interval compact Arveson
4 site:arxiv.org energy bounds lowest weight chiral free current norms bosonic modes polynomial local energy bounds primary Heisenberg
5 site:arxiv.org vertex algebra energy bounds stable under products generators simple unitary subalgebra energy bounds Carpi Tomassini
6 site:arxiv.org representation of canonical commutation relations abstract positive energy infravacua non Fock field positive energy generators Araki Yamagami
7 site:arxiv.org chiral U(1) current translation ground state Tanimoto continuum charge soliton coherent representation zero mode
~~~
