# 37T · Does a joined surface contain the optical phase?

29 December 2026 UTC · [Source 5c44cae](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5c44caeee3979cedd698fe2d082d9ce99f39f878) · [What simple joining gave](seam.md)

## Narrow claim

The positive form across a cut has an inverse-square kernel and a Laplace representation. Can the full complex optical pairing be recovered from this information? Distinguish reading it as a Euclidean two-point kernel with analytic continuation from reading only a real signed response at nonzero physical separations. Consider contact terms, a chosen direction of nonnegative frequency, locality of the imaginary part, and finite errors. Check whether merely continuing a translation of the cut acts on the right signal label.

## Closest established work

* [Chiral current models, §3.5 before Eq. 3.3](https://arxiv.org/pdf/1806.04967#page=12) give the positive-momentum pairing with $p^{2n-1}$ and its local symplectic form, in particular the standard $n=1$ current. [Relative entropy of coherent states on general CCR algebras, §4.1, Eqs. 4.4–4.5](https://arxiv.org/pdf/2012.14401#page=14) starts with exactly the real-line current and derivative pairing. [27V](../WaveHistory/window-proof.md) already uses this theory. The complex structure, current and positive-frequency continuation are established. Use preprint equation numbers.
* [37S Eq. 1](seam-proof.md#3-continuum-cross-term) gives the actual cross term with the normalization of [33G](../ActionScale/boundary-proof.md). [36H](clock-proof.md) uses a different symmetry argument. [37P](quarter-proof.md) needs a probability kernel. [29A literature](../LoopPhase/loop-protocol.md) already covers the displacement commutator, quantum and classical explanations, including [Pikovski et al. Eq. 4](https://arxiv.org/abs/1111.1979) and [Yin et al. Fig. 2](https://arxiv.org/abs/2303.17223). [37B](pairing-proof.md) fixes a signed pairing in a finite-mode operational problem with additional transformations.
* [Jaffe and Ritter, p. 8 and §2](https://arxiv.org/pdf/hep-th/0609003#page=8) address Euclidean reconstruction. The support-at-one-point theorem of distribution theory (Hörmander, Analysis of Linear Partial Differential Operators I, Thm. 2.3.4) and the identity theorem for holomorphic functions are standard. [The Causal Bootstrap, 2026 preprint Eqs. 1–2](https://arxiv.org/pdf/2605.20509#page=1) highlights the difference between exact and finite Euclidean data. Search included earlier and later work on Wick rotation, contact ambiguities, spectroscopy and current commutators. Some results accessible only through excerpts. No priority claim.
* Residual issue here is the operational implication for the particular temporal cost and the weaker problem of inferring the **missing diagonal** without accepting the full sheet on overlapping data. Do not claim a derivation of field quantization.

## Frozen comparison

1. Try to deduce the pairing under explicit translation, spectral and locality assumptions. Drop each in turn. Show the difference if only the separated real response is known. Test a positive multiple of the local energy as an additional cost, both spectral orientations and a high-frequency perturbation. Examine whether dilation symmetry helps. Check imaginary sign independently in the time domain. Show what the extra assumptions buy about probabilities and what they do not buy.
2. Use the unit tents of 37S at separation three half widths. For an illustrative control assume a calibrated projective displacement law with inner product in units of $a$ equal to the original isolated action. Compare the current with a positive-frequency completion after adding the field energy times one half-width to the cost. Primary is the signed quadrature fringe of the order commutator with an independently calibrated reference. Midpoint decision, .002 absolute bias in each predicted probability, .01 risk. Check whether a simpler measurement already distinguishes the two. Keep phase controls and held-out separated and overlapping inputs, a reversed sign and equality.
3. Verify using regularized analytic continuation, real-space and independent positive-frequency sums or integrals. Refine the regulator and frequency support separately. Target $10^{-9}$ on exact algebraic identities. Demonstrate or refute stability at finite accuracy. No inference from a numerical continuation alone.


## Search ledger

~~~text
n9350  chiral U(1) current real standard subspace generator two-point function H 1/2 positive energy real line Fourier scalar product symplectic form Weyl modular
n9351  Osterwalder Schrader reconstruction chiral conformal massless scalar current line two point function reflection positivity Wick rotation imaginary time half-line
n9352  two dimensional CFT holomorphic current two point function Lorentzian Euclidean Wightman analytic continuation contact term chiral boson positive frequency
n9353  site:arxiv.org 'current' chiral U(1) current one particle scalar product Fourier integral p dp symplectic form half line positive energy standard subspaces
n9354  site:arxiv.org U(1)-current Weyl operators real line 1/(x-y-i0)^2 scalar product symplectic form coherent states relative entropy
n9355  site:arxiv.org Wick rotation 'chiral' boson current Euclidean correlation function holomorphic two-point Wightman boundary distributions sign i epsilon
n9356  site:arxiv.org Osterwalder Schrader reconstruction holomorphic kernel half line Laplace transform positive energy boundary values positive frequency spectral density
n9357  site:arxiv.org analytic continuation from Euclidean time data spectral positivity ill posed reconstruction real frequency spectral function bounds smeared observables 2025 2026
n9358  site:arxiv.org Gaussian free field Euclidean current chiral derivative Wick rotation Schwarz reflection contact terms Schwinger functions
n9359  site:arxiv.org Wightman distributions contact terms cannot be added spectral condition two point supported at coincidence positive energy polynomial analytic continuation uniqueness
n9360  site:arxiv.org chiral boson contact terms Kramers Kronig positive frequency two point Wightman reconstruction symmetrized noise local commutator fluctuation dissipation relation vacuum
n9361  site:arxiv.org contact terms Osterwalder Schrader euclidean derivative 2 point functions polynomial ambiguities spectral support Wightman distribution
n9362  site:arxiv.org 'chiral' 'current' Weyl commutation relation vacuum local commutativity scalar product derivative homogeneous spectra contact terms
n9363  site:arxiv.org 'Euclidean' Wightman distributions uniqueness Wick rotation two points contact terms coincident spectral condition boundary value 2025 2026
n9364  site:arxiv.org theorem distribution supported at a single point sum of derivatives Dirac mass polynomial Fourier transform theorem
n9365  site:arxiv.org coherent states displacement loop geometric phase ancilla Ramsey commutator Weyl optical controlled displacement measurement phase space area
n9366  site:arxiv.org 2025 2026 chiral current vacuum 2-point function Kac-Moody positive energy conformal field theory spectrum derivative two point delta
~~~

## Internal cross-check after the proof

[33Q §§1–2](../ActionScale/rigid-proof.md) already classifies the phase freedom of a full Gaussian pure-ray family and fixes its orientation on moving labels with a lower-bounded unitary clock. [33R](../ActionScale/divide-proof.md) extends a local wave law. 37T instead tests what follows from separated cross terms, before assuming any rays. The one-sided spectrum is a hypothesis here. The earlier clock argument is an alternative with stronger state assumptions.
