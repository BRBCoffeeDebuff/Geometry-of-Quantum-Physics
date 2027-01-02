# 90B · Can two detected frequencies flag a failure without a nonlinear receiver?

2 January 2027 UTC · [Source acd78a27](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/acd78a27564c806f853cbe284628d9ee013d169d) · [Plan](../RESEARCH_PLAN.md)

## Prior and target

Can resolved **coincidences** replace the nonlinear receiver of [90A](pairdrain.md)? Shift the second photon's line labels by a single signed integer before a balanced beam splitter. Require two different output ports and both detected frequency labels in the overlap of the two input bands after translation. All other events count as zero flags. Sample the shift independently, once per run, in advance. Aim for a positive rejection effect on every direction orthogonal to the [89T](pairarrival.md) target, zero on every accepted direction. Determine the best worst-case scaling with $d$ under this restriction. The receiver joins the arms, so the local measurement obstruction in 89T does not apply.

* [Fabre and Felicetti, manuscript Eqs. (10)–(12)](https://arxiv.org/pdf/2106.00653#page=3) give the frequency-shifted Hong–Ou–Mandel (HOM) coincidence amplitude. [Li et al., Fig. 1 and Eq. (1)](https://arxiv.org/pdf/2311.08164#page=2) analyze phase recovery with the generalized interferometer. [Orre et al., Fig. 2 and pp. 2–3](https://arxiv.org/pdf/1904.03222#page=2) demonstrate frequency-resolved interference. [Bittner, October 2026 preprint, introduction](https://arxiv.org/pdf/2610.38878) studies exchange across driven sidebands. The shift, interference sign and spectral resolution are established ideas.
* The equal-sum graph with inverse-distance weights suggests the **discrete Tuck matrix**. [Onofri, 2004 manuscript §1 and Appendix A](https://arxiv.org/pdf/physics/0407098) gives its exact discrete harmonic spectrum and polynomial eigenvectors. See also [Fateev et al., Appendix](https://arxiv.org/pdf/math-ph/0407021#page=12) for the continuous operator. Use that spectrum as prior work. Check the factor of two from the two possible assignments of output ports and the reflection needed to use it.
* The remaining comparison concerns a common randomized setting for **every** finite sum sector, with no tomography, known total, independent-source hypothesis or renormalization on detected pairs. Look for a matching obstruction across scales. Checked public versions, their references and indexed later work. No priority claim. No assumption that a phase-stable translation over a large optical band is currently available.

## Predeclared comparison

Observe one randomly selected pair in an otherwise arbitrary labeled run. Keep every trigger including all losses. Use the standard two-photon beam-splitter amplitudes with bosonic normalization, common polarizations, good temporal matching, and ideal frequency bins. The classical comparator is a balanced mixer on classical mode amplitudes, with an independent counting law required for a coincidence prediction. Compare the rejection operator with the ideal $I-P_2$. Test a symmetric distribution proportional to $1/|r|$ on nonzero shifts through $d-2$ and weight $3/2$ at zero in the same units. Predict a worst-case coefficient $3/(3+4H_{d-2})$, where $H$ is the harmonic sum, and try to bound the optimum to leading order with a centered quadratic across different sector widths. Challenge exact finite optimality at five lines. Keep the uniform distribution on the same range as a comparison.

Run a full optical calculation on small inputs independent of any candidate graph formula. Verify all records sum to one and compare the coincidence effect with the graph including both ends of the band, held-out $d=9$ and complex phases. Check the graph spectrum up to $d=128$ and an independent linear program over test vectors as an upper bound. Absolute tolerance $10^{-9}$ for probabilities and eigenvalues, $10^{-7}$ for optimization. Controls include no shift, unfiltered coincidences, a distinguishability error and mishandling an out-of-band label by wrapping. Use NumPy seed 90002.

Design at $N=7,d=3$. Keep the 89Z independently measured total histogram with 100,000 blocks at ideal rounded counts, systematic variation 0.0002. Use 100,000 new independent pair settings with three hypothetical recorded flags, calibrated joint survival at least 0.49 on true coincidences, further probability suppression bounded by 0.00002. Allocate 0.005 one-sided error to each setting group. Test whether this excludes an invariant event difference of 0.10. Also estimate the expected signal for a deliberately dephased source and keep no-click and one-click records in simulations. No claim of lab sensitivity from numerical tolerances.

## Search log

~~~text
frequency shifted Hong Ou Mandel frequency resolved coincidences swap test frequency bins joint spectral amplitude tomography two photons antisymmetric shifted HOM biphoton state reconstruction
site:arxiv.org "frequency shift" "Hong-Ou-Mandel" spectral correlations frequency resolved tomography two photon frequency bins generalized interference time frequency phase retrieval
site:arxiv.org shifted Hong Ou Mandel interferometer two photon swap spectrally resolved tomography Wigner antisymmetric time frequency bins frequency difference
"frequency-resolved" "frequency shift" Hong-Ou-Mandel interferometry phase retrieval two photon spectral amplitude exchange symmetry overlap SWAP tomography joint spectrum
photon frequency comb entanglement verification random shift frequency antisymmetry swap test multiphoton subspace certification energy sum coherences HOM discrete frequency bins
site:arxiv.org verifying energy-time entanglement JSA phase coherence generalized Hong Ou Mandel interference frequency shift spectral filtering swap witness antisymmetric projection frequency resolved
Hong Ou Mandel interferometer spectrally resolved frequency shifts joint spectral phase biphoton tomography exchange frequency modes time-frequency
frequency-bin HOM tomography spectral phase shift two-photon verification translation antisymmetric interference HOM spectrum resolved
site:arxiv.org Fabre generalized Hong Ou Mandel "frequency shift" Wigner function two-photon tomography joint spectral amplitude delay
site:arxiv.org "Hong-Ou-Mandel" "frequency displacement" swap test interferometry frequency shift two photon entanglement biphoton spectrally resolved 2026
"Hong-Ou-Mandel" "frequency shift" Wigner Michel Fabre shift tomography spectral amplitude
"spectrally resolved" frequency shearing HOM biphoton "phase" Hong Ou Mandel two photon tomography joint spectrum shifted frequency coincidence probabilities discrete spectral shear
"frequency shearing" biphoton two photon exchange interference joint spectrum measurement Hong Ou Mandel interferograms full spectral characterization tomography
site:arxiv.org "frequency-resolved" interference photons spectral Hong-Ou-Mandel tomography joint spectrum intensity spectral swap amplitude destructive detection phase swapping frequency shift
"Hankel" graph Laplacian spectral gap weighted reflections random walk interval graph sum of coordinates edge weights verification quantum shift multiscale
maximizing minimum graph algebraic connectivity nested Hankel graphs sum of vertices weighted reflection laplacian graph interval dyadic random walks spectral gap
site:arxiv.org qudit antisymmetric projection quantum state verification high dimensional frequency bin entanglement cyclic permutation shift randomized delay Hong Ou Mandel time frequency translation graph Laplacian averaging
discrete "harmonic numbers" eigenvalues matrix "1/|i-j|" Legendre polynomials difference kernel discrete Tuck integral operator Marchesini Mueller
site:arxiv.org matrix harmonic numbers eigenvalues Legendre polynomials discretized singular integral equation 1/|i-j| Tuck discrete Gram polynomials
"harmonic" "1/|i-j|" eigenvalues matrix Legendre discrete polynomials difference harmonic number graph Laplacian
graph laplacian common shift distribution max min spectral gap paths all lengths minimax harmonic weights 1/r discrete translation optimal mixing
site:arxiv.org Hong Ou Mandel "verification" frequency translated antisymmetric measurement quantum state verification frequency comb spectral gap shift random translation spectrally resolved two photon time frequency 2026
site:arxiv.org frequency resolved HOM interferometer phase tomography frequency shifted biphoton JSA coincidence difference spectral photon counts shift interference 2025 2026
site:arxiv.org Fateev Marchesini Mueller "discrete" Legendre polynomials harmonic eigenvalues matrix MM Tuck "BFKL"
site:arxiv.org Tuck integral operator discrete Legendre polynomials harmonic numbers matrix discretized eigenvalues Tuck operator Marchesini Mueller discrete Chebyshev
site:arxiv.org "Alpert" "Tuck" BFKL "discrete" Chebyshev polynomial Marchesini harmonic eigenvalues arithmetic MM Onofri
"discrete" "harmonic numbers" "Tuck" Legendre kernel Marchesini eigenvalues exact discrete orthogonal polynomial matrix Onofri Harmonic eigenvalues Tchebyshev
"BFKL, MM" Onofri hep arXiv ARPACK Alpert Rokhlin 2005 spectral matrix Marchesini discrete eigenvectors
~~~
