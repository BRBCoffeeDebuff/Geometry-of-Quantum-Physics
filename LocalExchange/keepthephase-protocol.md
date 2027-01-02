# 86U · Does access to the full optical phase defeat the six-turn argument?

2 January 2027 UTC · [Source b99f398f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b99f398fec2cf69ffe0f5b552d5685f0d71a00c1) · [Plan](../RESEARCH_PLAN.md)

## Small claim and originality screen

For a uniform fixed-norm Jones vector on the three-sphere let B receive only its transformed vector after one of the [86T](sixturns.md) six rotations. Allow command-dependent scalar optical phases invisible to the Stokes measurement. Test whether there remains a bound uniform over unrestricted local response and unknown phases. Try an extra randomized sign, then remove it. Compare a signal with more than one temporal mode.

* [LPS, Eq. (1.2)](https://doi.org/10.1002/cpa.3160400402) applies on the polarization two-sphere. [Parzanchevski & Sarnak](https://arxiv.org/pdf/1704.02106), [Advances in Mathematics](https://doi.org/10.1016/j.aim.2017.06.022), consider gate sets modulo phase. [Bekka & Guivarc'h, Theorem 1 and subsequent remarks](https://arxiv.org/pdf/math/0508195#page=3), manuscript, compare a representation and its conjugate tensor product. In particular their remark (iii) explicitly gives the **finite-translation circle obstruction** used in [86S](fineclock.md). Credit it as prior. They do not directly give the detector constant when the tensor product contains a trivial summand.
* [Pisier, p. 1](https://arxiv.org/pdf/1209.2059#page=1), [JEMS](https://doi.org/10.4171/JEMS/458), uses Hilbert–Schmidt contraction of the traceless matrix space. Use this established machinery and standard Peter–Weyl and Clebsch–Gordan decompositions. Search covered finite covers, phase ambiguity, qubit rotations, full unitary groups, conjugate tensor products, operator norm bounds and subsequent work on random gates. Selected full texts and index excerpts. No priority claim for lifting a gap or for the optical corollary.

## Registered comparison

Keep the [86T](sixturns-protocol.md) source and readout with fresh private commands. Use **two** successive independent choices without sign randomization as primary. Allow arbitrary constant scalar phases per command, independent of the input, and .005 total variation on the joint choice law. Hold out one step, random signs, a common phase and a phase-sensitive high harmonic. Compare representation matrices to direct symmetric tensor powers in small dimensions. Test through dimension 20 and hold out 25. Check a bypass via another temporal mode. Seed 8621, tolerance $10^{-9}$. Use 60,000 independent gates with .001 bias per measured field and simultaneous one-sided .01 exact binomial limits. Reject only when the lower bound exceeds the upper double rate. Give a sufficient size for 99% power. Do not extrapolate finite harmonic estimates to unrestricted responses.

## Search log

~~~text
"spectral gap" "SU(2)" V gates six rotations quaternion norm Deligne absolute averaging spectral gap lifts fundamental half integer
"Ramanujan" averaging "SU(2)" quaternion spherical harmonics odd representations LPS norm p+1 lifted
site:arxiv.org "SU(2)" "V gates" 5 LPS spectral gap Ramanujan lifts quaternions Haar mixing odd harmonics Hecke
site:arxiv.org "Lubotzky" SU(2) full Haar operator eigenvalues sphere S3 lifted Ramanujan "odd" quaternion generating set
site:arxiv.org "golden gates" SU(2) PU(2) discrepancy determinant 5 quaternion special spectral norm tensor representations
site:arxiv.org SU(2) quaternion Hecke operators S^3 sphere odd harmonic Thorin 4 squares bound Deligne coefficients ±i ±j ±k
site:arxiv.org Hecke operators distributing points SU(2) sphere full proof exact operator S3 LPS rotations ± quaternion Hecke Deligne Norm 5
"V basis" "spectral gap" quantum Lubotzky Phillips Sarnak SU(2) quaternions expander eigenvalues operator arithmetic
site:arxiv.org polarization randomization global phase Jones vectors scrambler SU(2) inaccessible shared phase interferometer classical photon anticorrelation detector
site:arxiv.org SU(2) regular representation spectral gap lift double cover SU2 SO3 equivalence averaging rotations spectral gap odd tensor states
site:arxiv.org unitary quantum expanders bound mean unitary norm from adjoint action pure states spectral gap second singular value contraction representation tensor conjugate
site:arxiv.org compact group spectral gap projective representation "tensor" conjugate uniform estimate invariant vectors quantitative quotient SU(2) central extension
site:arxiv.org spectral gap "finite covering" compact Lie groups SU(2) quotient projective representations lower bound conjugate tensor
site:arxiv.org uniform spectral gap U(2) averaging central phases quantum gate SU2 individual phases tensor products conjugate spectral bounds unitary design
site:arxiv.org "spectral gap" "projective unitary" phase gates Peter-Weyl expansion conjugate tensor SU(2) U(d) norm twirling Kazhdan constants
site:arxiv.org tensor representation pi conjugate spectral gap "Bekka" norm bound finite dimensional tensor representation weak containment
site:arxiv.org "quantum expanders" pure states contraction fidelity rank one operator norm deviation Haar adjoint representation BSS
site:arxiv.org sphere SU(2) Peter Weyl decomposition SO(3) matrix coefficients spherical harmonics all integer representations)
site:arxiv.org "Kesten" rotations S2 full Poincare sphere polarization Jones matrices interaction Stokes Mueller optic SU2 overall phase
"averaging operators" "SO(3)" "SU(2)" spectral gap lifting representations operator norm comparison bound finite cover
"A spectral gap property for random walks under unitary representations" DOI Bekka Guivarch Springer
"Quantum expanders and geometry of operator spaces" doi Pisier
site:arxiv.org spherical harmonics S3 SU(2) irreducibles Peter Weyl regular functions basis Wigner D matrices
site:arxiv.org "tensor product" "integer spins" Clebsch Gordan SU(2) same representations spin angular momentum decomposition irreducible
site:arxiv.org "quantum expander" "spectral gap" rank one projection norm inner product pure state unitary operator norm angle approximate common eigenvector
~~~
