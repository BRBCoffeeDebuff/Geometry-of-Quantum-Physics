# 64P · Can four mixer settings force a quadratic detector response?

31 December 2026 UTC · [Source 8d8099be](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8d8099be9942780f429738e93e4ecbdf041bdc2d) · [Plan](../RESEARCH_PLAN.md)

## Scope and originality

Take two coherent modes. Require only a continuous nonnegative mean for a fixed recorded event, zero on blank and blind to common phase. No attenuation law, calibrated quadratic color masses, density-matrix averaging, clock covariance or response bound assumed. Test equality of summed means across a balanced output mixer after splitting a single input into two arms. One phase device gives relative phase $2\delta$ with $\cos\delta=1/3$. Compare one and two traversals, at each aligning either mode. Require the identities for **all input fields** and the same local detector functional at each exit. Test whether this forces the two-mode positive quadratic form, and hence the joint visibility rule of [64O](beatlabel.md) when clock covariance is added.

* [Caves, Fuchs, Manne and Renes, §IV, Eq. (4.13) and following paragraph](https://arxiv.org/pdf/quant-ph/0306179#page=7), [Foundations of Physics](https://doi.org/10.1023/B:FOOP.0000019581.00318.a5), obtain the qubit rule by removing higher angular harmonics with rotated trines. There the sum is normalized on a family of generalized measurements. Here the two arms have linked amplitudes and the field need not be normalized. [Rotation boxes, Lemma 2](https://arxiv.org/pdf/2312.09278#page=8), [Communications in Mathematical Physics](https://doi.org/10.1007/s00220-024-05123-2), and [45A](../OpticalStates/fourcopies-proof.md) are precedents for Fourier constraints. The latter starts with disjoint-path additivity and an extra substitution law.
* [Pellonpää, Eq. (1)](https://arxiv.org/pdf/quant-ph/0108105#page=3), [Journal of Mathematical Physics](https://doi.org/10.1063/1.1446663), already gives the covariant clock once positive operator measurements are assumed. Take the resulting compatibility inequality as prior per [64O](beatlabel-protocol.md). Search included prior derivations and later variants in optics, generalized measurements and functional equations. Accessible texts and indexed excerpts only. No priority inferred.

## Design before calculation

Use independent complex propagation through two balanced couplers. Generate random positive quadratic response matrices, a common-phase-sensitive real quadratic detector, a fourth-power intensity response and a possible one-pass counterexample with an interference coefficient periodic in the logarithm of the amplitude ratio. Also test the half-angle $\pi/3$ for aliasing. Require agreement with analytical open and closed responses to $10^{-10}$ in their applicable cases. Check harmonic restrictions with exact integers over a finite range. Seek explicit necessity and counterexamples, not a numerical fit to a finite sample.

For a primary test, equal amplitudes at unit total, align red after two traversals, center relative input phase to cancel the midpoint phase modulo $2\pi$ with positive transmitted ratio. The alternative reports the plus result with mean $F=(a^2+b^2+2K ab\cos\phi)/2$ where $K=.8\cos(2\pi\log(b/a)/\log3)$ with vanishing cross term at either zero. Use the output intensity as branch weight for a simulated single record. Compare a constant $K=.8$ and 5,000 independent launches per configuration. Seed 64016. Reject balance for absolute difference above .08 allowing .02 combined bias including missed and invalid trials. The extra numerical sweeps are diagnostics.

## Search log

~~~text
site:arxiv.org derivation Born rule probabilities optical superposition complex amplitude norm additive interferometer functional equation two settings beam splitter phase
site:arxiv.org Gleason theorem two dimensional Hilbert space qubit finite number devices interferometry phase covariance beam splitters quadratic measurement
site:arxiv.org "two frequencies" phase covariant observables single photon compatibility complementarity timing energy harmonic measurement
site:arxiv.org "phase observables" covariance matrix phase shift no phase POVM assumptions optical derivation probability distribution
site:arxiv.org rotation boxes two level systems Fourier frequencies reconstruct quantum measurements black box nonquantum phase dichotomic 2026
site:arxiv.org cosine rational angle Niven theorem Chebyshev polynomial rational roots discrete scale invariance periods incommensurable Fourier functional equation
site:arxiv.org generalized Gleason theorem one qubit frame function three outcome trine POVM restricted measurement sphere harmonic Busch Caves Fuchs Manne Renes
site:arxiv.org deriving Born rule "interferometers" consistency condition detector Dalton Caticha amplitudes quadratic detector response linear optical losses
site:arxiv.org restricted Gleason frame functions two qubit trine trines spherical harmonics qubit "Gleason" mixtures generalized 2026
site:arxiv.org single particle multiport interferometer axioms probability context independence quadratic functional classical light derivation Gleason projective
site:arxiv.org "operational" "Born rule" interference detector response splitting probability non-linear lossless beam splitter optics 2025
~~~
