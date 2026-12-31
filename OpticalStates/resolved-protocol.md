# 41D · Can an arbitrary local mixer prepare exactly one quantum in a specified mode?

29 December 2026 UTC · [Source e6ff16e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e6ff16eba987c0728c652480b906bde4ff74b0c8) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Drop the harmonic-cost restriction of [41B](wavecount-proof.md) and [41C](almost-proof.md). Keep a free chiral sea, a prescribed pointwise multiplication mixer and an unconditional readout of one **specified**, normalized oscillator of the diagonal density. Ignore all other modes. Does the final state have to include some chance of zero or of several? Compare an unrestricted one-body unitary with this local class. Do not infer a statement for a whole subspace from a single mode.

* [Beenakker and Schomerus, Eqs. (15), (18) and discussion of binomial versus sub-Poissonian radiation](https://arxiv.org/pdf/cond-mat/0405018#page=3) and [Hassler and Otten, second-order coherence, p. 6](https://arxiv.org/pdf/1509.00485#page=6) study antibunching from a biased contact. Their emitted radiation, coupling and frequency windows differ from a lossless readout of a specified density mode. Suppressing coincidences need not suppress blanks. Compare a [driven Josephson junction](https://arxiv.org/abs/1810.06217) and [single-mode fermion measurements](https://arxiv.org/pdf/quant-ph/0403031#page=3).
* [Alexandrov and Zabrodin, Eqs. (2.62)–(2.63)](https://arxiv.org/pdf/1212.6049#page=22) give the normal-ordered current modes. [32P](../Receivers/ripples-proof.md) gives the charge sectors, oscillator normalization and coherent-state calculation. [32Q](../Receivers/orbital.md) already has a single-oscillator state made by choosing a particular fermion level. It need not be reachable by pointwise time multiplication.
* [40Z](quiet-proof.md) covers Slater minors. [41A](onepole-proof.md) proves the rank-one Hankel step and change from the time line to a Hardy basis. We must now work with a conjugated **annihilator**, not assume the drive itself is low rank. The one-body commutator, transformation of normal ordering by a scalar, and the implication of a rank-one crossing for two replacements are standard free-fermion tools.
* Classical boundary uniqueness for analytic functions, the integer Dirichlet norm of a smooth unit-modulus analytic boundary function, and linear spaces of bounded matrix rank are prior mathematics. Compare [Dirichlet space and Blaschke products](https://arxiv.org/pdf/1109.1772#page=8) and [matrix spaces](https://arxiv.org/abs/1004.0298). Use elementary proofs when possible. Search included current Fock states, Slater and boson correspondence, moment tests, photon emission, determinant formulas, Hankel and Toeplitz symbols, and later studies of contact radiation. Public manuscripts and some abstracts. No claim of priority.

## Fixed comparison

1. Use a filled negative ladder for each of finitely many complex chiral fermions. Act by an arbitrary smooth periodic $SU(m)$ multiplier with no cap on its energy or harmonic stretching. For an open line specify the regularity and the allowed choice of chart. Measure one normalized linear combination of positive-frequency current annihilators. Include silent, multiple and invalid outcomes. Test if the probability of exactly one can equal one. Distinguish nonattainment from a quantitative gap. Compare a nonlocal orbital rearrangement, a coherent voltage pulse, a bosonic number state and an intensity-driven Poisson detector.
2. Use the first density harmonic and the two-channel shift by two steps followed by a real channel rotation as a small benchmark. Test the aligned and 45° analyzers with the difference of the two currents. Derive vacuum, one and multiple probabilities by direct occupation expansion or finite factorial moments. Include first and second shifts, a third harmonic or higher shift, other rotations and complex phases. Compare against an independent occupied-state calculation of the annihilator and its square. Seek absolute agreement to $10^{-9}$ for resolved finite examples. Refine level depth and clock sampling separately. Keep at least one counterexample to a weaker argument.
3. Choose one primary comparison at 45° for the two-step shift versus the prepared single oscillator at the same readout. Exact count, ideal unit efficiency and independent absolute mean bias budget .02 each, midpoint threshold for one count with one-sided size and miss at most .01 if there is a useful difference. Keep the proof separate from that example. One setup cannot exclude every mixer from a strict nonattainment theorem.
4. Before applying the conclusion to several accepted modes, check what a pure state with total number one actually implies for each individual mode. Record any unresolved extension separately.

## Queries

~~~text
1 site:arxiv.org bosonization fermionic gaussian slater determinant single bosonic Fock state chiral density single quantum generation occupation mode determinant Fock states current oscillator
2 site:arxiv.org quantum point contact photons antibunched radiation Fock state single photon free fermion exact bound probability current modes beam splitter scattering number Beenakker Schomerus
3 site:arxiv.org single mode Wigner function bosonization chiral fermions Gaussian free fermionic state vertex operators current Fock photodetection mesoscopic conductor quantum Hall edge nonclassical single photon
4 site:arxiv.org Wigner tomography microwave photons ac driven junction current quadrature leviton photon number bosonization chiral fermionic Gaussian state single photon Fock state
5 site:arxiv.org boson fermion correspondence Schur functions decomposable wedge KP tau function dependence single time degree one factor linear time t1 Sato Grassmannian
6 site:arxiv.org normal Toeplitz operator multiplication finite rank Hankel commutator rank one slater quantum Hall projected density shift weighted bosonization Kac Moody
7 site:arxiv.org one body operator particle hole excitation slater determinants Grassmannian Gaussian fermionic non Gaussian bosonic matrix rank singles double excitation Wick theorem
8 site:arxiv.org current bosonization one photon emission deterministic no-go nonclassicality noninteracting scattering full counting statistics radiation photons coherent electron levitons
9 site:arxiv.org linear spaces rank at most one matrices Flanders common row space column classification rank-one tensors decomposable subspaces
10 site:arxiv.org finite Dirichlet integral inner function finite Blaschke product Dirichlet norm degree boundary uniqueness Hardy Privalov
11 site:arxiv.org boson fermion correspondence pure boson number states Gaussian fermion Slater determinants Schur functions one-body currents current oscillator Wigner function Slater boson Gaussian
12 site:arxiv.org fermion scattering loop group currents cocycle adjoint action representation Kac Moody current transformed by loop conjugation local implementer free fermions
13 site:arxiv.org rank one Hankel matrix symbol normal operator partial indices analytic eigenvalues Hardy inner Dirichlet polynomial loops normal matrices spectra
14 site:arxiv.org quantized charge current annihilator nilpotent electron hole pair Fock state exactly one second factorial moment zero one photon electron source Paschen mesoscopic
15 site:arxiv.org boundary uniqueness analytic functions vanishing positive measure Privalov Hardy space theorem nontangential
16 site:arxiv.org fermionic linear optics anti-bunched photons generation exact Fock no go normal ordering Slater determinants single electron excitation frequency selective quantum optics
17 site:arxiv.org QPC antibunched photons microwave 2024 2025 2026 experimental electronic shot noise photon correlations point contact photons single electron source
~~~
