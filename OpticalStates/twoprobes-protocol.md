# 42K · What two commuting local readings can see

29 December 2026 UTC · [Source 9a3bfac](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9a3bfacad77b2c7b492fd9f5199a7bbf7d71fbb2) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Ask whether actual scalar field readings in two separated windows can replace [42J](twowindows-proof.md) for recovering signs. Work with its free current first. Compare the classical relative entropy to the same blank on any real linear quadrature with the full algebraic relative entropy. Then remove the assumption of a fixed absolute sign across preparations. Compare the signed products recovered by subtracting a vacuum calibration. Identify how much quantum structure this step uses.

* [39Q §§1–2](gatecost-proof.md), [Fröb and Much, Proposition 5.2, p. 28 and Proposition 5.3](https://arxiv.org/pdf/2611.17948#page=28) already give the local projection optimum and compare Fisher information with the modular metric. A local matched quadrature and its minimum action are prior results. [Eq. (5), Theorem 1 of Dyda](https://arxiv.org/pdf/1103.3387#page=1) and [the existing screen](gatecost-protocol.md) give the power function or Green kernel for the exterior-zero half-Laplacian. No claim of originality for the semicircle. Related finite Gaussian optimization also treats different divergences, e.g. [§B of this paper](https://arxiv.org/pdf/2603.12182#page=6) on max-relative entropy.
* [Quantized correlation estimators, PDF p. 4](https://arxiv.org/pdf/1210.7271#page=4) and [Voigtlaender, Corollary 2](https://arxiv.org/pdf/1710.03576#page=4) are antecedents for sign bits. Use direct conditional integration for nonzero input means. The van Vleck arcsine law for zero means alone cannot serve as the signal prediction here. The [first-order coherence matrix, Eq. (19)](https://arxiv.org/pdf/1912.09321#page=6) and the rank-one reconstruction of a deterministic profile are conventional. Keep a random common sign distinct from independent random phases.
* Searched Gaussian displacement, local field metrology, torsion on disconnected intervals, crack potentials, correlation receivers and sign quantization. Read open preprints, indexed records and existing reference trails. No systematic survey or priority claim. Remaining comparisons are the two-window coefficients in the same normalization, a measurable replacement and its calibration cost.

## Frozen comparison

1. Use the windows of 42J and its plateau profiles. Seek the leading sign-dependent term in the optimal single real quadrature's classical Gaussian relative entropy to blank, and in the joint law of the two separately optimized local quadratures. Check whether the latter is optimal at finite separation. Compare with the quantum coefficient. Establish the strongest assumptions needed for sign recovery at Lebesgue points, including singular or noisy cases.
2. Compare quadrature moments, mode truncation and a separate analytic integral. Use separations 3, 4, 6, 10, 20, 40 and 80 with the last two held out. Require 1% relative agreement in the limiting coefficient and absolute $10^{-6}$ on refined probabilities. Perturb blank covariance, erase common sign and reverse a local reference as controls. Seed 4208.
3. For a direct test independently randomize a common sign per trial. Choose separation four and amplitude .25 on each plateau. Use the semicircle reading in each window with efficiency .80 via independent vacuum loss. Retain just the two signs and all triggers. Use the frequency of agreement, total systematic bias .01 under either sign including calibration, and one-sided error .01. Separate a simultaneous calibration design from an assumed bias allowance. Compare with the full observations and ordinary Gaussian noisy wave measurements. All other separations and variants are diagnostic.

## Queries

~~~text
1 optimal Gaussian measurements displacement discrimination coherent states classical relative entropy quantum relative entropy Fisher information homodyne maximum SLD measurement
1 Gaussian equal covariance displacement estimation optimal linear observable homodyne quantum Fisher information Gaussian shifts mean inverse covariance
2 spectral fractional Laplacian interval torsion function sqrt 1-x^2 integral operators inverse kernel disjoint domains optimal energy fractional capacity
2 fractional laplacian on disjoint intervals torsional rigidity distance far apart Green function two balls interaction asymptotics nonlocal Laplacian
3 homodyne measurements local field displacement noise free chiral current coherent signal matched filter harmonic extension two disjoint intervals signal to noise ratio fractional Laplacian vacuum covariance
3 U(1) current coherent state vacuum relative entropy homodyne Gaussian measurements Fisher information local quantum field discrimination modular Hamiltonian BKM
4 site:arxiv.org Fisher information quantum field Gaussian shifted displacement measurements coherent states localized modes optimal homodyne displacement parameter maximum quantum signal to noise QFI
4 site:arxiv.org relative entropy classical gaussian measurement measured relative entropy displaced gaussian state arbitrary quadrature optimal BKM divergence
5 local measurements classical current covariance harmonic extension equilibrium operator sign detector coherent states homodyne detection quantum optics waveform average correlations chiral boson vacuum fluctuations
5 two mode sign estimation correlation unknown phase thermal Gaussian homodyne products sign of displacement coherent probe randomized sign detection correlation function
6 Dyda fractional calculus power functions fractional Laplacian eigenvalues explicit formula sqrt sphere theorem arxiv
6 torsion half Laplacian on two intervals Green function hypersingular equation collinear cracks elastostatic mode III solution two Griffith cracks
7 integral half Laplacian multiple cracks disjoint union of intervals solution square root endpoint constant load cracks elliptic integrals hypersingular integral equation two collinear cracks
7 finite Hilbert transform over multiple disjoint intervals inverse derivative Dirichlet to Neumann intervals inverse kernel complex potentials mode III anti plane cracks
8 Van Vleck arcsine law one bit quantization displaced gaussian bivariate nonzero threshold correlation Price theorem sign probability coherent communications differential binary phase shift detection Gaussian noise without carrier reference
9 quantum optics binary phase shift keying differential balanced homodyne no phase reference sign binning BPSK discrimination spatially separated homodyne gaussian receivers product signals
9 correlation of signs of a noncentral correlated Gaussian pair one bit sampling thresholded two means bivariate formula
10 site:arxiv.org fractional Laplacian torsion function union of balls zeros potential theory Green function first exit probability stable processes disconnected domains
10 site:arxiv.org conditional mutual information of Gaussian sign current homodyne classical measurement relative entropy displacement optimal classical fisher information
11 site:arxiv.org bivariate gaussian thresholds nonzero means Price theorem plackett formula arcsine quantized signals Van Vleck correlation sign estimator
12 site:arxiv.org coherences from correlations field randomized common sign relative phase ghost imaging interference quadratures ensemble homodyne cross covariance rank-one recovery Gaussian shifts quadratic
~~~

## Reference verification

The initial search returned an unrelated recursive least-squares paper for the sign-quantization query. Checking the paper disqualified it. The Price theorem and correlation citations above were corrected against the open PDFs with this follow-up search.

~~~text
13 site:arxiv.org general version Price theorem Voigtlaender nonlinear outputs Gaussian bivariate correlation signs arcsin
13 site:arxiv.org van vleck correlators sign quantized signals Gaussian bivariate clipped likelihood optimal Johnson
~~~
