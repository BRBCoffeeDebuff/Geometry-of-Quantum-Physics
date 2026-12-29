# 40J · Can the outputs be timed after the drive leaves?

29 December 2026 UTC · [Source c31827d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c31827deb147d6d5a416a386ce2706e8cb54997c) · [The false positive](tower.md)

## Small claim

Discard the assumption that the operation preserves time translations. Preserve independent copies and trusted free evolution after preparation, using an independent calibrated clock. Insert bounded nonnegative waits and phase corrections into the four-copy comparison. Can an excess in a single measured probability force **two successive** frequency differences in a prescribed band, even for a generator with continuous spectrum and an apparatus with coherence? Seek a rigorous bound, including behavior on a digital clock. Test whether this could force exact discrete levels.

## Prior work and limits

* Boixo, Knill and Somma, [Theorem 1 and Eq. (4), Lemma 2, Theorem 3](https://arxiv.org/pdf/0903.1652#page=3), [QIC 9, 833 (2009)](https://www.nist.gov/publications/eigenpath-traversal-phase-randomization). A random free evolution multiplies coherences by a characteristic function. Composition multiplies the factors and positive random waits have an obstruction at fixed mean. [Improved bounds, §III and Ref. 30](https://arxiv.org/pdf/1311.7073#page=3) applies randomization to eigenpath traversal. This is prior even for unknown energies. The objective here is an inference from a nonlinear observable with a **maximum** time budget.
* [Arveson transfer as used in Eqs. (3.3)–(3.5)](https://arxiv.org/pdf/1509.03997#page=10) relates translation support to possible transitions. [Sukochev, Tulenov and Zanin, §2.9, Eq. (2.17)](https://arxiv.org/pdf/1908.09548#page=14) give the double operator integral framework. Use standard Hilbert–Schmidt spectral kernels for the quantitative error.
* [Orfanidis, Electromagnetic Waves and Antennas, Eq. (20.6.21)](https://daskalakispiros.com/files/Ebooks/Electromagnetic%20Waves%20and%20Antennas%20S%20Orfanidis/ch20.pdf#page=10) gives Taylor's ideal line source with endpoint impulses and the hyperbolic cosine transform, following van der Maas and Dolph. [A 1971 application, Fig. 1(a)](https://www.arlassociates.net/Jul1971ArraySumApertureEff.pdf#page=1) also cites the earlier Fourier pair. Treat that distribution and minimax principle as prior. Use classical Bernstein's inequality for bounded entire functions of exponential type, e.g. [the bound on p. 9](https://arxiv.org/pdf/1802.04672#page=9). No claim to invent a new filter.
* [Selective multidimensional spectroscopy, Fig. 1 and following discussion](https://arxiv.org/pdf/1310.6825#page=3) and [Tollerud and Davis, Fig. 2](https://arxiv.org/pdf/1607.04410#page=4) probe excitation pathways. [Frequency-filtered photon correlations, Eq. (1)](https://arxiv.org/pdf/1203.6016#page=4) use weak sensors. [The earlier screen](tower-protocol.md) covers the permutation circuit. The remaining comparison concerns an upper limit under the absence of a connected sequence in the spectrum, for a general channel cross term with no Hamiltonian labels supplied.
* Public manuscripts and textbook where linked. The 1971 reference was accessible in search extracts. Recent search hits on [state spectra](https://arxiv.org/pdf/2609.30171#page=1) and [Chebyshev moments](https://arxiv.org/abs/2603.15552) have different observations. No comprehensive citation index or verification of all final publication versions. Search failure cannot establish originality.

## Fixed comparison

Use independent waits from zero to 100, with reference angular frequency 1, target half width 0.1 and the normalized ideal line source. Test the 40I half-photon target and unequal-gap false positive. Attempt to break the conclusion with common waits, a time grid, continued drive, reversed phase, continuous spectra and coherent environments. Compare uniform and triangular delays at the same duration. Hold out gaps 0.96, 1.19 and 2.37. Compare the closed transform with direct time propagation, refine the time quadrature separately from the number of labels, and require absolute agreement within $10^{-9}$ on the primary probability. Keep a fixed seed for a separate sampling check. Use 600,000 independent four-use blocks and an absolute measurement budget 0.0005, one primary test at nominal 1% size. Report the clock cost and what a null actually rules out. The comparator is the ordinary quantum circuit and, separately, the phase-sensitive wave calculation of 40I.

## Queries

~~~text
1 connected energy levels spectroscopy ladder coherence multiple quantum pathways sequential excitation peaks two-dimensional spectroscopy double quantum coherence energy ladder identification triplet anharmonic
1 site:arxiv.org infer energy gaps ladders quantum channel transfer coherence phases multiple copy interference moment phase filter spectral certification subgroup random evolution times
2 site:arxiv.org spectroscopy many body continuous spectrum Hilbert Schmidt filter Hamiltonian Bohr frequencies Gaussian Fourier filter spectral function estimation gap detection randomized time averaging quantum algorithms
2 site:arxiv.org quantum energy differences spectral gap filter Bohr frequency estimation operator valued Fourier transform time energy filter randomized quantum phase estimation
3 site:arxiv.org Arveson spectrum spectral support operator product spectral subspace transfer energy momentum projections spectral condition operators Borel support Fourier translation
3 site:arxiv.org spectral subspace Hilbert Schmidt commutator double operator integrals spectral measure Borel multiplier
4 site:arxiv.org random evolution time optimal distribution suppress unwanted levels Boixo Knill Somma improved eigenpath traversal characteristic function compact support quantum
4 site:arxiv.org random time dephasing bounded delays Dolph Chebyshev Kaiser filter sharp sinc random evolution Hamiltonian eigenstate preparation
5 continuous time optimal filter window Dolph Chebyshev cos square root continuous version transform delta Bessel Kaiser window continuous aperture antennas van der Maas
5 Dolph Chebyshev continuous window function cos sqrt minimax time limited Fourier transform sidelobes characteristic extremal entire functions Akhiezer
6 extremal characteristic function probability distribution minimize supremum outside interval bounded support cosh Chebyshev functions Akhiezer Levitan entire function extremal
6 site:arxiv.org optimal continuous time Dolph-Chebyshev distribution continuous time antenna van der Maas sinc Bessel Kaiser time bandwidth sidelobe
7 site:arxiv.org Chebyshev Dolph quantum time randomized phase estimation continuous time quantum signal processing optimal energy filter prolate filter quantum eigenvalues worst case rejection
7 site:arxiv.org quantum randomized time distribution characteristic function dephasing gap Boixo randomization method adiabatic random walk improved quantum algorithm evolution bandlimited
8 site:arxiv.org quantum channel invariants cyclic permutations controlled swap trace product independent copies interferometry spectroscopy energy differences estimate energy transitions gaps Liouvillian time averaging
8 site:arxiv.org quantumspectroscopy 2d energy ladders pathways multi quantum spectral correlation methods resolved levels exact spectroscopy decoding interference pathways quantum processors
9 antenna van der Maas continuous distribution optimum sidelobe Bessel cos sqrt Taylor line source space factor directivity infinite sidelobes continuous aperture function
10 "Dolph" "continuous" "Chebyshev" continuous aperture optimal illumination space factor discrete limiting distribution line source cos square root theory equiripple antenna theory Taylor 1955
11 "continuous" "Dolph-Chebyshev" "cosh" window apodization point impulse infinite limiting window analytical continuous extension zeros quantum algorithm Bessel
11 site:arxiv.org optimal minimax window filter quantum continuous time window phase estimation Chebyshev Dolph 2025 QPE least norm
12 site:arxiv.org time filtering energy momentum support Arveson spectrum transfer spectral projection Araki Haag product formula spectral condition compact transfer operators Buchholz
13 "Van der Maas" "Dolph" current pair I1 Bessel Orfanidis Chebyshev line Taylor space factor infinite aperture expression
14 site:arxiv.org Bernstein inequality entire functions exponential type bounded real line sup derivative theorem classical Bernstein inequality entire type R real
15 optimal continuous aperture synthesis Chebyshev van der Maas 1954 optimum distribution equiripple Taylor distribution line sources doi Dolph
16 "cosh" "Chebyshev" "entire functions" extremal function exponential type [-a,a] outside interval Remez inequality cos sqrt sharp
16 "Bernstein" "cosh" entire functions sharp Remez inequality exponential type interval Akhiezer Chebyshev entire slit
17 site:arxiv.org "phase randomization" "Boixo" quantum Zeno 2025 2026 algorithm sinc optimal prior coherent control wait spectrum
17 time randomized Hamiltonian evolution spectral filters phase estimation "Boixo" randomizing evolution gap quantum eigenpath traversal optimisation logarithmic
18 site:arxiv.org Hamiltonian learning "multidimensional spectroscopy" quantum algorithms nonlinear correlators gaps pathway filter compressed sensing independent copies multidimensional spectroscopy reconstruction
18 site:arxiv.org multiple quantum coherence quantum causal spectroscopy independent quantum states Fourier time delays gaps interferences pathways identify frequencies 2025
19 certification spectral pathways product time filtered operators Bohr frequencies randomized Fourier intervals norm estimate transition chain gaps energy quantum channels cyclic interference certification spectral ladder
19 site:arxiv.org quantum spectroscopy time frequency filtered correlation function unknown Hamiltonian energy difference certification spectroscopy paths multitime correlators error bounds coherent controllers
20 site:arxiv.org optimal filter quantum spectral gaps spectroscopy time continuous cosine entire optimal suppression stop band Green function Chebyshev Kaiser positive time randomization
20 site:arxiv.org quantum spectral filter subspace gaps approximation energy 'Chebyshev' phase randomization 2025 2026 energy estimation
~~~
