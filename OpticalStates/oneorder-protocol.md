# 55M · Can the least phase response choose its own unit?

30 December 2026 UTC · [Source ec8e9e1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ec8e9e11f6684a4bac93f4cb7931426ea776794e) · [Plan](../RESEARCH_PLAN.md)

## Remove a supplied normalization

In [55L](threephases-proof.md) remove both the sign convention $A_i\ge0$ and the equation $\sum_i A_i=I$. Give three independently operable arms strongly commuting generators with arbitrary real spectra, including continuous spectra, and a common prepared state independent of the later word. Do not assume that a local $2\pi$ turn closes. Measure the mean absolute phase response $B=\sum_i\langle|A_i|\rangle$ in one fixed gauge, on this preparation alone. This is the normalized harmonic cost on integer orbits, and a spectral generalization on the line. Ask whether the least cost for reading all three phase patterns forces one signed order per spectral component, the same held-out probabilities and a separate single mark. Check what fails without commutation.

## Closest equivalents

* [Margolus, Propositions 4–7 and Appendix C](https://arxiv.org/pdf/2111.00297#page=4), arXiv version, discusses minimizing deviations for a sequence of distinguishable clock states including an odd number of equally spaced states. [Chau](https://doi.org/10.1103/PhysRevA.81.062133) prices absolute deviation for two settings. Treat the equally spaced three-state clock observation as existing work. Seek a direct pointwise certificate for arbitrary real frequencies and finite error, then check which combinations can coexist in the three separate controls.
* [Nair et al., Theorem 2](https://arxiv.org/pdf/1206.0673#page=5), [published](https://doi.org/10.1103/PhysRevA.86.022306), give a one-unit threshold for three optical phases with nonnegative photon orders. [55L's prior work](threephases-protocol.md) covers discrimination and oracle games. Here the simultaneous encodings need not represent a finite cyclic group, and a separately specified coherent measurement is to be predicted.
* [52-region path calibration](pathmark-proof.md) already obtains the two signed fundamental representations from arbitrary path permutation, rephasing, a representation of all reversible mixers and a worst-case budget over those mixers. Here only three independently programmable controls and a finite list of nine words are tested. Do not claim a representation for unspecified mixers. Selected texts and citation searches only. No priority claim.

## Tests

Try signed and offset spectra, an incomplete choice of words, a broad spectrum, a negative control that passes the words with multiple marks, and noncommuting alternatives. Independently optimize a discretized frequency distribution with no integer constraint. Check a held-out non-word phase and an off-grid generator, using direct evolution and a second Gram or spectral calculation. Check finite claims at $10^{-8}$ and separate grid error. Include finite count and price uncertainty. Test whether reference offsets can be physically measured and preserve any failure to infer an absolute unit.

## Queries

~~~text
1 absolute first moment smallest average frequency equally spaced three mutually orthogonal states clock quantum Margolus signed energies distinguishability
2 site:arxiv.org "Counting distinct states" quantum minimum average absolute deviation N distinct equally spaced Fourier Margolus theorem frequency moment
3 site:arxiv.org quantum speed limit three consecutive orthogonal states absolute moment marginal clock Fourier frequencies Margolus Levitin generalized time energy inequality recent
4 site:arxiv.org minimum average cost oracle trit phase discrimination Fock phases number compass signed generator covariant estimation M-ary phase shift keying
5 site:arxiv.org quantum information phase gradient interferometer game harmonic energy minimum photon number general frequency non integer phases Deutsch Jozsa Fourier
6 site:arxiv.org noncommuting generators ground state average absolute energy quantum speed limits unbounded calibration 2026
7 site:arxiv.org "Margolus" mean deviation three orthogonal states Fourier dual trigonometric inequality moment zero bounds clocks equally spaced time differences
8 site:arxiv.org minimum bandwidth moment positive real distributions characteristic function n vanishing Fourier coefficients extremal equally spaced points clock states first absolute moments
9 site:arxiv.org minimum mean absolute angle circular design Fourier moments zero largest distance circle spherical designs potentials tight uniform antipodal extremal polynomial minorant energy
10 site:arxiv.org discriminating symmetric phase rotations single shot optical energy arbitrary two mode probes Nair 2012 subsequent 2025 2026
11 site:arxiv.org quantum clocks minimum effective dimension consecutive times speed limit several orthogonal states overlapping 2025 2026
~~~
